# The cusps of $D(T_\Co)/R$ over Sterk's cusps {#sec-cusps-over-sterk-cusps}

For the restricted @{term:def:arithmetic-group} $R$ of @def:gamma-co-groups(4), @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} sublattices of $T_\Co$ correspond to Enriques cusp root @{term:def:group-orbit/orbits} (@thm:b2-zero-cusps and @thm:b2-one-cusps). The line @{term:def:injective-map/fibres} are determined by the discriminant-kernel action on $U\perp E_8(2)$, and the plane @{term:def:injective-map/fibres} by the Enriques plane @{term:def:group-orbit/stabilizer}'s action on the eight root pairs in $D_8^*(2)$. This gives four $0$-cusps, seven $1$-cusps and thirteen incidences (@thm:cusp-diagram-tco), with the Sterk labels identified in @prop:b2-sterk-labels. The positive subgroup of $R$ has the same cusp and flag @{term:def:group-orbit/orbits} by @thm:o2-positive-parabolic-families(1), and equals the @{term:def:geometric-monodromy} $\Gamma_{\Co,2}$ of @def:coble-family-degree-two by @thm:gamma-co-is-the-stack-monodromy.

## Setting

Let $L = \latII_{3,19} = U^{\oplus3}\oplus E_8^{\oplus2}$ be the K3 @{term:def:lattice/lattice} and
$$
\ten = U\oplus U(2)\oplus E_8(2)\cong(12,10,0)_2
$$
the @{term:def:lattice/lattice} of [@AEGS25, Def. 2.3], with @{term:def:based-module} $e,f,e',f',\alpha_1,\dots,\alpha_8$: $e\cdot f = 1$, $e'\cdot f' = 2$, and $\alpha_1,\dots,\alpha_8$ the simple roots of the summand $E_8(2)$, of square $-4$. Put
$$
\delta \definedas e - f,\qquad \delta^2 = -2,\qquad
T_\Co \definedas \delta^{\perp\ten} = \generators{e+f}\oplus U(2)\oplus E_8(2)\cong\generators{2}\oplus E(2),
$$
the Coble @{term:def:lattice/lattice} of [@DK13, (3.6) and Prop. 3.2]; the identification of $\generators{e+f}$ with $\generators{2}$ uses $(e+f)^2 = 2\,e\cdot f = 2$.

The boundary @{term:def:lattice/lattices} are those of @prop:sterk-cusp-quotients and @thm:coble-cusp-admissibility: for a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $I = \ZZ e$ of $\ten$ and a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane $J$ of $\ten$,
$$
K_I \definedas e^{\perp\ten}/\ZZ e, \qquad K_J \definedas J^{\perp\ten}/J,
$$
and for Sterk's representatives $K_{\eta_k} \definedas \eta_k^{\perp\ten}/\ZZ\eta_k$. A quotient of a plane is also written $\Pi^{\perp\ten}/\Pi$; $L_0$ below is $K_\Pi$.

Let
$$
\gent = \Gamma_{\En,2}\leq\Orth(\ten)
$$
be the @{term:def:codomain-of-a-map/image} of $\{g\in\Orth(L) : g\Ien = \Ien g,\ g(h) = h\}$, $h$ the degree-$2$ @{term:def:numerical-polarization/polarization} (see [@AEGS25, Def. 2.6]); this is the @{term:def:group/group} $\Gamma$ of [@Ste91, Prop. 2.7], characterised there as the set of isometries of $\ten$ whose induced map on $A_{\ten} = A_{U(2)}\oplus A_{E_8(2)}$ respects the two summands. Let
$$
R \definedas R_{\gent} = \text{the image of } \Stab_{\gent}(\delta) \text{ in } \Orth(\delta^{\perp\ten}) = \Orth(T_\Co)
$$
[@def:gamma-co-groups(4)]; equivalently $R = \bar\rho^{-1}(P)$, where $\bar\rho\colon\Orth(T_\Co)\to\Orth(q_{T_\Co})$ is the @{term:def:discriminant-rep/discriminant-representation} and $P = \Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ the @{term:def:group-orbit/stabilizer} of the decomposition $[h/2]^{\perp} = A_{U(2)}\oplus A_{E_8(2)}$, so that
$$
[\Orth(T_\Co):R] = \abs{\Orth(q_{T_\Co})}/\abs{P} = 2^7\cdot17\cdot31 = 67\,456
$$
[@prop:gamma-co-images(3), @thm:gamma-co-2-comparison(3)].

The @{term:def:hsd-boundary-component/boundary-components} of a type IV quotient $D(\Lambda)/\Gamma$ are described as follows: a $0$-cusp is a $\Gamma$-orbit of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $\Lambda$, a $1$-cusp a $\Gamma$-orbit of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes [@AEGS25, Def. 2.9]. Sterk's five $0$-cusps of $F_{\En,2} = D(\ten)/\gent$ are [represented]{.other-sense} by
$$
e,\qquad e',\qquad e'+f'+y_3,\qquad 2e'+f'+y_4,\qquad 2e+2f+y_4,
$$
with $y_3 = -(2\alpha_1+3\alpha_2+4\alpha_3+6\alpha_4+5\alpha_5+4\alpha_6+3\alpha_7+2\alpha_8)$ of square $-4$ and $y_4 = -(4\alpha_1+5\alpha_2+7\alpha_3+10\alpha_4+8\alpha_5+6\alpha_6+4\alpha_7+2\alpha_8)$ of square $-8$ [@Ste91, (4.2.3)], and are numbered $1,\dots,5$ in that order; the numbering and the vectors are those of @ex:sterk-isotropic-divisibilities. Throughout, $\Stab_{\gent}(e_k)$ denotes the @{term:def:group-orbit/stabilizer} in $\gent$ of the line $\ZZ e_k$.

::: {.proposition #prop:b2-sterk-labels title="The discriminant block types and the published Enriques cusp labels"}

For $\ten=U\perp U(2)\perp E_8(2)$ and $\gent$ as in [@AEGS25, Defs. 2.3, 2.5--2.7, printed pp. 586--587], put $W=A_{U(2)}$, $E=A_{E_8(2)}$. Then
$$
\gent=\rho^{-1}(\Orth(W)\times\Orth(E)).
$$
The four types $A,B,C,D$ of nonzero singular classes of @ex:gco-finite-orbits correspond respectively to Sterk's labels $5,2,4,3$ in [@AEGS25, Fig. 4, printed p. 590]. The divisibility-one line @{term:def:group-orbit/orbit} has label $1$. The five plane types $ABC,ACC,ADD,CCD,AAA$ have labels $245,45,35,34,55$ in that figure.

:::

::: {.proof proves="prop:b2-sterk-labels"}

In the @{term:def:saturation/primitive} eigensublattice gluing of the K3 @{term:def:lattice/lattice} of [@AEGS25, Def. 2.3], the discriminant anti-isometry identifies the diagonal and anti-diagonal blocks: the two half-vectors of a corresponding diagonal and anti-diagonal pair add to an integral vector. In particular it identifies the @{term:def:hyperbolic-plane/hyperbolic} blocks. By [@AEGS25, Defs. 2.5--2.6] the @{term:def:group/group} $\gent$ is the restriction of the integral centralizer fixing the invariant @{term:def:numerical-polarization/polarization} $h=e+f\in U(2)$.

After dividing the invariant form by two, its @{term:def:lattice/lattice} is $U\perp E_8$ and $h^\perp=\langle-2\rangle\perp E_8$. The norm-minus-two roots in this negative-definite complement form the two @{term:def:orthogonal-complement/orthogonal} [irreducible]{.other-sense} @{term:def:root-system-base/root-systems} $A_1$ and $E_8$: both summands are @{term:def:even-lattice/even}, and a vector nonzero in both has square at most $-4$. Their spans are preserved by any isometry fixing $h$, because the root components have different @{term:def:rank-of-free-module/ranks} and the roots of $E_8$ span it. Hence the isometry @{term:def:group-orbit/preserves} $E_8$ and $U$, and on $U$ is the identity or the swap of its two @{term:def:isotropic-basis-hyperbolic-plane/isotropic-basis} vectors. Conversely these isometries and every isometry of $E_8$ fix the @{term:def:numerical-polarization/polarization}. The swap induces the full @{term:def:lattice-isometries} of $W$, and $W(E_8)$ surjects onto $\Orth(E)$ by @lem:weyl-E8-mod-two. The gluing criterion [@Nik80, Cor. 1.5.2] now gives the asserted preimage, with no use of a larger @{term:def:period-map/period} @{term:def:group/group}.

The integral line classification @thm:sterk-line-fibres and the integral plane classification @thm:enriques-integral-plane-stabilizers(2), applied to this preimage, identify the line and plane @{term:def:group-orbit/orbits} with the finite block @{term:def:group-orbit/orbits} of @ex:gco-finite-orbits and @prop:ten-plane-classes. Those finite classifications use the @{term:def:lattice-isometries/orthogonal} action on $W\perp E$, not an ambient Coble @{term:def:group-orbit/orbit} enumeration. A plane with a divisibility-one vector has $D(\Pi)$ of order two and meets exactly that line @{term:def:group-orbit/orbit} and the @{term:def:group-orbit/orbit} of its nonzero @{term:def:lattice-discriminant-class/discriminant-class}. All other planes have $D(\Pi)$ of order four; their three nonzero classes are the classes of their @{term:def:saturation/primitive} lines, by @prop:ten-plane-classes(3). Thus exactly one plane type ($AAA$) meets only one line @{term:def:group-orbit/orbit}. By [@AEGS25, Not. 3.1 and Fig. 4, printed p. 590] that plane has label $55$, so $A$ has label $5$. The divisibility-one line is the double-oval cusp of the unpolarized quotient (compare Figs. 3 and 4, printed pp. 589--590), hence has label $1$.

For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} of @{term:def:lattice-divisibility/divisibility} two in $\ten$, its coordinates in the unimodular $U$ are @{term:def:even-lattice/even}. Under the @{term:def:primitive-embedding} in $T_{\mathrm{dP}}$ of [@AEGS25, Def. 2.3 and Lem. 2.4, printed p. 586], its $E_8(2)$ component $y$ is sent to the anti-diagonal $(y_0,-y_0)$ with $y_0\in E_8$. Its @{term:def:lattice-divisibility/divisibility} in $T_{\mathrm{dP}}$ is two exactly when $y_0\in2E_8$: the remaining pairings are [even]{.other-sense} and $E_8$ is unimodular, and the @{term:def:codomain-of-a-map/image} is @{term:def:saturation/primitive} in the $2$-elementary @{term:def:lattice/lattice}. This condition is precisely type $B$. By [@AEGS25, §3.1 and Lem. 3.2, Figs. 2 and 4, printed pp. 589--590] the label $2$ is the unique Enriques zero-cusp mapping to the divisibility-two K3 zero-cusp. Consequently $B$ has label $2$. Among the planes without a divisibility-one vector the sole type meeting $B$ is $ABC$, and the sole plane at label $2$ not containing label $1$ is $245$. Hence $C$ has label $4$ and the remaining type $D$ has label $3$. The plane labels follow from their three class types.

:::

## Primitivity

::: {.lemma #lem:primitivity-tco-in-ten title="A vector primitive in $T_\Co$ is primitive in $\ten$"}
If $v\in T_\Co$ is @{term:def:saturation/primitive} in $T_\Co$, it is @{term:def:saturation/primitive} in $\ten$.
:::

::: {.proof proves="lem:primitivity-tco-in-ten"}
Suppose $v = mw$ with $w\in\ten$ and $m>1$. Since $v\in T_\Co = \delta^{\perp\ten}$, $0 = v\cdot\delta = m\,(w\cdot\delta)$, hence $w\cdot\delta = 0$ and $w\in\delta^{\perp\ten} = T_\Co$. So $v$ is not @{term:def:saturation/primitive} in $T_\Co$.
:::

More generally $T_\Co$ is @{term:def:saturation/saturated} in $\ten$: if $mw\in T_\Co$ for $0\ne m\in\ZZ$ and $w\in\ten$, then $(w,\delta)=0$. @{term:def:saturation/initial-saturation} is transitive, so every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line or plane of $T_\Co$ is @{term:def:saturation/primitive} in $\ten$. Together with the fact that every $r\in R$ is the restriction of an element of $\Stab_{\gent}(\delta)$ (@prop:gamma-co-images(3)), this makes the forgetful map on cusps below well defined; a $\gent$-orbit of lines or planes of $\ten$ need not however preserve $\delta^{\perp}=T_\Co$, and none of the arguments below uses such a statement.

## The correspondence

::: {.theorem #thm:b2-zero-cusps title="B2 for $0$-cusps: the $0$-cusps of $D(T_\Co)/R$ are the $\gent$-orbits of pairs $(\ell,\alpha)$"}
Let $\mathcal P_0$ be the set of pairs $(\ell,\alpha)$ in which $\ell\subset\ten$ is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line and $\alpha\in\ten$ is a $(-2)$-vector with $\alpha\perp\ell$, and let $\gent$ act on $\mathcal P_0$ by $g(\ell,\alpha) = (g\ell,g\alpha)$. Then:

1. The forgetful map $\ell\mapsto\ell$ induces a well defined map of cusp sets
$$
\Phi_0\colon\{0\text{-cusps of }D(T_\Co)/R\}\longrightarrow\{0\text{-cusps of }F_{\En,2}\},
$$
sending the $R$-orbit of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $\ell\subset T_\Co$ to the $\gent$-orbit of $\ell$.
2. For Sterk's representative $e_k$ of the $k$-th $0$-cusp, the @{term:def:injective-map/fibre} $\Phi_0^{-1}([e_k])$ is canonically in bijection with the set of $\Stab_{\gent}(e_k)$-orbits of $(-2)$-vectors $\alpha\in\ten$ perpendicular to $e_k$.
3. Consequently there is a bijection
$$
\{0\text{-cusps of }D(T_\Co)/R\}\ \longleftrightarrow\ \gent\backslash\mathcal P_0,
$$
and, choosing one representative $e_k$ per Sterk cusp, a bijection onto the disjoint union
$$
\coprod_{k=1}^{5}\ \Stab_{\gent}(e_k)\backslash\{\alpha\in\ten : \alpha^2 = -2,\ \alpha\perp e_k\}.
$$
:::

::: {.proof proves="thm:b2-zero-cusps"}
$(1)$ A @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line of $T_\Co$ is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line of $\ten$ (@lem:primitivity-tco-in-ten), and restriction sends $\Stab_{\gent}(\delta)$ onto $R$ (@prop:gamma-co-images(3)), so the $\gent$-orbit of $\ell$ depends only on the $R$-orbit of $\ell$.

$(2)$ Let $\mathcal Y_k$ be the set of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines $\ell\subset T_\Co$ with $[\ell]_{\gent} = [e_k]_{\gent}$, so that the @{term:def:injective-map/fibre} is the set $R\backslash\mathcal Y_k$ of $R$-orbits; and let $\tilde Y_k = \{\gamma\in\gent : \gamma e_k\perp\delta\}$, so that $\gamma\mapsto\gamma e_k$ is a surjection $\tilde Y_k\to\mathcal Y_k$ whose @{term:def:injective-map/fibres} are the cosets of $\Stab_{\gent}(e_k)$. Define
$$
\Psi_k\colon\tilde Y_k\longrightarrow L_k\definedas\{\alpha\in\ten : \alpha^2 = -2,\ \alpha\perp e_k\},\qquad \gamma\longmapsto \gamma^{-1}\delta .
$$
The @{term:def:codomain-of-a-map/target} is right: $(\gamma^{-1}\delta)\cdot e_k = \delta\cdot(\gamma e_k) = 0$ because $\gamma e_k\in T_\Co = \delta^{\perp}$, and $\delta^2 = -2$. The map is invariant under left multiplication by $\Stab_{\gent}(\delta)$, because $(r\gamma)^{-1}\delta = \gamma^{-1}r^{-1}\delta = \gamma^{-1}\delta$; and it is equivariant for right multiplication by $s\in\Stab_{\gent}(e_k)$, with $s e_k = \pm e_k$, acting on $L_k$ by $\alpha\mapsto s^{-1}\alpha$, which @{term:def:group-orbit/preserves} $L_k$ because $(s^{-1}\alpha)\cdot e_k = \alpha\cdot(s e_k) = \pm\alpha\cdot e_k = 0$. It is surjective: for $\alpha\in L_k$, transitivity of $\gent$ on the $(-2)$-vectors of $\ten$ (@thm:coble-root-orbit-uniqueness-published, from [@Ste91, 2.10, 3.3, 3.6]) gives $\gamma\in\gent$ with $\gamma\alpha = \delta$, and then $\gamma e_k\perp\delta$ and $\Psi_k(\gamma) = \gamma^{-1}\delta = \alpha$. It is @{term:def:injective-map/injective} on $\Stab_{\gent}(\delta)$-orbits: if $\gamma^{-1}\delta = \gamma'^{-1}\delta$ then $\gamma'\gamma^{-1}\delta = \delta$, so $\gamma'\gamma^{-1}\in\Stab_{\gent}(\delta)$ and $\gamma'$ lies in that @{term:def:group-orbit/stabilizer}'s @{term:def:group-orbit/orbit} of $\gamma$. Hence $\Psi_k$ induces a bijection
$$
\Stab_{\gent}(\delta)\backslash\tilde Y_k/\Stab_{\gent}(e_k)\ \cong\ \Stab_{\gent}(e_k)\backslash L_k,
$$
and restriction identifies the left-hand side with $R\backslash\mathcal Y_k$, the @{term:def:injective-map/fibre}, because $R$ is the @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\delta)$ (@prop:gamma-co-images(3)).

$(3)$ The $0$-cusps of $F_{\En,2}$ are the $\gent$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, and Sterk's five representatives exhaust them [@Ste91, (4.2.3)], so the cusp set of $F_{\En,2}$ is the disjoint union of the five @{term:def:group-orbit/orbits} and (2) applies over each. For the second bijection, send the $R$-orbit of $\ell$ to the $\gent$-orbit of $(\ell,\delta)$, and the $\gent$-orbit of $(\ell,\alpha)$ to the $R$-orbit of $\gamma\ell$, where $\gamma\in\gent$ is any element with $\gamma\alpha = \delta$; that $\gamma\ell\subset T_\Co$ and that its $R$-orbit does not depend on $\gamma$ are the computations of (2), and the two assignments are inverse by construction.
:::

::: {.lemma #lem:ze-translates-in-gent title="The $\ZZ e'$-translates of $\delta$ are realised by $\gent$"}
Let $E\colon\ten\to\ten$ be the Eichler transvection
$$
E(x) \definedas x+(x,e')\,e-(x,e)\,e' .
$$
Then $E\in\gent$, $E(e') = e'$, $E(\delta) = \delta+e'$ and $E^k(\delta) = \delta+k e'$ for every $k\in\ZZ$.
:::

::: {.proof proves="lem:ze-translates-in-gent"}
*Integrality.* On the @{term:def:based-module} $e,f,e',f',\alpha_1,\dots,\alpha_8$ of $\ten$ one has $E(e) = e$, $E(f) = f-e'$, $E(e') = e'$, $E(f') = f'+2e$ and $E(\alpha_i) = \alpha_i$, all integral. This is the case $\eta = e'$, $a = e$ of the Eichler transformation of [@GHS08, §3.1, Lemma 3.1 and the integrality assertion after (10)], as quoted in @lem:cusp-root-lift-independence; the computation is `computations/reports/coble_789-transvection-and-isometry.py`.

*Isometry.* Expanding $(E x,E y)$ for $x,y\in\ten$ with $e^2 = (e')^2 = e\cdot e' = 0$ (the sum $U\oplus U(2)\oplus E_8(2)$ is @{term:def:orthogonal-complement/orthogonal}, so $e$ and $e'$ are perpendicular), the correction terms cancel in pairs: $(Ex,Ey)-(x,y) = (x,e)(y,e')-(y,e)(x,e')+(x,e')(e,y)-(x,e)(e',y)$, and this vanishes because $(e,y) = (y,e)$ and $(e',y) = (y,e')$.

*The translates.* $(\delta,e') = 0$ and $(\delta,e) = -1$, so $E(\delta) = \delta+e'$; $E$ is linear and fixes $e'$, so $E^k(\delta) = \delta+k e'$ for $k\geq 0$, and $E^{-1}$ gives the negative multiples.

*Membership in $\gent$.* For $y$ in the @{term:def:metric-dual/dual-lattice} $\ten^\vee = U\oplus\tfrac12U(2)\oplus\tfrac12E_8(2)$ one has $E(y)-y = (y,e')e-(y,e)e'$, and both pairings are integers: $(y,e')$ because the $U(2)$-component of $y$ is half-integral and pairs integrally with $e'$, and $(y,e)$ because the $U$-component is integral and the other summands are @{term:def:orthogonal-complement/orthogonal} to $e$. Hence $E(y)-y\in\ten$ and $E$ acts trivially on $A_{\ten} = \ten^\vee/\ten$. So $E\in\ker\rho_{\ten}\subseteq\gent$, the last inclusion because $\gent = \rho^{-1}(M)$ is the preimage of the summand-preserving subgroup of $\Orth(A_{\ten},q)$ [@AEGS25, Def. 2.6; @Ste91, Prop. 2.7].
:::

::: {.lemma #lem:one-cusp-fibre-finite title="The fibre over a $1$-cusp is finite"}
Let $\Pi\subset\ten$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane with a @{term:def:based-module} $u,v$ of @{term:def:isotropic-subspace/isotropic-vectors}, and let $\alpha\in\ten$ have $\alpha^2 = -2$ and $\alpha\perp\Pi$. For $z\in u^{\perp\ten}$ the Eichler transvection
$$
E_{u,z}(x) \definedas x+(x,u)z-(x,z)u-\tfrac{z^2}{2}(x,u)u
$$
lies in $\gent$, fixes $\Pi$ setwise, and acts on $\Pi^{\perp\ten}$ by $x\mapsto x-(x,z)u$. The set of values $(\alpha,z)$, $z\in u^{\perp\ten}$, is an ideal $d_u\ZZ$ with $d_u\mid 2$, so the $\Stab_{\gent}(\Pi)$-orbit of $\alpha$ contains $\alpha+2u$; symmetrically it contains $\alpha+2v$. Hence that @{term:def:group-orbit/orbit} contains $\alpha+2\Pi$ and $\Stab_{\gent}(\Pi)$ has at most four @{term:def:group-orbit/orbits} on the lifts $\alpha+\Pi$, so the @{term:def:injective-map/fibre} over any $1$-cusp is finite.
:::

::: {.proof proves="lem:one-cusp-fibre-finite"}
*Integrality and membership in $\gent$.* The vector $E_{u,z}(x)-x = (x,u)z-(x,z)u-\tfrac{z^2}{2}(x,u)u$ lies in $\ten$ for $x\in\ten$ because all three coefficients are integers, and $E_{u,z}(y)-y\in\ten$ for $y\in\ten^\vee$ for the same reason with $(y,u),(y,z)\in\ZZ$; so $E_{u,z}$ acts trivially on $A_{\ten}$ and lies in $\ker\rho_{\ten}\subseteq\gent$. The transformation is the Eichler transvection of [@GHS08, §3.1, Lemma 3.1 and the integrality assertion after (10)], of which the $E$ of @lem:ze-translates-in-gent is the case $u = e'$, $z = e$; the computation is `computations/reports/coble_789-one-cusp-finiteness.py`.

It @{term:def:group-orbit/preserves} $\Pi$. $E_{u,z}(u) = u+(u,u)z-(u,z)u-\tfrac{z^2}{2}(u,u)u = u$ because $u^2 = 0$ and $z\cdot u = 0$, and $E_{u,z}(v) = v-(v,z)u\in\Pi$.

*It translates.* For $x\in\Pi^{\perp}$ one has $(x,u) = 0$, so $E_{u,z}(x) = x-(x,z)u$.

*The ideal.* Since $\alpha,z\in\ten$ the value $(\alpha,z)$ is an integer; the set of them is a subgroup of $\ZZ$, say $d_u\ZZ$. Because $\alpha\in\Pi^{\perp}\subset u^{\perp}$ one has $(\alpha,\alpha) = -2\in d_u\ZZ$, so $d_u\mid 2$. Hence $2u\in d_u\ZZ\cdot u$ and the @{term:def:group-orbit/orbit} contains $\alpha+2u$; the same argument with $v$ in place of $u$ gives $\alpha+2v$.

*Finiteness.* The @{term:def:group-orbit/orbit} of $\alpha$ therefore contains $\alpha+2\Pi$, so the @{term:def:group-orbit/orbits} on the lifts of a $(-2)$-class are a quotient of $\Pi/2\Pi\cong(\ZZ/2)^2$ and number at most four. The $(-2)$-classes of $\Pi^{\perp}/\Pi$ are finite because that @{term:def:lattice/lattice} is @{term:def:definiteness/negative-definite}. So the @{term:def:injective-map/fibre} is finite.
:::

::: {.theorem #thm:b2-one-cusps title="B2 for $1$-cusps"}
In the plane version of @thm:b2-zero-cusps, the $1$-cusps of $D(T_\Co)/R$ are the $\gent$-orbits of pairs $(\Pi,\alpha)$ in which $\Pi\subset\ten$ is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane and $\alpha\in\ten$ is a $(-2)$-vector with $\alpha\perp\Pi$; the @{term:def:injective-map/fibre} over Sterk's $1$-cusp $[\Pi]$ is the set of $\Stab_{\gent}(\Pi)$-orbits of $(-2)$-vectors $\alpha\perp\Pi$, the @{term:def:group-orbit/stabilizer} being taken in the plane $[\Pi]$.

For such a $\Pi$ the quotient $\Pi^{\perp\ten}/\Pi$ is @{term:def:definiteness/negative-definite}, so there are finitely many $(-2)$-classes in $\Pi^{\perp\ten}/\Pi$; that the @{term:def:injective-map/fibre} itself is finite is @lem:one-cusp-fibre-finite.
:::

::: {.proof proves="thm:b2-one-cusps"}
Every step of the proof of @thm:b2-zero-cusps uses only that $\ell$ is a @{term:def:saturation/primitive} @{term:def:isotropic-subspace} of $\ten$ and that a @{term:def:saturation/primitive} @{term:def:isotropic-subspace} of $T_\Co$ is one of $\ten$ (@lem:primitivity-tco-in-ten), so it applies verbatim to @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes. The identification of the $1$-cusps of $F_{\En,2}$ with the $\gent$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} planes is [@AEGS25, Def. 2.9]; Sterk's nine $1$-cusps are [@Ste91, §4.3]. The quotient $\Pi^{\perp}/\Pi$ has @{term:def:signature} $(0,8)$, because $\Pi$ is a @{term:def:isotropic-subspace/maximal} @{term:def:isotropic-subspace/isotropic} plane in a @{term:def:lattice/lattice} of @{term:def:signature} $(2,10)$, so a @{term:def:definiteness/negative-definite} integral @{term:def:lattice/lattice} has finitely many vectors of a given @{term:not:lattice-basic-invariants} --- finitely many $(-2)$-classes, but not yet finitely many @{term:def:group-orbit/orbits} on their lifts; the lifts are controlled by @lem:one-cusp-fibre-finite below.
:::

::: {.lemma #lem:one-cusp-over-cusp-one-empty title="The four $1$-cusps over Sterk's cusp $1$ have empty fibre"}
Let $[\Pi]$ be one of the four $1$-cusps of $F_{\En,2}$ whose closure contains Sterk's $0$-cusp $1$. Then $\Pi^{\perp\ten}/\Pi\cong E_8(2)$, every vector of which has square divisible by $4$; hence no $(-2)$-vector of $\ten$ is perpendicular to $\Pi$, and the @{term:def:injective-map/fibre} of the $1$-cusp map of @thm:b2-one-cusps over $[\Pi]$ is empty.
:::

::: {.proof proves="lem:one-cusp-over-cusp-one-empty"}
The four plane @{term:def:group-orbit/orbits} incident to Sterk's cusp $e$ all have quotient $E_8(-2)$ in his positive-definite $E_8$ convention [@Ste91, §§4.3.5, 4.3.16], hence $E_8(2)$ in the present convention. Its Gram matrix is $-2C(E_8)$, with diagonal entries $-4$ and off-diagonal entries $0$ or $2$. For $x = \sum x_i\alpha_i$ one therefore has
$$
x^2 = -4\sum x_i^2+4\sum_{\substack{i<j\\ \alpha_i\cdot\alpha_j = 2}}x_ix_j\in4\ZZ.
$$
Since $\Pi$ is @{term:def:isotropic-subspace/isotropic}, the class of $\alpha\in\Pi^\perp$ in $\Pi^\perp/\Pi$ has square $\alpha^2$. No such $\alpha$ can have square $-2$, so the @{term:def:injective-map/fibre} described in @thm:b2-one-cusps is empty. This also gives the four unmarked plane types of @thm:coble-cusp-admissibility(3). For example, the type $\{1,2\}$ has representative $\Pi=\langle e,e'\rangle$ and $\Pi^{\perp\ten}=\langle e,e'\rangle\oplus E_8(2)$, as in `computations/reports/coble_789-one-cusp-empty.py`.
:::

::: {.lemma #lem:minus-id-in-gent title="$-\id_{T_\En}$ identifies opposite root classes"}

The isometry $-\id_{T_\En}$ belongs to $\gent$, fixes every @{term:def:isotropic-subspace/isotropic} sublattice, and sends $\alpha$ to $-\alpha$. Thus reduction of perpendicular roots to their antipodal classes in $K_\Pi$ induces a surjection from the B2 @{term:def:injective-map/fibre} to the @{term:def:group-orbit/orbits} of $\Stab_{\gent}(\Pi)$ on those pairs. When lifts of each root class are transitive under this @{term:def:group-orbit/stabilizer}, the surjection is a bijection.

:::

::: {.proof proves="lem:minus-id-in-gent"}

The @{term:def:group/group} $A_{T_\En}$ has @{term:def:exponent-of-abelian-group/exponent} two, so $-\id$ acts trivially on it, hence belongs to $\gent$ by [@AEGS25, Def. 2.6, printed p. 587] and [@Ste91, Prop. 2.7]. Reduction is equivariant, and every quotient root lifts to a root because the square descends. If two pairs are equivalent, choose a @{term:def:group-orbit/stabilizer} element taking one quotient class to the other or its negative, compose if necessary with $-\id$, then use transitivity of lifts. This proves injectivity under the stated hypothesis.

:::

::: {.lemma #lem:divisibility-decides-one-cusp title="Divisibility of a $(-2)$-class in $\Pi^{\perp\ten}/\Pi$ decides its lifts"}
Let $\Pi\subset\ten$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane, $L_0 \definedas \Pi^{\perp\ten}/\Pi$, let $r\in L_0$ have $r^2 = -2$, and let $\alpha\in\Pi^{\perp\ten}$ be a lift of $r$ with $\alpha^2 = -2$. For $w\in\Pi$ put $d_w\ZZ \definedas \{(\alpha,z) : z\in w^{\perp\ten}\}$. Then:

1. $d_w$ divides $\mathrm{div}_{L_0}(r) \definedas \gcd\{(\alpha,z) : z\in\Pi^{\perp\ten}\}$;
2. if $\mathrm{div}_{L_0}(r) = 1$ then $\Stab_{\gent}(\Pi)$ is transitive on the lifts of $r$, so the lift contributes exactly one point to the @{term:def:injective-map/fibre} of @thm:b2-one-cusps over $[\Pi]$.
:::

::: {.proof proves="lem:divisibility-decides-one-cusp"}
$1$. Since $\Pi\subset\Pi^{\perp}$ one has $\Pi^{\perp}\subset w^{\perp}$, so the set of values over $w^{\perp}$ contains the set over $\Pi^{\perp}$ and its gcd divides that one. The values over $\Pi^{\perp}$ depend only on the class, because $(\alpha,p) = 0$ for $p\in\Pi$ as $\alpha\perp\Pi$; their gcd is $\mathrm{div}_{L_0}(r)$.

$2$. By $1$ and the hypothesis $d_w = 1$ for every $w\in\Pi$, so for each such $w$ there is $z\in w^{\perp}$ with $(\alpha,z) = 1$; the transvection $E_{w,z}$ of @lem:one-cusp-fibre-finite lies in $\gent$, @{term:def:group-orbit/preserves} $\Pi$ setwise and sends $\alpha$ to $\alpha-w$. Every vector of $\Pi$ is @{term:def:isotropic-subspace/isotropic}, so taking $w$ to run over a @{term:def:based-module} $u,v$ of $\Pi$ shows that $\alpha-u$ and $\alpha-v$ lie in the @{term:def:group-orbit/orbit}, hence $\alpha-p$ lies in the @{term:def:group-orbit/orbit} for every $p\in\Pi$. Any other lift of $r$ is $\alpha-p$ for some $p\in\Pi$. Hence one @{term:def:group-orbit/orbit}.
:::

::: {.theorem #thm:five-one-cusps-nonempty title="The five remaining one-cusps and their local root classes"}

For each of the five plane types not containing $1$ [@AEGS25, Fig. 4, printed p. 590; @Ste91, §4.3.17]:

1. The quotient @{term:def:lattice/lattice} is $K_\Pi\cong D_8^*(2)$ by @prop:ten-plane-classes(3). In the negative @{term:def:euclidean-structure/euclidean} model this is $\ZZ^8+\ZZ(\tfrac12,\ldots,\tfrac12)$ with form $-2$ times the dot product. Its determinant has absolute value $64$ and its sixteen roots of square $-2$ are the signed coordinate vectors.
2. Each root pairs to $-1$ with the half-sum vector, so has @{term:def:lattice-divisibility/divisibility} one in $K_\Pi$.
3. The root lifts in $\Pi^\perp$ of each class are in a single $\Stab_{\gent}(\Pi)$-orbit, by @lem:divisibility-decides-one-cusp. Thus the B2 @{term:def:injective-map/fibre} of @thm:b2-one-cusps is the set of @{term:def:group-orbit/orbits} of the actual plane @{term:def:group-orbit/stabilizer} on the eight root pairs, and is nonempty.


:::

::: {.proof proves="thm:five-one-cusps-nonempty"}

The index-two extension of the @{term:def:orthogonal-complement/orthogonal} norm-minus-two @{term:def:based-module} has absolute determinant $2^8/2^2=64$. The half-integral coset has squared @{term:def:euclidean-structure/euclidean} [length]{.other-sense} at least $8/4=2$; in the integral coset the vectors of squared [length]{.other-sense} one are precisely the signed coordinate vectors. Every root class has a lift of the same square, since the quotient form is the form induced on $\Pi^\perp/\Pi$. The translation argument of @lem:divisibility-decides-one-cusp applies to each lift. Signs are identified by $-\id$ as in @lem:minus-id-in-gent. The [exact]{.other-sense} quotient calculations in computations/reports/coble_789-one-cusp-divisibility.py and computations/reports/coble_789-kpi-gluing.py give independent checks of these local @{term:def:lattice/lattice} statements.

:::

::: {.lemma #lem:k-pi-orthogonal-lines title="The sixteen classes of $K_\Pi$ are eight orthogonal lines, and $\Orth(K_\Pi)$ permutes them transitively"}
Let $\Pi$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane of $\ten$ of one of the five types with nonempty @{term:def:injective-map/fibre}. Then the sixteen vectors of square $-2$ in $K_\Pi = \Pi^{\perp\ten}/\Pi$ are eight antipodal pairs whose representatives $l_1,\dots,l_8$ are pairwise @{term:def:orthogonal-complement/orthogonal}, they span a sublattice $\generators{-2}^{\oplus8}$ of @{term:def:index} $2$, and
$$
K_\Pi = \generators{l_1,\dots,l_8} + \ZZ\cdot\tfrac12(l_1+\cdots+l_8).
$$
Consequently the @{term:def:codomain-of-a-map/image} of $\Orth(K_\Pi)$ in the signed permutations of the eight lines is all of $\{\pm1\}^8\rtimes\mathfrak{S}_8$, so it permutes the eight pairs as the full [symmetric]{.other-sense} @{term:def:group/group} and is transitive on them.
:::

::: {.proof proves="lem:k-pi-orthogonal-lines"}
The computation is `computations/reports/coble_789-kpi-gluing.py`, whose transcript is printed beside it. For each of the five planes it reuses the [exact]{.other-sense} quotient of @thm:five-one-cusps-nonempty (unimodular complement, [exact]{.other-sense} Gram matrix $G_0$ with $\det G_0 = 64$, exhaustive enumeration of the sixteen vectors of square $-2$ by rational $LDL^{\mathsf T}$ pruning), checks that the eight representatives are pairwise @{term:def:orthogonal-complement/orthogonal} and have determinant $2$, so that they span a sublattice $A$ of @{term:def:index} $2$ with $A\cong\generators{-2}^{\oplus8}$. A vector $w\in K_\Pi$ outside $A$ has half-integral coordinates in the @{term:def:based-module} $l_j$, by the @{term:def:index}; the run computes them and finds all eight half-integral in every one of the five cases, so the gluing class in $A^{*}/A\cong(\ZZ/2)^8$ is the all-ones vector, which is the displayed identity.

For the last sentence: an isometry of $K_\Pi$ permutes its sixteen vectors of square $-2$, hence @{term:def:group-orbit/preserves} $A$ and induces a signed permutation $l_i\mapsto\varepsilon_i l_{\sigma(i)}$ of the eight lines. Every signed permutation @{term:def:group-orbit/preserves} the @{term:def:overlattice}: writing $v = \tfrac12(l_1+\cdots+l_8)$ for the gluing vector, one has
$$
g(v)-v = \tfrac12\textstyle\sum_{i}(\varepsilon_i-1)\,l_{\sigma(i)} = -\sum_{i:\varepsilon_i=-1} l_{\sigma(i)}\in A,
$$
because $(\varepsilon_i-1)/2$ is $0$ or $-1$. So $g(v)\in K_\Pi$ for every sign pattern and every permutation, the @{term:def:codomain-of-a-map/image} of $\Orth(K_\Pi)$ in the signed permutations is all of $\{\pm1\}^8\rtimes\mathfrak{S}_8$, and its @{term:def:codomain-of-a-map/image} in $\mathfrak{S}_8$ is onto.
:::

::: {.lemma #lem:reflections-fix-the-pairs title="Reflections act trivially on the eight pairs"}
Let $\Pi$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane and $\alpha\in\Pi^{\perp\ten}$ a $(-2)$-vector. Then the @{term:def:reflection-in-a-vector/reflection} $s_\alpha$ permutes the sixteen vectors of square $-2$ of $K_\Pi$, and it fixes each of the eight antipodal pairs. Consequently no product of @{term:def:reflection-in-a-vector/reflections} in $(-2)$-vectors perpendicular to $\Pi$ moves a pair, and the @{term:def:group-orbit/orbits} of $\Stab_{\gent}(\Pi)$ on the eight pairs are the @{term:def:group-orbit/orbits} of its @{term:def:codomain-of-a-map/image} modulo the @{term:def:reflection-in-a-vector/reflection} subgroup.
:::

::: {.proof proves="lem:reflections-fix-the-pairs"}
$s_\alpha$ fixes $\alpha^{\perp}$ pointwise and sends $\alpha$ to $-\alpha$; it @{term:def:group-orbit/preserves} $\Pi$ because $\alpha\perp\Pi$. On $K_\Pi$ it therefore fixes the class of $\alpha$ up to sign and fixes every class @{term:def:orthogonal-complement/orthogonal} to $\alpha$. By @lem:k-pi-orthogonal-lines the sixteen vectors of square $-2$ are eight antipodal pairs with pairwise @{term:def:orthogonal-complement/orthogonal} representatives $l_1,\dots,l_8$, so $s_\alpha$, for $\alpha$ in the line $\ZZ l_i$, fixes $l_j$ for $j\neq i$ and sends $l_i$ to $-l_i$: it fixes all eight pairs. A product of such @{term:def:reflection-in-a-vector/reflections} fixes all eight pairs as well.
:::

The total over these five types is seven, by @thm:b2-plane-root-pair-orbits, which computes the actual action on the pairs from the Enriques @{term:def:group-orbit/stabilizers}.

::: {.theorem #thm:b2-plane-root-pair-orbits title="The root-pair orbits of the five Enriques plane stabilizers"}

Let $\Pi$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane of $T_\En$ of one of the five types of [@Ste91, §4.3.17], let $J=D(\Pi)$ be its @{term:def:discriminant/isotropic-subgroup} of order four in the discriminant form $A=A_{T_\En}$, and put
$$
W=A_{U(2)},\qquad E=A_{E_8(2)},\qquad
M=\Orth(W)\times\Orth(E),\qquad A=W\perp E.
$$
The @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\Pi)$ in the permutations of the eight antipodal root pairs of $K_\Pi$ and its @{term:def:group-orbit/orbit} sizes are as follows. The finite types refer to @ex:gco-finite-orbits and the published labels are identified in @prop:b2-sterk-labels.

| Type of $\Pi$ | Type of $J$ | @{term:def:codomain-of-a-map/initial-image} on root pairs, up to permutation conjugacy | Root-pair @{term:def:group-orbit/orbit} sizes |
|---|---|---|---|
| $\{2,4,5\}$ | $ABC$ | $S_8$ | $8$ |
| $\{4,5\}$ | $ACC$ | $(S_4\times S_4)\rtimes S_2$ | $8$ |
| $\{3,5\}$ | $ADD$ | $S_2\times S_6$ | $2,6$ |
| $\{3,4\}$ | $CCD$ | $S_8$ | $8$ |
| $\{5,5\}$ | $AAA$ | the @{term:def:group-orbit/stabilizer} of a @{term:def:hyperbolic-model/hyperbolic} two-space in $\Orth^+(6,2)\cong S_8$ | $2,6$ |

By B2 and @thm:five-one-cusps-nonempty the @{term:def:injective-map/fibre} cardinalities are therefore $1,1,2,1,2$, independently of the @{term:def:group-orbit/orbit} calculation on the Coble @{term:def:lattice/lattice}.

:::

::: {.proof proves="thm:b2-plane-root-pair-orbits"}

Reduction of the actual @{term:def:group-orbit/stabilizer}. By @thm:enriques-integral-plane-stabilizers(1), the discriminant @{term:def:codomain-of-a-map/image} of the integral Enriques plane @{term:def:group-orbit/stabilizer} is exactly $\Stab_M(J)$, since $\gent=\rho^{-1}(M)$ by @prop:b2-sterk-labels. By @thm:isotropic-reduction-discriminant and @cor:isotropic-reduction-stabilizer(2), its action on $A_{K_\Pi}$ is equivariantly identified with its action on $V=J^\perp/J$. Both $W$ and $E$ are @{term:def:polarization/nondegenerate} and [split]{.other-sense}, of dimensions two and eight; $V$ is [split]{.other-sense} of dimension six. By the model $K_\Pi=D_8^*(2)$,
$$
A_{K_\Pi}\cong D_8/2D_8^*
\cong
\{x\in\mathbf F_2^8:\textstyle\sum x_i=0\}/\mathbf F_2(1,\ldots,1),
\qquad q(x)=-\tfrac12\operatorname{wt}(x)\pmod2.
$$
The signed coordinate permutations are all the isometries of $K_\Pi$ by @lem:k-pi-orthogonal-lines, or directly by its list of norm-minus-two vectors. Sign changes act trivially on this form. Its nonzero [nonsingular]{.other-sense} classes are precisely the $28$ two-element subsets, with their six-element complements identified; its $35$ nonzero singular classes are the unordered partitions into two four-element subsets. Coordinate permutations act faithfully, since fixing every two-element subset fixes each coordinate. Their @{term:def:codomain-of-a-map/image} is all of $\Orth(V)$, whose order is $40\,320$ (the dimension-six plus-type order of @thm:enriques-integral-plane-stabilizers). Thus the finite action on $V$ determines exactly the permutation of root pairs. It suffices to compute the @{term:def:codomain-of-a-map/image} of $\Stab_M(J)$ on $V$.

**The types $ABC$, $ACC$, $ADD$.** In these cases $J\cap E=\mathbf F_2s$ for a nonzero singular vector $s$. Choose a @{term:def:definiteness/hyperbolic} partner of $s$ in $E$ and write $E=\langle s,s'\rangle\perp E'$, so $E'$ is [split]{.other-sense} of dimension six. In $s^\perp$ the component in the @{term:def:hyperbolic-plane/hyperbolic} summand is a multiple of $s$; after changing the second generator of $J$ by $s$ we may write it as $w+t$ with $0\ne w\in W$, $t\in E'$ and $q(w)=q(t)$. By the type definitions, $t=0$ for $ABC$, $t$ is nonzero singular for $ACC$, and $t$ is [nonsingular]{.other-sense} for $ADD$. Reduction first by $s$ and then by $w+t$ gives
$$
V=(w+t)^{\perp\, (W\perp E')}/\mathbf F_2(w+t).
$$
For $ABC$ this is $E'$; the independent isometries of $E'$ extended by the identity on $W$ and $\langle s,s'\rangle$ belong to $\Stab_M(J)$ and induce all of $\Orth(E')$.

For $ACC$ and $ADD$, the class $\bar w$ of $w$ in $V$ is nonzero and is fixed by $\Stab_M(J)$: the projection of $J$ to $W$ is the one-dimensional space $\mathbf F_2w$, so all such @{term:def:group-orbit/stabilizers} fix $w$. Its @{term:not:lattice-basic-invariants} is $q(w)$. The subgroup $\Stab_{\Orth(E')}(t)$ extends by the identity on the other summands to $\Stab_M(J)$. Its action on $V$ is @{term:def:permutation-representation/faithful}: for each $x\in E'$ choose $a\in W$ with $b(a,w)=b(x,t)$, possible by nondegeneracy of $W$, so $a+x\in(w+t)^\perp$. If the induced action of $g$ is trivial, $gx-x\in\mathbf F_2(w+t)\cap E'=0$ for every $x$. Since $E'$ and $V$ are [split]{.other-sense} six-dimensional spaces, and $q(t)=q(\bar w)$, their @{term:def:group-orbit/stabilizers} of these nonzero vectors have the same order by Witt's extension theorem. Equivalently the orders are $40\,320/35$ and $40\,320/28$, respectively, by transitivity on the singular and [nonsingular]{.other-sense} classes just described. This proves equality of the @{term:def:codomain-of-a-map/image} with $\Stab_{\Orth(V)}(\bar w)$. In the subset model these are respectively the @{term:def:group-orbit/stabilizer} of a partition $4+4$, transitive on all eight coordinates, and the @{term:def:group-orbit/stabilizer} of a two-element subset, with @{term:def:group-orbit/orbits} of [lengths]{.other-sense} two and six.

**The type $CCD$.** Both projections of $J$ are @{term:def:injective-map/injective}: its projection to $W$ is onto, and its projection to $E$ identifies $J$ with a @{term:def:hyperbolic-plane} $W'$ by the identity $q_E(t)=q_W(w)$ for every $(w,t)\in J$. The graph of this isometry is @{term:def:isotropic-subspace/maximal} @{term:def:isotropic-subspace/totally-isotropic} in $W\perp W'$. Thus $V\cong(W')^\perp\subset E$; the isometries of this six-dimensional complement extended by the identity on $W\perp W'$ fix $J$ and give all of $\Orth(V)$.

**The type $AAA$.** Here $J\subset E$ and $V=W\perp (J^{\perp E}/J)$. The @{term:def:codomain-of-a-map/image} is contained in the @{term:def:group-orbit/stabilizer} of $W$. Choose two @{term:def:definiteness/hyperbolic} partners for a @{term:def:based-module} of $J$, splitting $E$ as two @{term:def:hyperbolic-plane/hyperbolic-planes} and their @{term:def:polarization/nondegenerate} complement of dimension four. Isometries of that complement extend by the identity on the two planes, so the induced @{term:def:group/group} on $J^{\perp E}/J$ is its full @{term:def:lattice-isometries}. Together with $\Orth(W)$ this proves equality with the @{term:def:group-orbit/stabilizer} of $W$ in $\Orth(V)$.

In the subset model of $V$, a @{term:def:hyperbolic-model/hyperbolic} two-space has a unique [nonsingular]{.other-sense} element, [represented]{.other-sense} after a coordinate permutation by the pair $\{1,2\}$. One of its singular elements is [represented]{.other-sense}, after a further permutation preserving this pair, by $\{1,3,4,5\}$, because the polar pairing with the pair is one. Its other singular element is [represented]{.other-sense} by $\{2,3,4,5\}$. The @{term:def:group-orbit/stabilizer} @{term:def:group-orbit/preserves} $\{1,2\}$, contains its transposition and all permutations within the triples $\{3,4,5\}$ and $\{6,7,8\}$, and also a permutation interchanging those triples while fixing $1,2$: the latter sends the first four-subset to the complement of the second. It is therefore transitive on the pair and on the remaining six coordinates, and cannot mix them.

These are @{term:def:group-orbit/orbits} of the actual integral @{term:def:group-orbit/stabilizers} by the first paragraph, not just @{term:def:group-orbit/orbits} of a proposed subgroup. The translations and signs in @thm:five-one-cusps-nonempty identify the @{term:def:injective-map/fibres} with these @{term:def:group-orbit/orbits}.

:::

::: {.proposition #prop:b2-joint-plane-root-action title="Independence of the plane and root-pair actions"}

Keep $J,V,M$ of @thm:b2-plane-root-pair-orbits, and write $P_J$ for its computed @{term:def:codomain-of-a-map/image} on $V$. Let $L_J\leq\GL(J)$ be the @{term:def:group-orbit/stabilizer} of the labels $A,B,C,D$ on $J\setminus0$ of @ex:gco-finite-orbits. Then the joint @{term:def:codomain-of-a-map/image} is
$$
\operatorname{im}\qty{\Stab_M(J)\longrightarrow
\GL(J)\times\Orth(V)}=L_J\times P_J.
$$
In the order $ABC,ACC,ADD,CCD,AAA$, the @{term:def:group/groups} $L_J$ are $1,C_2,C_2,C_2,S_3$, with each $C_2$ interchanging the two classes of repeated type.

:::

::: {.proof proves="prop:b2-joint-plane-root-action"}

The joint @{term:def:codomain-of-a-map/image} lies in the displayed product because $M$ @{term:def:group-orbit/preserves} the block types; its second projection is onto by @thm:b2-plane-root-pair-orbits. It suffices to realize $L_J\times1$.

For $ABC$ there is nothing to prove. For $ACC$ and $ADD$, retain the splitting $E=\langle s,s'\rangle\perp E'$ and $J=\langle s,w+t\rangle$ from that theorem, with $t\ne0$. Choose $c\in E'$ with $b(t,c)=1$ by nondegeneracy of $E'$. The finite @{term:def:orthogonal-complement/orthogonal} transvection $T_{s,c}$ of @lem:half-vector-eichler, now on $E$, fixes $s$ and sends $t$ to $t+s$. Extended by the identity on $W$, it @{term:def:group-orbit/preserves} $J$, interchanges $w+t$ and $w+t+s$, and is trivial on $V$, since its action on $s^\perp$ is the identity modulo $\langle s\rangle$.

For $CCD$, $J$ is the graph of an isometry $W\to W'\subset E$, with $V=(W')^\perp$. The swap of the two @{term:def:isotropic-subspace/isotropic} nonzero classes of $W$, together with its transported swap on $W'$ and the identity on $(W')^\perp$, acts on $J$ by the required transposition and fixes $V$. For $AAA$ choose a @{term:def:hyperbolic-plane/hyperbolic} splitting of $E$ along $J$ and a @{term:def:dualizable-object/dual} @{term:def:isotropic-subspace/isotropic} plane. The Levi action $A\oplus A^{-t}$ on this @{term:def:hyperbolic-plane/hyperbolic} summand, extended by the identity on its perpendicular and on $W$, realizes every $A\in\GL(J)$ and is trivial on $V$.

Hence the joint @{term:def:codomain-of-a-map/image} contains $L_J\times1$. For every $p\in P_J$ it contains some $(l,p)$; multiplication by $(l^{-1},1)$ gives $(1,p)$. This proves the equality.

:::

::: {.remark #rmk:five-one-cusps-which-split title="The split of the seven one-cusps"}

The root-pair calculation of @thm:b2-plane-root-pair-orbits gives the two double @{term:def:base-scheme/fibres} over $\{3,5\}$ and $\{5,5\}$. The earlier discriminant calculation on the Coble @{term:def:lattice/lattice} gives the same multiplicities by @thm:coble-integral-lifting-fibre(4)(b).

:::

## The fibre over Sterk's cusp $2$: the smallest case

At Sterk's cusp $2$ the @{term:def:group-orbit/stabilizer} is the whole @{term:def:lattice-isometries} of the cusp @{term:def:lattice/lattice}, so the @{term:def:injective-map/fibre} is decided without any information about the other cusps. Cusp $1$ is the other extreme: it carries no $(-2)$-vector at all.

::: {.proposition #prop:fibre-cusp-one-empty title="The fibre over Sterk's cusp $1$ is empty"}
At Sterk's cusp $1$, with representative $\eta_1 = e$, one has $K_{\eta_1} = e^{\perp\ten}/\ZZ e\cong U(2)\oplus E_8(2)$, every vector of which has square divisible by $4$. In particular $K_{\eta_1}$ contains no $(-2)$-vector, and the @{term:def:injective-map/fibre} of $\Phi_0$ over Sterk's cusp $1$ is empty.
:::

::: {.proof proves="prop:fibre-cusp-one-empty"}
$e^{\perp\ten} = \generators{e}\oplus U(2)\oplus E_8(2)$, so $K_{\eta_1}\cong U(2)\oplus E_8(2)$; this is [@Ste91, 4.3.4], whose statement is $e^{\perp}/\ZZ e\cong\mathbf H(2)\oplus E_8(-2)$. Both summands are twice an @{term:def:even-lattice}, so every square in $K_1$ lies in $4\ZZ$, and $-2\notin4\ZZ$.
:::

::: {.theorem #thm:ou-e8-transitive title="$\Orth(U\oplus E_8(2))$ is transitive on the $(-2)$-vectors"}
Let $K_{\eta_2} = U\oplus E_8(2)$ be the boundary @{term:def:lattice/lattice} of Sterk's cusp $2$ (@prop:sterk-cusp-quotients). Then $\Orth(K_{\eta_2})$ acts transitively on $\{x\in K_{\eta_2} : x^2 = -2\}$.
:::

::: {.proof proves="thm:ou-e8-transitive"}

Apply @thm:stable-roots-of-doubled-unimodular-summand with $E=E_8$, of @{term:def:signature} $(0,8)$. Allcock's construction [arXiv:math/9905166, Lem. 1, manuscript p. 2] applies to this @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} just as it does to the @{term:def:enriques-lattice}.

:::

::: {.lemma #lem:b2-line-root-kernel-transitivity title="The discriminant kernel of the Enriques line quotient is transitive on its roots"}

For $K=U\perp E_8(2)$, the @{term:def:kernel-cokernel} of $\rho_K:\Orth(K)\to\Orth(A_K)$ is transitive on the vectors of square $-2$.

:::

::: {.proof proves="lem:b2-line-root-kernel-transitivity"}

This is the discriminant-kernel assertion of @thm:stable-roots-of-doubled-unimodular-summand for $E=E_8$. Its hypothesis on the @{term:def:negative-index/negative-index} is satisfied, so the root complement has @{term:def:signature} $(1,8)$ and Nikulin's @{term:def:definiteness/indefinite} surjectivity theorem applies.

:::

::: {.theorem #thm:b2-all-line-fibres title="All four divisibility-two line fibres directly from the Enriques stabilizers"}

The @{term:def:injective-map/fibre} of @thm:b2-zero-cusps is empty over Sterk's cusp $1$ and consists of one point over each of his cusps $2,3,4,5$.

:::

::: {.proof proves="thm:b2-all-line-fibres"}

The first assertion is @prop:fibre-cusp-one-empty. For a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line of @{term:def:lattice-divisibility/divisibility} two, Allcock's Corollary 4 (arXiv:math/9905166, manuscript pp. 2--3), through the saturated-subspace identification of @prop:ten-plane-classes, identifies its full Enriques orthogonal-group @{term:def:group-orbit/orbit} with $\ZZ e'$ (also [@Ste91, Prop. 4.5] and @lem:line-stabilizer-image). Work first at $\ZZ e'$ in the @{term:def:orthogonal-sum/orthogonal} decomposition $T_\En=U(2)\perp K$ with $K=U\perp E_8(2)$. Its perpendicular quotient is $K$, and extending any member of $\ker\rho_K$ by the identity on $U(2)$ yields a member of $\ker\rho_{T_\En}$ fixing $e'$. This is a subgroup of $\gent$, and acts transitively on the quotient roots by @lem:b2-line-root-kernel-transitivity.

A root lift $\alpha=r+ne'$ with $r\in K$ satisfies $(\alpha,z)=1$ for some $z\in K$ since its @{term:def:lattice-divisibility/divisibility} divides $2=|r^2|$ and one of its pairings with the @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-basis} is [odd]{.other-sense} ($2ab+2y_E^2=-2$ for $r=ae+bf+y$). The integral Eichler transvection $E_{e',z}$ fixes $e'$ and belongs to the @{term:def:discriminant-rep/discriminant-kernel}: for every $x\in T_\En^\vee$ the correction terms $(x,e')z-(x,z)e'-\tfrac12(z,z)(x,e')e'$ are integral. It sends $\alpha$ to $\alpha-e'$, so its powers identify all lifts of the root. Consequently the @{term:def:discriminant-rep/discriminant-kernel}'s @{term:def:group-orbit/stabilizer} of $\ZZ e'$ is transitive on all the perpendicular roots. Transport this action to any divisibility-two line by an integral isometry of $T_\En$; the @{term:def:discriminant-rep/discriminant-kernel} is normal, hence the transported @{term:def:group-orbit/stabilizer} still belongs to $\gent$. This gives a single B2 @{term:def:group-orbit/orbit} over every such line, including all four types of [@Ste91, (4.2.3)].

:::

::: {.proposition #prop:isometry-k-roots title="An explicit isometry of $U\oplus E_8(2)$ sending $e-f$ to $e+f+\alpha_1$"}
In the @{term:def:based-module} $e,f,\alpha_1,\dots,\alpha_8$ of $K=U\oplus E_8(2)$ with Gram matrix $G = \begin{pmatrix}0&1\\1&0\end{pmatrix}\oplus(-2)C(E_8)$ the matrix
$$
N = \begin{pmatrix}
2&1&-4&0&2&0&0&0&0&0\\
1&0&0&0&0&0&0&0&0&0\\
1&0&-1&0&0&0&0&0&0&0\\
0&0&0&-1&0&0&0&0&0&0\\
0&0&0&0&-1&0&0&0&0&0\\
0&0&0&0&0&-1&0&0&0&0\\
0&0&0&0&0&0&-1&0&0&0\\
0&0&0&0&0&0&0&-1&0&0\\
0&0&0&0&0&0&0&0&-1&0\\
0&0&0&0&0&0&0&0&0&-1
\end{pmatrix}
$$
satisfies $N^{\mathsf T}GN = G$, $\det N = -1$ and $N(e-f) = e+f+\alpha_1$. Hence $e-f$ and $e+f+\alpha_1$ lie in one $\Orth(K)$-orbit, as predicted by @thm:ou-e8-transitive.
:::

::: {.proof proves="prop:isometry-k-roots"}
The products $N^{\mathsf T}GN$ and $N(e-f)$ are computed in @{term:def:exact-complex/exact} integer [arithmetic]{.other-sense} in `computations/reports/coble_789-transvection-and-isometry.py`, whose transcript `-run.txt` prints `N^T G_K N = G_K: True`, `det N = -1` and `N(e-f) = e+f+a_1: True`. The matrix gives an explicit transporter for this pair; the general transitivity proof is @thm:ou-e8-transitive.
:::

::: {.corollary #cor:fibre-cusp-two title="The fibre over Sterk's cusp $2$ is a single point"}
The @{term:def:injective-map/fibre} of $\Phi_0$ over Sterk's cusp $2$ is a single point, [represented]{.other-sense} by the pair $(\ZZ e',\,\delta)$: by the $(-2)$-vector $\delta = e-f$ of $\ten$, and by the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $\ZZ e'$ of $T_\Co$ that the pair carries. (The vector $\delta$ itself is not a vector of $T_\Co$: $\delta^2 = -2\neq0$.)
:::

::: {.proof proves="cor:fibre-cusp-two"}
By @thm:b2-zero-cusps(2) the @{term:def:injective-map/fibre} is the set of $\Stab_{\gent}(e')$-orbits of $(-2)$-vectors $\alpha\perp e'$. Let $\alpha$ be one, and let $\bar\alpha$ be its @{term:def:codomain-of-a-map/image} in $K_{\eta_2} = (e')^{\perp\ten}/\ZZ e'$. The @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(e')$ in $\Orth(K_{\eta_2})$ is all of $\Orth(K_{\eta_2})$ [@Ste91, 4.3.6], and $\Orth(K_{\eta_2})$ is transitive on the $(-2)$-vectors of $K_{\eta_2}$ (@thm:ou-e8-transitive), so some $g\in\Stab_{\gent}(e')$ has $g\bar\alpha = \bar\delta$, that is $g\alpha = \delta+k e'$ for some $k\in\ZZ$. By @lem:ze-translates-in-gent the transvection $E$ lies in $\Stab_{\gent}(e')$ and $E^{-k}(g\alpha) = \delta$. Hence every $(-2)$-vector perpendicular to $e'$ is $\Stab_{\gent}(e')$-equivalent to $\delta$, and the @{term:def:injective-map/fibre} is a single point.
:::

## The other fibres, and the four $0$-cusps

::: {.proposition #prop:fibres-three-four-five title="The fibres over Sterk's cusps $3$, $4$ and $5$ are nonempty"}
At Sterk's cusps $3$, $4$ and $5$ the boundary @{term:def:lattice/lattice} $K_{\eta_k} = \eta_k^{\perp\ten}/\ZZ\eta_k$ of @prop:sterk-cusp-quotients is $K_{\eta_k}\cong U\oplus E_8(2)$ as well [@Ste91, 4.3.4], and each has a $(-2)$-vector perpendicular to its representative, as follows; the vectors are the @{term:def:coxeter-vinberg-diagram/white} nodes of [@AEGS25, Figs.~7--8], and the coordinates are those of the record `computations/reports/coble_enriques-white-root-facets-run.txt` in the @{term:def:based-module} $(e,f,e',f',\alpha_1,\dots,\alpha_8)$ of $\ten$.
$$
\begin{array}{c|c|c}
\text{cusp} & \text{representative} & \text{a }(-2)\text{-vector perpendicular to it}\\ \hline
3 & e'+f'+y_3 & -(e-f),\quad e+f-f'+\alpha_8\\
4 & 2e'+f'+y_4 & -(e-f),\quad e+f-e'+\alpha_1\\
5 & 2e+2f+y_4 & -(e-f),\quad e+f+2e'+3f'-2\alpha_1+\alpha_3,\quad e+f+3e'+3f'-2\alpha_1+\alpha_2+2\alpha_3+2\alpha_4+\alpha_5,\quad e+f+3e'+4f'-2\alpha_1+2\alpha_2+3\alpha_3+4\alpha_4+3\alpha_5+2\alpha_6+\alpha_7
\end{array}
$$
Hence each of the three @{term:def:injective-map/fibres} is nonempty.
:::

::: {.proof proves="prop:fibres-three-four-five"}
At cusp $3$ the representative is $e'+f'+y_3$ and the record's cusp-$3$ section prints the two @{term:def:coxeter-vinberg-diagram/white} roots as $\delta = [-1,1,0,\dots,0] = -(e-f)$ and $[1,1,0,-1,0,\dots,0,1] = e+f-f'+\alpha_8$, each certified to have square $-2$ and to be @{term:def:orthogonal-complement/orthogonal} to the representative. At cusp $4$ the representative is $2e'+f'+y_4$ and the record's cusp-$4$ section prints the @{term:def:coxeter-vinberg-diagram/white} roots as $[1,1,-1,0,1,0,\dots,0] = e+f-e'+\alpha_1$ and $[-1,1,0,\dots,0] = -(e-f)$. At cusp $5$ the representative is $2e+2f+y_4$ and the record prints the four @{term:def:coxeter-vinberg-diagram/white} roots $[1,1,2,3,-2,0,1,0,\dots,0]$, $[1,1,3,3,-2,1,2,2,1,0,0,0]$, $[-1,1,0,\dots,0]$ and $[1,1,3,4,-2,2,3,4,3,2,1,0]$, which are the displayed vectors. The identification of the @{term:def:coxeter-vinberg-diagram/white} nodes of AEGS's Figures 7--8 with the simple $(-2)$-roots of Sterk's diagrams is @prop:facet-angles-aegs.
:::

::: {.theorem #thm:four-r-orbits title="$R$ has exactly four orbits on the primitive isotropic lines of $T_\Co$"}
The subgroup $R$ has exactly four @{term:def:group-orbit/orbits} on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $T_\Co$, of discriminant-class sizes $2$, $135$, $270$ and $120$. Hence $D(T_\Co)/R$ has exactly four $0$-cusps.
:::

::: {.proof proves="thm:four-r-orbits"}
Every @{term:def:saturation/primitive-vector} of $T_\Co$ has @{term:def:lattice-divisibility/divisibility} $2$ (@lem:divisibilityAlwaysTwoTco), so $v\mapsto[v/2]$ maps the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $T_\Co$ to the $527$ nonzero @{term:def:descent-class/isotropic-classes} of $A_{T_\Co}$, and the map is a bijection from the $\ker\bar\rho$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} onto those classes [@thm:coble-zero-cusp-count(1)]. For a subgroup $\Gamma$ with $\ker\bar\rho\subseteq\Gamma\subseteq\Orth(T_\Co)$ the $\Gamma$-orbits on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} correspond to the $\bar\rho(\Gamma)$-orbits on the classes, because the @{term:def:injective-map/fibre} over a class is a single $\ker\bar\rho$-orbit [@thm:coble-zero-cusp-count, proof, paragraph "Intermediate groups"]. Here $R = \bar\rho^{-1}(P)$ [@prop:gamma-co-images(3)], so $\bar\rho(R) = P$, and $P = \Orth(q_{U(2)})\times\Orth(q_{E_8(2)})$ has exactly four @{term:def:group-orbit/orbits} on the $527$ nonzero @{term:def:descent-class/isotropic-classes}, of sizes $2$, $135$, $270$ and $120$ [@prop:coble-cong-point-stabilizer(2)]. A count of $0$-cusps names its @{term:def:group/group} (see [@def:gamma-co-groups]), and this is the count for $R$.
:::

::: {.theorem #thm:orbit-per-cusp title="Which $R$-orbit lies over which Sterk cusp"}
Let $\eta_2 = e'$, $\eta_3 = e'+f'+y_3$, $\eta_4 = 2e'+f'+y_4$, $\eta_5 = 2h+y_4$ with $h = e+f$, $y_3$ of square $-4$ and $y_4$ of square $-8$ be Sterk's representatives of his cusps $2$, $3$, $4$, $5$ [@Ste91, (4.2.3)], and put $[\eta_k]\definedas[\eta_k/2]\in A_{T_\Co}$. Then $[\eta_k]$ lies in the $P$-orbit of @prop:coble-cong-point-stabilizer(2) of size
$$
\begin{array}{c|cccc}
k & 2 & 3 & 4 & 5\\ \hline
\text{size of the }P\text{-orbit of }[\eta_k] & 2 & 120 & 270 & 135
\end{array}
$$
Because $v\mapsto[v/2]$ is a bijection from the $R$-orbits on @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $T_\Co$ onto the $P$-orbits on the $527$ nonzero @{term:def:descent-class/isotropic-classes} (see @thm:coble-zero-cusp-count(1), with $\bar\rho(R) = P$ by @prop:gamma-co-images(3)), the $R$-orbit lying over Sterk's cusp $k$ is the @{term:def:group-orbit/orbit} of $[\eta_k]$, and the four $R$-orbits of @thm:four-r-orbits are exactly the four cusps' @{term:def:group-orbit/orbits}.
:::

::: {.proof proves="thm:orbit-per-cusp"}
Write $T_\Co = \generators{h}\oplus U(2)\oplus E_8(2)$ [@DK13, (3.6)], so that $A_{T_\Co} = A_{\generators{2}}\oplus A_{U(2)}\oplus A_{E_8(2)}$. For $k = 2,3,4,5$ the vector $\eta_k$ lies in $T_\Co$, is @{term:def:saturation/primitive} and @{term:def:isotropic-subspace/isotropic}, and its half has the following components, with the $q$-value of each:
$$
\begin{array}{c|c|c|c|c}
k & \text{component in } U(2) & q & \text{component in } E_8(2) & q\\ \hline
2 & e'/2 & 0 & 0 & 0\\
3 & (e'+f')/2 & 1 & y_3/2 & -1\\
4 & e'+f'/2 & 2 & y_4/2 & -2\\
5 & 0 & 0 & y_4/2 & -2
\end{array}
$$
the last line because $\eta_5/2 = h+y_4/2$ and $h\in T_\Co$. Each total $q$ is $0$ modulo $2\ZZ$, as it must be for an @{term:def:isotropic-subspace/isotropic-vector}. The three nonzero classes of $A_{U(2)}$ are $u_1,u_2,u_3$ with $q$-values $0,0,1$, and the $E_8(2)$-classes of value $0$ and $1$ are the sets $E_0$ of size $135$ and $E_1$ of size $120$ [@prop:coble-cong-point-stabilizer(2), proof]. So $[\eta_2] = (u_1\text{ or }u_2,\,0)$ lies in $\{u_1,u_2\}$ of size $2$; $[\eta_3] = (u_3,\,E_1)$ in the @{term:def:group-orbit/orbit} of size $120$; $[\eta_4] = (u_1\text{ or }u_2,\,E_0)$ in the @{term:def:group-orbit/orbit} of size $270$; and $[\eta_5] = (0,\,E_0)$ in the @{term:def:group-orbit/orbit} of size $135$. The computation is `computations/reports/coble_789-cusp-classes.py`, whose transcript `-run.txt` prints, for each $k$, the components and the @{term:def:group-orbit/orbit}.
:::

::: {.theorem #thm:cusp-fibres-four title="The $0$-cusps of $D(T_\Co)/R$ lie one over each of Sterk's cusps $2,3,4,5$"}
The map $\Phi_0$ of @thm:b2-zero-cusps has empty @{term:def:injective-map/fibre} over Sterk's cusp $1$ (@prop:fibre-cusp-one-empty) and exactly one point over each of Sterk's cusps $2$, $3$, $4$, $5$. Hence the four $0$-cusps of $D(T_\Co)/R$ are in bijection with Sterk's cusps $2,3,4,5$, one over each.
:::

::: {.proof proves="thm:cusp-fibres-four"}

Apply @thm:b2-all-line-fibres to @thm:b2-zero-cusps. This gives all four @{term:def:injective-map/fibres} directly. The separate discriminant-class identification of @thm:orbit-per-cusp labels their classes.

:::

::: {.lemma #lem:cusp-incidence-rule title="Incidence of the cusps of $D(T_\Co)/R$"}
For $k\in\{2,3,4,5\}$ let $0_k$ be the $0$-cusp of $D(T_\Co)/R$ over Sterk's $0$-cusp $k$ (@thm:cusp-fibres-four). Then $0_k$ lies in the closure of a $1$-cusp of $D(T_\Co)/R$ over Sterk's $1$-cusp of type $T$ [@AEGS25, Not. 3.1] exactly when $k\in T$.
:::

::: {.proof proves="lem:cusp-incidence-rule"}
*Necessity.* The Baily--Borel incidence is containment of @{term:def:hsd-boundary-component/boundary-components}: a $0$-cusp $[\ell]$ lies in the closure of a $1$-cusp $[\Pi]$ exactly when some representatives satisfy $\ell\subset\Pi$ [@AEGS25, Def. 2.9 and §3.1], and the type of $[\Pi]$ is by definition [@AEGS25, Not. 3.1] the set of labels of the $0$-cusps in its closure. If $[\ell]_R$ is incident to $[\Pi]_R$, the forgetful maps of @thm:b2-zero-cusps and @thm:b2-one-cusps carry the inclusion to $\ell\subset\Pi$ in $\ten$, so the label $k$ of $[\ell]_{\gent}$ lies in $T$. Since $0_k$ exists only for $k\neq1$, this excludes cusp $1$.

*Sufficiency.* Let $\Pi'$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane of $T_\Co$ representing a $1$-cusp of $D(T_\Co)/R$ over $T$, and let $k\in T$ with $k\neq1$. By [@AEGS25, Not. 3.1] the label $k$ is the label of some @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $\ell\subset\Pi$ of $\ten$; conjugating by an element of $\gent$ gives $\ell\subset\Pi'$, and $\ell\subset T_\Co$ because $\Pi'\subset T_\Co$. So the $R$-orbit of $\ell$ is a $0$-cusp of $D(T_\Co)/R$ over $k$, hence is $0_k$ by @thm:cusp-fibres-four, and it is incident to $[\Pi']_R$ because $\ell\subset\Pi'$.
:::

::: {.theorem #thm:one-cusp-multiplicities title="The number of $1$-cusps of $D(T_\Co)/R$ over each Sterk type"}
Let $m_T$ be the number of $1$-cusps of $D(T_\Co)/R$ lying over Sterk's $1$-cusp of type $T\subset\{1,2,3,4,5\}$ [@AEGS25, Not. 3.1]. Then

1. $m_T = 0$ for the four types containing $1$ (@lem:one-cusp-over-cusp-one-empty), and $m_T\geq1$ for the five others (@thm:five-one-cusps-nonempty(3));
2. $\sum_T m_T = 7$ and $\sum_T m_T\,\abs{T\cap\{2,3,4,5\}} = 13$;
3. consequently $m_{\{2,4,5\}} = 1$, $m_{\{5,5\}} = 2$, and exactly one of $m_{\{4,5\}}$, $m_{\{3,5\}}$, $m_{\{3,4\}}$ equals $2$ while the other two equal $1$. In particular every nonempty @{term:def:injective-map/fibre} is a set of one or two points;
4. the [degrees]{.other-sense} of the four $0$-cusps are therefore $0_2$ of [degree]{.other-sense} $1$ and
$$
(0_3,0_4,0_5) =
\begin{cases}
(3,4,5) & \text{if } m_{\{3,4\}} = 2,\\
(2,4,6) & \text{if } m_{\{4,5\}} = 2,\\
(3,3,6) & \text{if } m_{\{3,5\}} = 2,
\end{cases}
$$
with $13$ incidence @{term:def:signature-two-tits-building/edges} in each case;
5. the third case occurs, by @thm:b2-plane-root-pair-orbits; the independent computation of `computations/reports/coble_789-one-cusp-multiplicities.py` gives the same result: $m_{\{3,5\}} = 2$, $m_{\{3,4\}} = m_{\{4,5\}} = 1$. So the multiplicities are $(1,1,2,1,2)$ for the types $(\{2,4,5\},\{4,5\},\{3,5\},\{3,4\},\{5,5\})$, and the [degrees]{.other-sense} of the four $0$-cusps are $1,3,3,6$ for $0_2,0_3,0_4,0_5$, with $13$ incidence @{term:def:signature-two-tits-building/edges}.
:::

::: {.proof proves="thm:one-cusp-multiplicities"}

The vanishing in (1) is @lem:one-cusp-over-cusp-one-empty. The [exact]{.other-sense} five multiplicities in (5) follow from @thm:b2-plane-root-pair-orbits and @thm:b2-one-cusps. Their sum is seven, and by @lem:cusp-incidence-rule the sum weighted by the number of distinct labels is $3+2+4+2+2=13$, giving (2). The alternatives in (3)--(4) can also be recovered from (1)--(2): starting with one at each of the five types gives five planes and ten @{term:def:signature-two-tits-building/edges}; the two additional planes must contribute three @{term:def:signature-two-tits-building/edges}, necessarily one of the one-label type and one of the two-label types. Summing the multiplicities at each label then gives the displayed three cases. The root-pair theorem fixes the third case, and summing at the four labels gives $1,3,3,6$. The earlier independent calculation of computations/reports/coble_789-one-cusp-multiplicities.py agrees; neither its total plane count nor its total flag count is needed for this proof.

:::

::: {.theorem #thm:cusp-diagram-tco title="The cusp diagram of $D(T_\Co)/R$"}
1. *$0$-cusps.* There are four, written $0_2$, $0_3$, $0_4$, $0_5$, lying one over each of Sterk's $0$-cusps $2$, $3$, $4$, $5$, and none over cusp $1$ (@thm:cusp-fibres-four); in the marked form the same four are the marked $0$-cusps of @thm:coble-cusp-admissibility(2).
2. *$1$-cusps.* A $1$-cusp of $D(T_\Co)/R$ lies over exactly one of Sterk's nine $1$-cusps, whose type is a subset $T\subset\{1,2,3,4,5\}$ in the notation of [@AEGS25, Not. 3.1] and [@Ste91, §4.3.15], as the volume uses it at @thm:coble-cusp-admissibility(3). There are none over the four types $\{1,2\}$, $\{1,3\}$, $\{1,4\}$, $\{1,5\}$ (@lem:one-cusp-over-cusp-one-empty), and $7$ in all over the five types $\{2,4,5\}$, $\{4,5\}$, $\{3,5\}$, $\{3,4\}$, $\{5,5\}$: the @{term:def:injective-map/fibre} over $\{2,4,5\}$ is a single point, that over $\{5,5\}$ has two points, and the @{term:def:injective-map/fibre} over $\{3,5\}$ has two points and those over $\{4,5\}$ and $\{3,4\}$ are single points (@thm:b2-plane-root-pair-orbits).
3. *Incidence.* For $k\in\{2,3,4,5\}$ the $0$-cusp $0_k$ lies in the closure of a $1$-cusp over $T$ exactly when $k\in T$ (@lem:cusp-incidence-rule). Consequently $0_2$ meets only the $1$-cusps over $\{2,4,5\}$, $0_3$ those over $\{3,5\}$ and $\{3,4\}$, $0_4$ those over $\{2,4,5\}$, $\{4,5\}$ and $\{3,4\}$, and $0_5$ those over $\{2,4,5\}$, $\{4,5\}$, $\{3,5\}$ and $\{5,5\}$.
4. The number of incidence @{term:def:signature-two-tits-building/edges} is $\sum_T m_T\,\#(T\cap\{2,3,4,5\}) = 13$, and the [degrees]{.other-sense} of $0_2$, $0_3$, $0_4$, $0_5$ are $1$, $3$, $3$, $6$ (@thm:one-cusp-multiplicities(5), where the multiplicities are proved by the actual Enriques plane-stabilizer action of @thm:b2-plane-root-pair-orbits).
:::

::: {.proof proves="thm:cusp-diagram-tco"}

The zero-cusp @{term:def:injective-map/fibres} are @thm:b2-all-line-fibres. The one-cusp @{term:def:injective-map/fibres} are @lem:one-cusp-over-cusp-one-empty and @thm:b2-plane-root-pair-orbits, by the B2 correspondence. Incidence is @lem:cusp-incidence-rule. For every label $k$, its [degree]{.other-sense} is $\sum_{T\ni k}m_T$; the local multiplicities of @thm:one-cusp-multiplicities give $1,3,3,6$ and thirteen @{term:def:signature-two-tits-building/edges}.

The argument uses the integral Enriques cusp @{term:def:group-orbit/stabilizers} and their actual action on the boundary quotients, not the generators of $\Orth(T_\Co)$ or a prior Coble cusp count. The independent integral incidence theorem @thm:coble-integral-marked-flag-incidence gives the same graph.

:::

::: {.remark #rmk:plane-stabilizer-orbit-attempt title="Subgroups of the integral plane stabilizers"}
Let $H_\Pi\leq\Stab_{\gent}(\Pi)$ be the subgroup generated by those elements returned by `TEn.Aut().setwise_stabilizer` for $\Pi$ whose discriminant actions preserve $A_{U(2)}$. Here $\Pi$ runs over representatives of the five plane types in `NamedLattices.TEn`, and $\gent$ is the discriminant-block @{term:def:group-orbit/stabilizer} of [@AEGS25, Definition 2.6; @Ste91, Proposition 2.7]. The calculation `computations/reports/coble_789-plane-stabilizer-orbits.py` verifies the isometry, plane-stabilizer and discriminant-block conditions for every retained generator.

For the types $(\{2,4,5\},\{4,5\},\{3,5\},\{3,4\},\{5,5\})$, the numbers of $H_\Pi$-orbits on the eight antipodal root pairs are $(1,4,2,2,3)$, whereas the full @{term:def:group-orbit/stabilizer} has $(1,1,2,1,2)$ @{term:def:group-orbit/orbits} by @thm:b2-plane-root-pair-orbits. Since subgroup @{term:def:group-orbit/orbits} refine full-group @{term:def:group-orbit/orbits}, $H_\Pi$ is a proper subgroup at the types $\{4,5\}$, $\{3,4\}$ and $\{5,5\}$. Equality of the @{term:def:group-orbit/orbit} counts at the other two types does not imply equality of @{term:def:group/groups}.

The finite action in @thm:b2-plane-root-pair-orbits determines the cusp multiplicities. The integral generation problem is stronger: for each of the five planes, determine additional integral isometries which, together with $H_\Pi$, generate $\Stab_{\gent}(\Pi)$, and prove completeness of the resulting generators. The corresponding vector problem is to determine the full integral @{term:def:group-orbit/stabilizer} of a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector}, including the @{term:def:kernel-cokernel} of its action on the boundary quotient.
:::

::: {.remark #rmk:certified-versus-printed-chamber title="The cusp-$2$ chamber and Sterk's roots"}
The chamber in `computations/reports/coble_TEn-chambers-run.txt` has @{term:not:coxeter-polytope-faces} normals $\alpha_1,\dots,\alpha_8$, $-e+f$ and $\bar\alpha_8-2f$. Sterk's list instead contains $\alpha_9=\bar\alpha_8+2f$ [@Ste91, §4.3.6], differing by $4f$. The [comparison]{.other-sense} in `computations/reports/coble_sterk-reflection-subgroups-run.txt` identifies nine common @{term:not:coxeter-polytope-faces/walls}. Each list has one $(-2)$-wall, namely $(e-f)^\perp$; the remaining normals have square $-4$. This is the @{term:def:coxeter-vinberg-diagram/white} @{term:not:coxeter-polytope-faces} at cusp $2$ in [@AEGS25, Figures 7--8]. Using a @{term:not:coxeter-polytope-faces} list in the chamber-translate theorem requires that it bound a fundamental chamber; the @{term:not:lattice-basic-invariants} list alone does not establish this. The transitivity statement @thm:ou-e8-transitive follows from the @{term:def:odd-lattice/odd} unimodular realization.
:::

::: {.remark #rmk:cusp-fibre-what-remains title="The local stabilizers in B2 and B4"}

The discriminant-kernel action on each divisibility-two line quotient determines the zero-cusp @{term:def:injective-map/fibres} (@thm:b2-all-line-fibres), including the three cases where the @{term:def:codomain-of-a-map/image} of the marked Enriques @{term:def:group-orbit/stabilizer} in the full @{term:def:lattice-isometries} of the cusp @{term:def:lattice/lattice} is proper [@Ste91, §§4.3.7--4.3.9]. For planes, the modular subgroups of [@Ste91, §§4.3.16--4.3.17] act on $\Pi$. Their action on $K_\Pi$, and hence on its root pairs, is a separate @{term:def:permutation-representation/representation}. The latter is determined in @thm:b2-plane-root-pair-orbits from the [exact]{.other-sense} discriminant @{term:def:codomain-of-a-map/image} of the Enriques plane @{term:def:group-orbit/stabilizer} on $D(\Pi)^\perp/D(\Pi)$. The resulting graph is @thm:cusp-diagram-tco. It is also the cusp graph for the geometric monodromy quotient: @thm:gamma-co-is-the-stack-monodromy identifies $\Gamma_{\Co,2}$ with the positive subgroup of $R$, and @thm:o2-positive-parabolic-families(1) identifies its cusp and flag @{term:def:group-orbit/orbits} with those of $R$.

:::

## The generalized Coxeter semifan at the four $0$-cusps of $\bD(T_\Co)/R_{\gent}$ {#sec-coble-pair-semifan}

The degree-$2$ @{term:def:numerical-polarization} in @thm:coble-pair-ksba determines the actual classical open locus of the degree-$2$ Coble @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient of @def:coble-family-degree-two (@lem:d2-degree-two-base). Its @{term:def:period-map/period} @{term:def:group/group} is
$$
\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co),\qquad
R_{\gent}=\text{the image of }\Stab_{\gent}(\delta)\text{ in }\Orth(T_\Co),
$$
by @thm:gamma-co-is-the-stack-monodromy. The quotient by $R_{\gent}$, which allows both components, is the @{term:def:hsd-arithmetic-subgroup/arithmetic} normalization of the Heegner divisor $\Delta_2$ of $\fentwo$ (@thm:normalization); restricting to one component gives the quotient by $\Gamma_{\Co,2}$ (@prop:coble-polarized-actual-period-loci). This is not an identification of the whole @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient with the actual smooth classical locus. The vector is $\delta=e-f$ of square $-2$ and $T_\Co=\delta^{\perp T_\En}$ (@prop:cusp-white-root-complements). The @{term:def:semitoroidal-compactification/semifans} at the four @{term:def:hsd-arithmetic-subgroup/arithmetic} cusps are inherited by restriction from the Enriques @{term:def:semitoroidal-compactification/semifans} through @thm:semifan-restriction. Their identification with the normalization of the actual degree-$2$ stable-pair closure, formed using the contracted pairs, is @cor:coble-polarized-semitoroidal-closures. The unmarked half --- the @{term:def:coxeter-semifan} at the one $0$-cusp of $F^{\mathrm{un}}_\Co$ --- is @thm:coble-coxeter-semifan.

The definitions used are those of [@AEGS25]: the @{term:def:coxeter-semifan} (Definition 5.1); the @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifan} $\mathcal F^{\mathrm{gen}}(I\sqcup J)$ of a [split]{.other-sense} of the diagram into relevant and @{term:def:generalized-coxeter-semifan/irrelevant-roots}, with $C_{\mathrm{gen}} = \bigcup_{h\in W_{\mathrm{irr}}} hC$ (after [@AET23], §4D and [2], §9A); and the marking of the Enriques diagrams (Definition 5.3, with Definition 5.4 and Lemma 5.5). The fan and rank-two conclusions use the actual restricted chambers and the local criterion of @thm:semifan-restriction, rather than inferring them from the ambient Enriques fan verdict.

::: {.theorem #thm:coble-pair-semifan title="The actual restricted generalized Coxeter semifans at the four arithmetic Coble cusps"}
Let $\delta = e-f$, $T_\Co = \delta^{\perp T_\En}$, $R_{\gent}$ the @{term:def:codomain-of-a-map/image} of $\Stab_{\gent}(\delta)$ in $\Orth(T_\Co)$ (@prop:gamma-co-images(3)) and $F_{\Co,2} = \bD(T_\Co)/\Gamma_{\Co,2}$ as above, and for $k = 2,3,4,5$ let $\mathcal F^{k}$ be the @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifan} of [@AEGS25], Definitions 5.3--5.4 with Lemma 5.5, at the $0$-cusp $k$ of $\fentwo$. Then:

**(0) The cusps.** The @{term:def:lattice/lattice} @{term:def:group/group} $R = \bar\rho^{-1}(P)$ has exactly four @{term:def:group-orbit/orbits} on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $T_\Co$, one over each of Sterk's $0$-cusps $k = 2,3,4,5$ and none over cusp $1$, and the $0$-cusps of $D(T_\Co)/R$ are those four (@thm:cusp-fibres-four, with @thm:four-r-orbits and @thm:orbit-per-cusp); these four are also precisely the cusps of the @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient for the actual @{term:def:group/group} $\Gamma_{\Co,2}=R\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy and @thm:o2-positive-parabolic-families, which proves equality of the integral line @{term:def:group-orbit/orbit} sets, not equality of the two @{term:def:group/groups}. They sit one over each of the cusps $k = 2,3,4,5$ of $\fentwo$: the cusp over $k$ is the one [represented]{.other-sense} by the printed Enriques cusp vector $\eta_k$ of @ex:sterk-isotropic-divisibilities, which is @{term:def:orthogonal-complement/orthogonal} to $\delta$ and so is a vector of $T_\Co$. The $P$-orbit of the class $\bar\eta \definedas \tfrac12\eta \bmod T_\En$ in $A_{T_\En}$ separates them, and runs through the four @{term:def:group-orbit/orbits} of @prop:coble-cong-point-stabilizer(2):
$$
k = 2 \leftrightarrow \mathcal O_{2} \ (2 \text{ classes}), \qquad
k = 3 \leftrightarrow \mathcal O_{120}, \qquad
k = 4 \leftrightarrow \mathcal O_{270}, \qquad
k = 5 \leftrightarrow \mathcal O_{135}.
$$
Cusp $1$ of $\fentwo$ carries no vector of @{term:def:lattice-divisibility/divisibility} $2$, hence no Coble cusp lies over it (@prop:cusp-map-not-onto, @lem:divisibilityAlwaysTwoTco). At all four the boundary @{term:def:lattice/lattice} is
$$
K \;=\; \qty{\eta^{\perp T_\En}\cap\delta^{\perp T_\En}}/\ZZ\eta \;\cong\; (9,9,1)_1 \;=\; \generators{2}\oplus E_8(2),
$$
of @{term:def:rank-of-free-module/rank} $9$, determinant $-2^9$ and @{term:def:signature} $(1,8)$.

**(1) The chamber and the effective marking.** For each $k=2,3,4,5$, take the @{term:not:coxeter-polytope-faces} Gram matrix in figure order in the record `computations/reports/coble_enriques-white-root-facets-run.txt`. The cut is respectively node $10,5,9,11$. The restricted Coxeter chamber $C_\delta=C\cap\delta^\perp$ has respectively $9,11,10,13$ actual, distinct @{term:def:reflective-lattice/reflective} @{term:def:facet-maximal-face/facets}. The original Enriques irrelevant sets are read from [@AEGS25, Def. 5.4, Figs. 5, 7, 8], with the same figure order as these matrices. They are not sets of indices in the printed Sterk order.

The actual restricted @{term:def:semitoroidal-compactification/semifans} $\mathcal F^k\cap\delta^\perp$ are @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifans} with the following effective marks, by the dihedral restriction rule @thm:semifan-restriction(3):

| over cusp $k$ | $2$ | $3$ | $4$ | $5$ |
|:---|:---|:---|:---|:---|
| ambient cut node | $10$ | $5$ | $9$ | $11$ |
| ambient irrelevant nodes | $4$ | $10,11,12$ | $10,11$ | $9,10,11,12,13,14$ |
| effective irrelevant @{term:not:coxeter-polytope-faces/walls} | $4$ | $10,12$ | $10,11$ | $9,10,12,13,14$ |
| distinct restricted @{term:not:coxeter-polytope-faces/walls} | $9$ | $11$ | $10$ | $13$ |
| finite effective irrelevant @{term:def:reflection-group} | yes | yes | yes | no |

At cusp $3$ the cut node $5$ is relevant and adjacent to irrelevant node $11$ by a double bond. The projected @{term:not:coxeter-polytope-faces} $11$ is therefore relevant; deleting only the ambient $11$-wall does not join the opposite half-rays of the normal slice. At cusp $5$ the cut node $11$ itself is irrelevant: the dihedral criterion applies also in this case, and every other irrelevant ambient mark descends.

(2) The effective irrelevant @{term:def:group/groups}. At cusps $2,3,4$ their Gram matrices are $(-4)$, $\mathrm{diag}(-4,-4)$, $\mathrm{diag}(-4,-4)$, respectively, and their @{term:def:group/groups} are $S_2,S_2^2,S_2^2$. At cusp $5$, in order $9,10,12,13,14$, the Gram matrix is
$$
\begin{pmatrix}
-2&0&0&0&2\\
0&-2&0&2&0\\
0&0&-2&0&2\\
0&2&0&-2&4\\
2&0&2&4&-4
\end{pmatrix}.
$$
It has @{term:def:rank-of-free-module/rank} five and @{term:def:signature} $(1,4)$, not negative semidefinite. The effective irrelevant @{term:def:group/group} is infinite, already containing the affine [reflection]{.other-sense} subgroup on the independent @{term:not:coxeter-polytope-faces/walls} $10,13$.

**(3) The actual fans and their Type II behavior.** All four restricted Coxeter chambers are rational polyhedral @{term:def:closed-cone/cones} of finite @{term:def:hyperbolic-volume}. The actual generalized @{term:def:semitoroidal-compactification/semifans} are fans at cusps $2,3,4$, and not at cusp $5$. The following are counts of raw extreme rays in the indicated Coxeter chamber, not @{term:def:group-orbit/orbit} counts under @{term:def:hsd-arithmetic-subgroup/arithmetic} cusp @{term:def:group-orbit/stabilizers} or a count of divisors of the coarsened compactification.

| over cusp $k$ | $2$ | $3$ | $4$ | $5$ |
|:---|---:|---:|---:|---:|
| [ordinary]{.other-sense} extreme rays | $8$ | $22$ | $18$ | $61$ |
| ideal extreme rays | $1$ | $3$ | $3$ | $9$ |
| rays outside the @{term:def:closed-subset/closed} @{term:not:reflection-groups-sign-convention/positive-cone} | $0$ | $0$ | $0$ | $0$ |
| actual generalized @{term:def:semitoroidal-compactification/semifan} is a fan | yes | yes | yes | no |
| ideal rays with infinite effective irrelevant @{term:def:hsd-parabolic-subgroup} | $0$ | $0$ | $0$ | $2$ |

The two non-toroidal incidences in the chamber at cusp $5$ have full active @{term:not:coxeter-polytope-faces} sets
$$
\{2,3,4,6,7,8,9,10,12,14\},\qquad
\{1,2,4,5,6,8,9,10,12,13\}.
$$
Their effective irrelevant subsets contain, respectively, the affine triples $9,12,14$ and the affine pair $10,13$. Every other ideal ray in the four chambers is toroidal. The actual rank-two cusp of the normalized @{term:def:hsd-arithmetic-subgroup/arithmetic} closure is obtained by taking the @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/orbits} of these rays; the toroidal verdict is invariant on such @{term:def:group-orbit/orbits}. No assertion that these raw counts are counts for the geometric monodromy subgroup is made.
:::

::: {.proof proves="thm:coble-pair-semifan"}
*(0)* The four cusps are @thm:four-r-orbits, and the sharper form is @thm:orbit-per-cusp: $R$ has four @{term:def:group-orbit/orbits} on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines of $T_\Co$, and the @{term:def:group-orbit/orbit} of Sterk's representative $\eta_k$ lies over Sterk's cusp $k$ for $k = 2,3,4,5$, in the $P$-orbits of sizes $2$, $120$, $270$, $135$. So it is enough to exhibit four @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $T_\Co$ in four different $R$-orbits, each lying over the Enriques cusp claimed for it, which the assignment $k\leftrightarrow\mathcal O$ above does. The printed representatives of @ex:sterk-isotropic-divisibilities are @{term:def:isotropic-subspace/isotropic} with @{term:def:lattice-divisibility/divisibility} $2$ in $T_\En$; every one of them is @{term:def:orthogonal-complement/orthogonal} to $\delta$ (the transcript prints $\eta_k\cdot\delta = 0$ for $k = 2,3,4,5$), hence lies in $T_\Co = \delta^{\perp T_\En}$; and the Enriques cusp $[\eta_k]$ is $k$ by construction. They are pairwise inequivalent under $R = \rho^{-1}(P)$ because the $P$-orbit of $\bar\eta = \tfrac12\eta \bmod T_\En$ is an invariant of the $R$-orbit: $R$ acts on $A_{T_\Co}$ through $P$ (@prop:gamma-co-images(3), @def:gamma-co-groups(4)), and $\bar\eta$ is carried with it. The @{term:def:group/group} $\Gamma_{\Co,2}$ equals $R\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy, and is distinct from $R$. Every integral line @{term:def:group-orbit/stabilizer} in $R$ has a component-reversing element in the @{term:def:discriminant-rep/discriminant-kernel} by @thm:o2-positive-parabolic-families; multiplying an orientation-reversing transporter by that element leaves its @{term:def:codomain-of-a-map/image} of the line unchanged. Thus the @{term:def:group-orbit/orbits} of $R$ and $\Gamma_{\Co,2}$ on lines agree exactly, and none of these four @{term:def:hsd-arithmetic-subgroup/arithmetic} cusps [splits]{.other-sense}. The transcripts print the [canonical]{.other-sense} representatives of the four classes in $\{0,\tfrac12\}^{12}$; their $U$ coordinates vanish, and their $U(2)$ and $E_8(2)$ coordinates are
$$
2:\ (1,0) \text{ with } E_8(2)\text{ trivial}, \quad
3:\ (1,1) \text{ with } E_8(2)\text{ nontrivial}, \quad
4:\ (0,1) \text{ with } E_8(2)\text{ nontrivial}, \quad
5:\ (0,0) \text{ with } E_8(2)\text{ nontrivial},
$$
which are in four different @{term:def:group-orbit/orbits} of $P$: these are the @{term:def:group-orbit/orbits} $\mathcal O_2 = \{u_1,u_2\}$, $\mathcal O_{120}$, $\mathcal O_{270}$ and $\mathcal O_{135}$ of @prop:coble-cong-point-stabilizer(2), whose description there is by the vanishing of the $E_8(2)$ component and by the three classes $u_1,u_2,u_3$ of $A_{U(2)}$ with $q(u_1) = q(u_2) = 0 \ne q(u_3)$, and isotropy forces the $E_8(2)$ component of a class with $u$-part $u_3$ to have value $1$. So the four @{term:def:group-orbit/orbits} are the four, and the exhibit is [complete]{.other-sense}. Cusp $1$ is not among them: its representative has @{term:def:lattice-divisibility/divisibility} $1$ in $T_\En$, and every @{term:def:saturation/primitive-vector} of $T_\Co$ has @{term:def:lattice-divisibility/divisibility} $2$ (@lem:divisibilityAlwaysTwoTco), which is @prop:cusp-map-not-onto. For the boundary @{term:def:lattice/lattice}: the four cusp vectors are @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of one @{term:def:lattice/lattice} and $\Orth(T_\Co)$ is transitive on those (@thm:unpolarized-cusps), so the four boundary @{term:def:lattice/lattices} are isometric; the one over cusp $2$ is computed as $\generators{2}\oplus E_8(2)$ in the restricted @{term:def:semitoroidal-compactification/semifan} theorem, which is $(9,9,1)_1$ of @{term:def:rank-of-free-module/rank} $9$, determinant $-2^9$ and @{term:def:signature} $(1,8)$.

*(1)* The [exact]{.other-sense} input is the four @{term:not:coxeter-polytope-faces} Gram matrices in figure order, with their cut roots, in `computations/reports/coble_enriques-white-root-facets-run.txt`. To identify the marking in that order, compare the graphs in [@AEGS25, Figs. 7, 8] with those matrices. At cusp $2$ node $4$ is the off-boundary spur. At cusp $3$ the two chains $1,2,3,4,5$ and $1,6,7,8,9$ lie on the folded outer boundary, the interior chain between the two @{term:def:coxeter-vinberg-diagram/white} corners is $9,10,11,5$, and node $12$ is the spur attached to $1$. The interior folded nodes are exactly $10,11,12$. At cusp $4$ the outer chain is $1,2,3,4,5$, with boundary branches $1,6,7$ and $5,8,9$; the two interior spurs are $10,11$. At cusp $5$ the outer cycle is $1,\ldots,8$ and the interior nodes are $9,\ldots,14$. This reads the marking from the fold of the interior vertices of Figure 5, as required by Definition 5.4; it also recovers the ambient finite-versus-infinite distinction of Lemma 5.6.

For the cut node $d$ write the projected normal as $\nu_i=r_i+\tfrac12(r_i,r_d)r_d$; its Gram is
$$
P_{ij}=G_{ij}+\tfrac12G_{id}G_{jd}.
$$
The [exact]{.other-sense} computation `computations/reports/coble_796_actual_restriction.py`, with output `coble_796_actual_restriction-run.txt`, checks @{term:def:rank-of-free-module/rank} nine, negative squares, and nonproportionality of every pair of projected normals using the @{term:def:rank-of-free-module/rank} of their two full Gram rows. A pair with $P_{ij}^2=P_{ii}P_{jj}$ need not be proportional; it may be a pair of independent @{term:def:coxeter-vinberg-diagram/parallel} @{term:not:hyperbolic-polytope-setting/mirrors}. The computation also checks that every inequality defines an actual @{term:def:facet-maximal-face/facet}, by the spanning @{term:def:rank-of-free-module/rank} of the extreme rays in its zero set. Thus (B5) of @thm:semifan-restriction holds. The ambient pairings with the cut are zero or two, the latter only for roots of square $-4$, so the ambient angles are $\pi/2$ and $\pi/4$. The projected normals are integral and the corresponding @{term:def:reflection-in-a-vector/reflections} are restrictions of ambient isometries preserving the perpendicular, by the dihedral half-turn in the proof of that theorem. Their intersecting dihedral angles are $\pi/2,\pi/3,\pi/4$, by the full projected Gram and the angle tables in @prop:facet-angles-aegs. These verify the other @{term:not:hyperbolic-polytope-setting/mirror} hypotheses. The actual ambient @{term:def:refinement-coarsening-of-fan/coarsening} is the @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifan} by [@AEGS25, Lem. 5.5]; hence the effective marking follows from @thm:semifan-restriction(3). At cusp $3$ the nonorthogonal cut meets nodes $4,11$, of which only $11$ is ambient irrelevant; at cusp $4$ the nonorthogonal incidence is node $8$, which is relevant. At cusp $5$ both the cut and the nonorthogonally incident node $13$ are irrelevant.

*(2)* Taking the submatrices of $P$ on the effective irrelevant sets gives the four displayed Gram matrices. Negative definiteness of the first three and orthogonality of their generators yield the stated finite @{term:def:group/groups}. At cusp $5$ the full five-by-five matrix has nonzero determinant of positive sign and contains a positive direction in the subspace on @{term:not:coxeter-polytope-faces/walls} $13,14$ (their two-by-two principal determinant is $-8$). As it is a Gram matrix in a @{term:def:definiteness/lorentzian} space, its @{term:def:signature} is therefore $(1,4)$. The pair $10,13$ is independent and has Gram $\qty{\begin{smallmatrix}-2&2\\2&-2\end{smallmatrix}}$, hence the @{term:not:hyperbolic-polytope-setting/mirrors} are @{term:def:coxeter-vinberg-diagram/parallel} with distinct normals and their two @{term:def:reflection-in-a-vector/reflections} generate an infinite affine dihedral @{term:def:group/group}. In particular no semidefinite-radical description of the entire five-wall @{term:def:group/group} is valid.

*(3)* The rational polyhedral chamber assertion also follows directly from the ambient Coxeter fans of [@AEGS25, §5.1, Lem. 5.2]: intersection of a rational polyhedral @{term:def:closed-cone/cone} in the rational closure of the ambient @{term:not:reflection-groups-sign-convention/positive-cone} with the rational hyperplane is rational polyhedral. To compute its rays, choose a @{term:def:based-module} of nine independent projected normals using the rank-nine Gram matrix. Write its [invertible]{.other-sense} Gram as $G_B$ and all @{term:not:coxeter-polytope-faces} linear forms in these coordinates as the rows of $A$. The halfspace @{term:def:closed-cone/cone} $\{x:Ax\ge0\}$ is pointed, since the normals span. Every extreme ray is the common @{term:def:kernel-cokernel} of eight independent active rows; conversely a feasible ray with eight independent active rows is extreme. The computation enumerates every eight-subset of the rows, retains precisely the one-dimensional feasible @{term:def:kernel-cokernel/kernels} in either sign, and normalizes the ray to @{term:def:saturation/primitive} integral coordinates before removing duplicates. It checks that all ray generators are in the same @{term:def:closed-subset/closed} @{term:not:reflection-groups-sign-convention/positive-cone} by their pairings with the sum of the rays, that this sum is timelike and lies strictly inside every halfspace, and that their span has @{term:def:rank-of-free-module/rank} nine. It classifies their squares exactly using $G_B$ and asserts the displayed counts, with no outside rays. The finite-volume criterion is @thm:coxeter-polytope-volume.

A finite effective irrelevant @{term:def:group/group} merges finitely many of these rational polyhedral chambers, and their convex union is again rational polyhedral. The trace @{term:def:semitoroidal-compactification/semifan} is then a fan. At cusp $5$ its [maximal]{.other-sense} merged @{term:def:closed-cone/cone} contains the initial full-dimensional chamber and is preserved by the infinite subgroup generated by @{term:def:reflection-in-a-vector/reflections} in the effective irrelevant @{term:not:coxeter-polytope-faces/walls}. If it were a rational polyhedral @{term:def:closed-cone/cone}, it would be pointed (it lies in a @{term:def:closed-subset/closed} @{term:not:reflection-groups-sign-convention/positive-cone}) and that subgroup would permute its finite set of @{term:def:saturation/primitive} @{term:def:lattice/lattice} extreme-ray generators. An element fixing them all is the identity since the @{term:def:closed-cone/cone} is full dimensional. This would make the subgroup finite, a contradiction. Thus this is a nonfan assertion for the actual ambient intersection, not for an unproved auxiliary marking.

At each ideal ray take its entire active set of @{term:not:coxeter-polytope-faces/walls}, given by the zero entries of $Ax$. In the @{term:def:euclidean-structure/euclidean} @{term:def:elliptic-subdiagram/parabolic} arrangement on a horosphere, only the @{term:not:coxeter-polytope-faces/walls} through that ray contribute to the @{term:def:group-orbit/stabilizer}. The effective irrelevant subset of the active set generates the subgroup whose union of fundamental tiles defines the coarsened tile. By @thm:semifan-restriction(4) and [@AE23, Def. 5.11, Ex. 5.12] the corresponding Type II contraction is nonzero exactly when that subgroup is infinite. The active-root Gram is negative semidefinite because the roots are perpendicular to an @{term:def:isotropic-subspace/isotropic-vector}; the subgroup is finite exactly when its effective irrelevant principal submatrix is @{term:def:definiteness/negative-definite}. The [exact]{.other-sense} computation tests its @{term:def:rank-of-free-module/rank} against its size at every ideal ray (a zero-size set is finite). At cusp $5$ the two singular submatrices contain the displayed affine triple and pair; all other submatrices are [nonsingular]{.other-sense}. At cusps $2,3,4$ the entire effective irrelevant @{term:def:group/group} is already finite, so all adjacent rank-two cusps are toroidal, as must hold for a fan. This proves the table.
:::

::: {.remark #rmk:coble-pair-semifan-marking title="The effective marking at a cut mirror"}

Literal inheritance of relevance is not the rule for a nonorthogonal @{term:not:hyperbolic-polytope-setting/mirror} restriction. At an ambient [even]{.other-sense} dihedral ridge, deleting one @{term:not:coxeter-polytope-faces} type alone does not join the two opposite rays of the restricted line. The criterion is @thm:semifan-restriction(3). In particular cusp $3$ has an effective finite irrelevant @{term:def:group/group} [even]{.other-sense} though its ambient Enriques @{term:def:group/group} is infinite. At cusp $5$ the cut is irrelevant, so the same rule does give the other five marks, whose full Gram is @{term:def:definiteness/indefinite}. The nonfan result there is established for the actual intersection.

:::

::: {.remark #rmk:coble-pair-semifan-scope title="What is inherited and what is not"}
The theorem gives the @{term:def:semitoroidal-compactification/semifans} at the four @{term:def:hsd-arithmetic-subgroup/arithmetic} $0$-cusps of the actual degree-$2$ monodromy quotient: the equality $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$ is @thm:gamma-co-is-the-stack-monodromy, and @thm:o2-positive-parabolic-families proves that the four line @{term:def:group-orbit/orbits} do not [split]{.other-sense}. The normalization of the KSBA closure of the actual polarized locus is identified with this restricted @{term:def:semitoroidal-compactification/semifan} by @cor:coble-polarized-semitoroidal-closures and @thm:coble-semitoroidal-normalized-closure. Neither the @{term:def:hsd-arithmetic-subgroup/arithmetic} [comparison]{.other-sense} nor the normalization produces a [canonical]{.other-sense} @{term:def:numerical-polarization/polarization} or a marking for the unpolarized stack. In fact @thm:coble-symmetrized-compactification supplies a common-refinement compactification of its @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient without requiring the degree-$2$ @{term:def:semitoroidal-compactification/semifan} to descend unchanged. The intrinsic marking at the unpolarized cusp is still missing (@warn:coble-marking).
:::
