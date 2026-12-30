# Reflection theory and Coxeter data {#sec-coxeter}

## The unpolarized cusp chamber {#sec-unpolarized-coxeter}

Write

$$
I_{1,8}(2)
 =\bZ H_0\oplus\bigoplus_{i=1}^8\bZ E_i,
\qquad
H_0^2=2,
\qquad
E_i^2=-2.
$$

Define

$$
r_0=H_0-E_1-E_2-E_3,
$$

$$
r_i=E_i-E_{i+1}\quad(1\le i\le7),
\qquad
r_8=E_8.
$$

Then

$$
r_0^2=\cdots=r_7^2=-4,
\qquad
r_8^2=-2.
$$

::: {.theorem #thm:unpolarized-coxeter title="unpolarized Coble Coxeter chamber"}
A fundamental chamber (@cons:chamber-cone) for the @{term:def:reflection/reflection-group} (@def:group) of $I_{1,8}(2)$ is defined, for

$$
x=aH_0-\Sum_{i=1}^8b_iE_i,
$$

by

$$
b_1\ge b_2\ge\cdots\ge b_8\ge0,
\qquad
 a\ge b_1+b_2+b_3.
$$

The simple roots are $r_0,\ldots,r_8$.
The diagram is the chain

$$
r_1-r_2-r_3-r_4-r_5-r_6-r_7\dto r_8
$$

with $r_0$ attached to $r_3$ by a single @{term:def:coxeter-diagram-edge/edge}.
:::

::: {.proof proves="thm:unpolarized-coxeter"}
Signed permutations of the $E_i$ reduce to the ordered region, and the Cremona @{term:def:reflection-in-a-vector/reflection} in $r_0$ reduces the final inequality.
This is the standard Vinberg chamber for $I_{1,8}$, with the form scaled by $2$.

The unique @{term:def:parabolic-subdiagram} is obtained by deleting $r_1$ and has type $\widetilde B_7$.
The rank-$8$ @{term:def:elliptic-subdiagram/elliptic-subdiagrams} are listed in @tbl-unpolarized-elliptic.

| Deleted node | [Elliptic type]{.other-sense} |
| :--- | :--- |
| $r_0$ | $B_8$ |
| $r_2$ | $A_1+B_7$ |
| $r_3$ | $A_1+A_2+B_5$ |
| $r_4$ | $A_4+B_4$ |
| $r_5$ | $D_5+B_3$ |
| $r_6$ | $E_6+B_2$ |
| $r_7$ | $E_7+A_1$ |
| $r_8$ | $E_8$ |

: Rank-$8$ @{term:def:elliptic-subdiagram/elliptic-subdiagrams} of the unpolarized chamber. {#tbl-unpolarized-elliptic}
:::

## Orthogonal wall links {#sec-orthogonal-link}

Let $a$ be a $(-2)$ root in a @{term:not:reflection-groups-sign-convention} $M$, and let $b$ be another negative @{term:not:coxeter-polytope-faces} normal.
The normal inside $a^\perp$ to the intersection $b^\perp\intersect a^\perp$ is the @{term:def:saturation/primitive-vector} proportional to the @{term:def:orthogonal-complement/orthogonal} projection of $b$ to $a^\perp$.

::: {.construction #cons:wall-link title="orthogonal wall link" defines="orthogonal wall link; b-link|$b_{\operatorname{link}}$"}
Define the @{term:cons:wall-link} vector @{term:cons:wall-link/b-link} by

$$
b_{\operatorname{link}}
 :=\operatorname{prim}\qty{2b+(b,a)a}.
$$
:::

The formula is integral and defines the correct hyperplane in $a^\perp$.
It does not imply that $b_{\operatorname{link}}$ is a root of the @{term:def:orthogonal-complement/orthogonal} @{term:def:lattice/lattice}.

## The composite involution at a cusp {#sec-cusp-coble-involution}

At the full K3-lattice level one has the composite @{term:def:endomorphism-monoid/involution} $I_{\Co}=w_\alpha I_{\mathrm{En}}$.
If a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $e$ is [stable]{.other-sense} under $I_{\mathrm{En}}$ and @{term:def:orthogonal-complement/orthogonal} to $\alpha$, it is also [stable]{.other-sense} under $I_\Co$. The induced actions on $e^\perp/e$ satisfy $J_{\Co}=w_{\bar\alpha}J_{\mathrm{En}}$, where $\bar\alpha$ is the @{term:def:codomain-of-a-map/image} of $\alpha$ in the cusp @{term:def:lattice/lattice}, since $w_\alpha$ fixes $e$ and descends to $w_{\bar\alpha}$.

For which geometric cusps is this action compatible with the full discriminant gluing and the geometric @{term:def:endomorphism-monoid/involution}? This compatibility is required for a @{term:def:folding-bc} theorem.

## Gram data of the square K3 cusp diagram {#sec-gram-correction}

In the square K3 cusp diagram of AEGS, the two @{term:def:coxeter-vinberg-diagram/black} roots $\alpha_{20}$ and $\alpha_{21}$ both have square $-4$.
The @{term:def:coxeter-diagram-edge/edge} joining them is thick.
Therefore $(\alpha_{20},\alpha_{21})=4$.

The value $2$ gives a Gram matrix of @{term:def:rank-of-free-module/rank} $20$, incompatible with the rank-$18$ cusp @{term:def:lattice/lattice}.
The value $4$ gives the correct @{term:def:coxeter-subdiagram/rank} $18$.

## Wall-slice diagrams {#sec-wall-slices}

The intersections of the Enriques chambers with the white-root hyperplanes, using the Gram entry of @sec-gram-correction, give the four arrangements

$$
G_{\mathrm{slice}}^2,
\quad
G_{\mathrm{slice}}^3,
\quad
G_{\mathrm{slice}}^4,
\quad
G_{\mathrm{slice}}^5.
$$

The chosen roots are $\alpha_{10}$, $\alpha_0$, $\alpha_6$, and $\alpha_{16}$, respectively.
These @{term:not:coxeter-polytope-faces/walls} form [complete]{.other-sense} @{term:def:weyl-chamber/simple-systems} by @prop:coble-recorded-facets-are-arithmetic-chambers.

::: {.theorem #thm:one-cusp-lattice title="one cusp lattice for every $0$-cusp of $\bD(T_\Co)$"}
Let $\Gamma\le\Orth(T_\Co)$ be any @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup} and let $e$ be a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} of $T_\Co$ whose line is a $0$-cusp of $\bD(T_\Co)/\Gamma$.
Then
$$e^{\perp}/\bZ e\cong I_{1,8}(2).$$
In particular the four $0$-cusps of $\bD(T_\Co)/R_{\gent}$ and the one $0$-cusp of $F^{\mathrm{un}}_{\Co}$ have one and the same cusp @{term:def:lattice/lattice}, and the Coxeter data by which they differ are the @{term:def:codomain-of-a-map/images} $\Gamma_e\le\Orth(I_{1,8}(2))$ of their @{term:def:group-orbit/stabilizers}, not the @{term:def:lattice/lattice}.
:::

::: {.proof proves="thm:one-cusp-lattice"}
By @prop:tco-as-twist, $T_\Co=I_{2,9}(2)$, and $O^+(T_\Co)$ is transitive on the @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $T_\Co$ (@thm:unpolarized-cusps, whose proof is @lem:I29-plus-line-transitivity).
So there is an isometry $g$ of $T_\Co$ with $g(e)=e_0$ for the representative $e_0$ of @thm:unpolarized-cusps; it carries $\bZ e$ onto $\bZ e_0$ and hence induces an isometry $e^{\perp}/\bZ e\to e_0^{\perp}/\bZ e_0$, which is $I_{1,8}(2)$ by that theorem.
:::

::: {.remark #rmk:what-this-fixes-in-prob-coxeter-completeness-and-what-it-leaves title="The lattice, parabolic image and chamber are different inputs"}
All four @{term:def:hsd-arithmetic-subgroup/arithmetic} cusps have the @{term:def:lattice/lattice} $K_v=v^\perp/\bZ v\cong I_{1,8}(2)$ by @thm:one-cusp-lattice. Their @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/images} need not coincide. The finite datum to reduce is the entire decomposition $A_{T_\Co}=\langle c\rangle\perp H\perp V$ preserved by $P=O(H)\times O(V)$, where $c=[h/2]$, $H=A_{U(2)}$ and $V=A_{E_8(-2)}$. The @{term:def:two-elementary-isotropic-types/characteristic} class $c$ alone cannot distinguish the four @{term:def:codomain-of-a-map/images}: every discriminant isometry fixes it.

Let $R=\rho_{T_\Co}^{-1}(P)$ be the full @{term:def:congruence-group/congruence-group}. For the connected type-IV @{term:def:hsd-period-domain/domain} the fixed @{term:def:group/group} is $\Gamma^{\mathrm{lab}}_{\Co,2}=R\cap O^+(T_\Co)$ of @thm:B25; this concerns that theorem's cover-tuple stack, with the [comparison]{.other-sense} to other surface functors stated separately. It is not the member-dependent chamber @{term:def:group/group} $\Gamma^{\mathrm{dir}}_{\Co,2,b}$.
:::

::: {.lemma #lem:cusp-image-is-finite title="Exact integral parabolic image from the finite quadratic datum"}
Fix a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} $v\in T_\Co$, put $x=[v/2]\in A_{T_\Co}$, $K_v=v^\perp/\bZ v$, and $P_x=\Stab_P(x)$. The identification
$$
A_{K_v}\cong x^\perp/\langle x\rangle
$$
uses orthogonality for the @{term:def:discbil}. Then
$$
G_v:=\operatorname{im}\qty{\Stab_R(v)\longrightarrow O(K_v)}
 =\rho_{K_v}^{-1}\!\qty{\operatorname{im}\qty{P_x\longrightarrow O(x^\perp/\langle x\rangle)}}.
$$
The integral @{term:def:elliptic-subdiagram/parabolic} @{term:def:kernel-cokernel} is infinite. Its @{term:def:codomain-of-a-map/image} on the finite @{term:def:metric-dual/discriminant-group} is the finite @{term:def:kernel-cokernel} needed to correct a block lift; finiteness of the discriminant datum is not finiteness of that integral @{term:def:kernel-cokernel}.

Choose a positive-cone sheet of $K_v\otimes\bR$ compatible with the [domain]{.other-sense} component and the oriented ray $\bR_{>0}v$. The @{term:def:codomain-of-a-map/image} of $\Stab_{\Gamma^{\mathrm{lab}}_{\Co,2}}(v)$ is $G_v^+=G_v\cap O^+(K_v)$. The unoriented line @{term:def:group-orbit/stabilizer} also contains the central sign, which acts trivially after projectivization.
:::

::: {.proof proves="lem:cusp-image-is-finite"}
[Split]{.other-sense} $T_\Co=U(2)\perp K_v$ with $U(2)=\langle v,w\rangle$, $(v,w)=2$, as in @thm:one-cusp-lattice and @prop:cusp-stabilizer-orthogonal-coble. The @{term:def:kernel-cokernel} of $\Stab_{O(T_\Co)}(v)\to O(K_v)$ consists exactly of the isometries
$$
u_t(v)=v,\qquad u_t(z)=z-\frac{(z,t)}2v,\qquad
u_t(w)=w+t-\frac{t^2}{4}v,
\quad z\in K_v,\quad t\in K_v,\quad t^2\in4\bZ.
$$
Indeed, the $K_v$ component of the @{term:def:codomain-of-a-map/image} of $w$ determines $t$, and preservation of its square and all pairings determines the remaining coefficients. The displayed formula is integral, @{term:def:form-categories/preserves} the form and has inverse $u_{-t}$. Taking nonzero $t$ in $2K_v$ proves that this @{term:def:kernel-cokernel} is infinite.

Write $y=[w/2]$ and $a=[t/2]$. Its discriminant action is
$$
x\mapsto x,\qquad y\mapsto y+a-q(a)x,\qquad
z\mapsto z-2b(z,a)x\quad(z\in A_{K_v}),
$$
where $q(a)$ is integral modulo $2$. Every such $a$ has a representative $t/2$ with $t^2\in4\bZ$. Conversely, a discriminant isometry fixing $x$ and acting trivially on $x^\perp/\langle x\rangle$ must send $y$ to $y+a+\lambda x$; its square forces $\lambda=q(a)$ and integral $q(a)$, and its pairings with $y$ force the displayed action on $A_{K_v}$. Thus the integral unipotents surject onto this finite @{term:def:hsd-parabolic-subgroup/parabolic} @{term:def:kernel-cokernel}.

For $g\in O(K_v)$, the block lift $1_{U(2)}\perp g$ can therefore be corrected by an integral $u_t$ to have discriminant action $p\in P_x$ exactly when $\rho_{K_v}(g)$ is the action induced by $p$. This proves both inclusions in the formula. The block lift @{term:def:group-orbit/preserves} the type-IV component exactly when $g$ @{term:def:group-orbit/preserves} the chosen positive-cone sheet, and the unipotents preserve that component, proving the assertion for $G_v^+$.
:::

::: {.lemma #lem:root-reflections-in-the-labelled-cusp title="Short reflections belong to every congruence cusp image"}
Every $(-2)$-reflection of $K_v$ belongs to $G_v^+$.
:::

::: {.proof proves="lem:root-reflections-in-the-labelled-cusp"}
For $r^2=-2$, $s_r(z)=z+(z,r)r$. For $z\in K_v^*$ the coefficient $(z,r)$ is integral, so $s_r$ is trivial on $A_{K_v}$. The inverse-image formula of @lem:cusp-image-is-finite places it in $G_v$, and @{term:def:reflection-in-a-vector/reflection} in a negative vector @{term:def:group-orbit/preserves} the positive-cone sheet.
:::

::: {.lemma #lem:cusp-image-is-the-stabilizer-of-a-class title="The characteristic-class description at the pure hyperbolic cusp"}
For the representative $v=e$ of the displayed $U(2)$ summand, corresponding to cusp $2$, the quotient is $K=\langle h\rangle\perp E_8(-2)$ and
$$
G_v=\rho_K^{-1}\qty{O(A_K)}=O(K)
 =\rho_K^{-1}\qty{\Stab_{O(A_K)}([h/2])}.
$$
This single-class formula is special to this representative; it is not the formula for the other three cusps.
:::

::: {.proof proves="lem:cusp-image-is-the-stabilizer-of-a-class"}
Here $x=[e/2]\in H$ is nonzero singular and $x^\perp/\langle x\rangle=\langle c\rangle\perp V$. Reduction of $P_x$ gives all of $O(V)$. Every isometry of $A_K$ fixes its @{term:def:two-elementary-isotropic-types/characteristic} class $c=[h/2]$ and restricts to an arbitrary isometry of $V=c^\perp$, so this is all of $O(A_K)$. Apply @lem:cusp-image-is-finite.
:::

::: {.theorem #thm:labelled-chamber-is-the-unpolarized-chamber title="The cusp-2 chamber is the full nine-wall chamber"}
At the representative of @lem:cusp-image-is-the-stabilizer-of-a-class, $G_v^+=O^+(K)$ and its @{term:def:reflection-in-a-vector/reflection} subgroup is $W^{(2,4)}(K)$. Its chamber is the nine-wall chamber of @thm:unpolarized-coxeter. The other three degree-two cusps have the different @{term:def:group/groups} and chambers of @thm:coble-four-arithmetic-cusp-groups.
:::

::: {.proof proves="thm:labelled-chamber-is-the-unpolarized-chamber"}
The equality of @{term:def:group/groups} is @lem:cusp-image-is-the-stabilizer-of-a-class. The full @{term:def:reflection-in-a-vector/reflection} chamber for the @{term:def:lattice/lattice} with invariants $(r,a,\delta)=(9,9,1)$ is [@AN06, §7.1, Table 1 and §9.4.5, case 10a], also recorded in @thm:unpolarized-coxeter.
:::

::: {.theorem #thm:coble-four-arithmetic-cusp-groups title="The four arithmetic cusp images and their full reflection chambers"}
Let $Q=(x^\perp\cap c^\perp)/\langle x\rangle$, an eight-dimensional plus-type binary quadratic space. Write $x=(a,b)\in H\perp V$, let $D_x$ be the @{term:def:codomain-of-a-map/image} of $P_x$ on $Q$, and let $\widetilde D_x$ be its @{term:def:codomain-of-a-map/inverse-image} in $W(E_8)\to O(Q)$. Put $N=W^{(-2)}(K)$, and let $W_v$ be generated by all integral hyperplane @{term:def:reflection-in-a-vector/reflections} belonging to $G_v^+$. Then
$$
G_v^+=N\rtimes\widetilde D_x,\qquad W_v=N\rtimes W(R_x),
\qquad G_v^+=W_v\rtimes S_v^+,
$$
where $S_v^+$ is the @{term:def:group-orbit/stabilizer} of a chosen chamber and the data are as follows.

| Cusp | Type of $(a,b)$ | $D_x\le O(Q)$ | $R_x$ | AN chamber | @{term:not:coxeter-polytope-faces/initial-walls} | $[O(Q):D_x]$ | $|S_v^+|$ |
|---|---|---|---|---|---:|---:|---:|
| $2$ | nonzero singular, $0$ | $O(Q)$ | $E_8$ | $10a$ | $9$ | $1$ | $1$ |
| $3$ | both anisotropic | @{term:def:group-orbit/stabilizer} of the anisotropic class $[a]=[b]$ | $E_7+A_1$ | $10i$ | $11$ | $120$ | $1$ |
| $4$ | both nonzero singular | @{term:def:group-orbit/stabilizer} of the nonzero singular class $[a]=[b]$ | $D_8$ | $10f$ | $10$ | $135$ | $1$ |
| $5$ | $0$, nonzero singular | $O(H)\times O^+(6,2)$ | $A_7+A_1$ | $10c$ | $13$ | $4320$ | $2$ |

All four chambers have finite @{term:def:hyperbolic-volume}. For the full @{term:def:group/group} defined using $R$ one has
$$
G_v=\{\pm1_K\}\times G_v^+.
$$
The action of $S_v^+$ on inward @{term:def:facet-maximal-face/facet} normals is @{term:def:permutation-representation/faithful}. The full @{term:def:group/group}'s @{term:def:projective-action} factors through its quotient by the central sign.
:::

::: {.proof proves="thm:coble-four-arithmetic-cusp-groups"}
For cusp $2$, @{term:def:elliptic-subdiagram/parabolic} reduction retains $V$. At cusps $3$ and $4$, it fixes $[a]=[b]$. An element of $P_x$ acting trivially on $Q$ fixes $b^\perp\subset V$ pointwise, because its $H$ component is zero there, whereas a nonzero multiple of $x$ has nonzero $H$ component. Such an isometry is the identity, or the transvection in $b$ when $b$ is anisotropic. In case $3$ the @{term:def:kernel-cokernel} is the order-two pair of transvections in $a,b$; in case $4$ it is trivial. Comparing @{term:def:group-orbit/stabilizer} orders in the isometric plus spaces $V,Q$ gives the full @{term:def:group-orbit/stabilizers} stated. In case $5$, splitting a @{term:def:hyperbolic-plane} through $b$ realizes every isometry of $b^\perp/\langle b\rangle$, giving the displayed product. The first three indices count the appropriate vector @{term:def:group-orbit/orbits}. The last counts @{term:def:hyperbolic-plane/hyperbolic-planes}: $135$ nonzero singular vectors, $64$ singular partners pairing to $1$, and two ordered @{term:def:isotropic-basis-hyperbolic-plane/hyperbolic-bases} per plane give $135\cdot64/2=4320$.

The @{term:def:lattice/lattice} result used next is [@AN06, §7.1 and the proof of Lemma 7.12, case $N=10$]:
$$
O^+(K)=W^{(2,4)}(K)=N\rtimes W(E_8),\qquad
W(E_8)\twoheadrightarrow O(Q),\quad\ker=\{\pm1_{E_8}\}.
$$
Short @{term:def:reflection-in-a-vector/reflections} act trivially on the discriminant, so the inverse-image formula gives $G_v^+=N\rtimes\widetilde D_x$. The long @{term:def:reflection-in-a-vector/reflections} are the $N$-conjugates of finite $E_8$ root @{term:def:reflection-in-a-vector/reflections}. Those lying in $G_v^+$ are exactly the ones whose anisotropic transvections belong to $D_x$.

These finite root subsystems can be checked in the unscaled positive $E_8$. Opposite root pairs represent the $120$ anisotropic classes bijectively: two distinct nonopposite congruent roots would have a half-difference of positive [even]{.other-sense} @{term:not:lattice-basic-invariants} less than $2$. Fixing an anisotropic class gives its perpendicular $E_7$ and its own $A_1$. For the singular class [represented]{.other-sense} by $2e_1$, exactly the integral roots $\pm e_i\pm e_j$ pair evenly, giving $D_8$. For a @{term:def:hyperbolic-plane} choose the singular classes [represented]{.other-sense} by
$$
X=2e_1,\qquad Y=(3/2,-1/2,1/2,\ldots,1/2).
$$
Their @{term:not:lattice-basic-invariants/norms} are $4$ and their mutual pairing is [odd]{.other-sense}. The plane's anisotropic root is $X-Y$; the roots in its @{term:def:orthogonal-complement/orthogonal-complement} modulo $2$ form $A_7$, @{term:def:orthogonal-complement/orthogonal} to that root. This gives $A_7+A_1$. Hence $W_v=N\rtimes W(R_x)$.

The chamber construction and its @{term:not:coxeter-polytope-faces} vectors are [@AN06, Theorem 6.4 and §9.4.5, cases $10a,10i,10f,10c$]. The normal @{term:def:reflection-in-a-vector/reflection} subgroup acts simply transitively on its chambers, so every element of $G_v^+$ has a unique product of an element of $W_v$ and a chamber @{term:def:group-orbit/stabilizer}. The @{term:not:coxeter-polytope-faces/walls} span $K_\bR$, so a @{term:def:group-orbit/stabilizer} fixing their @{term:def:saturation/primitive} inward normals is the identity. The orders follow from $|W(E_8)|=696729600$, $|W(E_7+A_1)|=5806080$, $|W(D_8)|=2^7\,8!$, $|W(A_7+A_1)|=2\,8!$ and the finite indices above. Each $W_v$ has finite @{term:def:index} in $O^+(K)$, proving finite volume. Finally $1_{U(2)}\perp(-1_K)$ has trivial discriminant action and reverses the positive-cone sheet, proving the central-sign decomposition.
:::

::: {.proposition #prop:coble-recorded-facets-are-arithmetic-chambers title="Sterk facets and the four reflection chambers"}
For the four embeddings and root lists used in @thm:coble-pair-semifan, the distinct projected @{term:not:coxeter-polytope-faces/walls} are the @{term:not:coxeter-polytope-faces/walls} of a fundamental chamber of the @{term:def:group/group} $W_v$ of @thm:coble-four-arithmetic-cusp-groups.
:::

::: {.proof proves="prop:coble-recorded-facets-are-arithmetic-chambers"}
Use $p=\alpha+(\alpha,\delta)\delta/2$ for each listed @{term:not:coxeter-polytope-faces} root $\alpha$ other than $\delta$. The integral vectors are those in \texttt{computations/reports/coble\_enriques-white-root-facets.py}; the [complete]{.other-sense} square, integrality and proportional-hyperplane tests are also the inputs to @thm:coble-pair-semifan. There are $9,11,10,13$ distinct @{term:def:saturation/primitive} normals, all integral in $K_v$, with squares $-2$ or $-4$.

Number the input roots by the one-based \texttt{ROOTS} lists in that file. Let $i$ denote the $i$th simple-root class in $V$, and put $I=2+5+7$ in the binary space. In every row the $h$ coordinate of $p$ is [even]{.other-sense}.

| Cusp | Long-normal indices | Classes of $p/2$ |
|---|---|---|
| $2$ | $1,\ldots,8$ | $1,\ldots,8$ in $V$ |
| $3$ | $1,\ldots,7,9$ | $1,\ldots,7,I$ in $V$ |
| $4$ | $1,\ldots,7,9$ | $2,\ldots,8,I$ in $V$ |
| $5$ | $1,\ldots,8$ | $2,3,4,5,6,7$ in $V$, $[(e'+f')/2]$ in $H$, $I$ in $V$ |

The formula for a long @{term:def:reflection-in-a-vector/reflection} induces the @{term:def:orthogonal-complement/orthogonal} transvection in $[p/2]$. Each displayed class lies entirely in $H$ or $V$, so that transvection @{term:def:group-orbit/preserves} the decomposition and belongs to $P$. Short @{term:def:reflection-in-a-vector/reflections} have trivial discriminant action. The integral @{term:def:reflection-in-a-vector/reflections} therefore belong to $R$, fix $v$ and preserve the positive sheet. This proves $W_{\mathrm{facet}}\subseteq W_v$.

For the [exact]{.other-sense} Gram [comparison]{.other-sense}, the AN normal order in [@AN06, §9.4.5] maps to these original facet-node labels:

| Cusp | AN order mapped to the @{term:def:facet-maximal-face/facet} labels | AN @{term:def:based-module} indices of Gram determinant absolute value $512$ |
|---|---|---|
| $2$ | $3,4,2,1,5,6,7,8,9$ | $1,2,3,4,5,6,7,8,9$ |
| $3$ | $3,12,2,1,6,7,8,10,9,4,11$ | $1,2,3,4,5,6,7,9,10$ |
| $4$ | $10,6,1,2,3,4,5,11,8,7$ | $1,2,3,4,5,6,7,9,10$ |
| $5$ | $14,2,1,8,7,6,5,4,9,3,13,12,10$ | $1,2,3,4,5,6,7,9,11$ |

The entries are obtained by $(p_i,p_j)=(\alpha_i,\alpha_j)+(\alpha_i,\delta)(\alpha_j,\delta)/2$ and the published AN coordinate vectors; thus this is an equality of Gram matrices including @{term:not:lattice-basic-invariants/norms} and all pairings. Each indicated subset is an integral @{term:def:based-module}, because its determinant equals $|\det K_v|=512$. The resulting integral isometry carries the entire AN inward-wall set to the @{term:def:facet-maximal-face/facet} normals. The @{term:def:facet-maximal-face/facet} @{term:def:reflection/reflection-group} and $W_v$ consequently have equal finite @{term:def:covolume}. Together with the proved inclusion, the @{term:def:index}/@{term:def:covolume} formula gives $W_{\mathrm{facet}}=W_v$.
:::

::: {.proposition #prop:coble-cusp-root-orbits title="Root-line orbits for the four cusp images"}
For either [length]{.other-sense}, the @{term:def:group-orbit/orbits} of all root lines under $G_v^+$ are the $D_x$-orbits on the $120$ anisotropic classes of $Q$. The two [lengths]{.other-sense} are not identified with each other.

| Cusp | Short-root-line @{term:def:group-orbit/orbits} | All long-root-line @{term:def:group-orbit/orbits} | Finite class-orbit sizes | Long-root @{term:def:group-orbit/orbits} whose @{term:def:reflection-in-a-vector/reflections} belong to $G_v$ |
|---|---:|---:|---|---|
| $2$ | $1$ | $1$ | $120$ | $120$ |
| $3$ | $3$ | $3$ | $1,63,56$ | $1,63$ |
| $4$ | $2$ | $2$ | $56,64$ | $56$ |
| $5$ | $4$ | $4$ | $1,28,35,56$ | $1,28$ |

The sizes count finite @{term:def:lattice-discriminant-class/discriminant-classes}, not @{term:def:lattice/lattice} vectors. For signed roots the same counts hold under the full @{term:def:group/group} $G_v$, which contains $-1_K$.
:::

::: {.proof proves="prop:coble-cusp-root-orbits"}
The short-root chamber of $N$ is the union of the full chambers under $W(E_8)$; its $240$ inward @{term:not:coxeter-polytope-faces} normals are $h+\beta$, with $\beta$ a root of $E_8(-2)$ [@AN06, §9.4.5]. Distinct such @{term:not:coxeter-polytope-faces/walls} have nonnegative [even]{.other-sense} pairings, so their @{term:def:coxeter-diagram/coxeter-graph} has no [odd]{.other-sense} finite @{term:def:coxeter-diagram-edge/edge}. Each gives a different conjugacy class of simple @{term:def:reflection-in-a-vector/reflections} in $N$: odd-edge components classify such classes, since [odd]{.other-sense} dihedral relations give conjugacy while the Coxeter abelianization distinguishes the components. As $G_v^+=N\rtimes\widetilde D_x$ and $-1_{E_8}\in\widetilde D_x$, its @{term:def:group-orbit/orbits} correspond exactly to $D_x$-orbits on the $120$ opposite root pairs.

Every long @{term:def:reflection-in-a-vector/reflection} is an $N$-conjugate of a finite $E_8$ root @{term:def:reflection-in-a-vector/reflection}. This follows from the full chamber and $O^+(K)=N\rtimes W(E_8)$. Distinct finite @{term:def:reflection-in-a-vector/reflections} have different projections to $W(E_8)$, which conjugation by $N$ cannot change. Their $G_v^+$-orbits therefore give the same finite $D_x$-orbits, including the long @{term:def:reflection-in-a-vector/reflections} excluded from $G_v$.

At cusp $3$, the invariants are equality with the distinguished anisotropic class, orthogonality without equality, and nonorthogonality. At cusp $4$, they are orthogonality or nonorthogonality to the distinguished nonzero singular class. Witt extension gives transitivity on each of these sets. At cusp $5$, write $Q=H\perp Q_6$; the four types are
$$
(\text{anisotropic},0),\quad(0,\text{anisotropic}),\quad
(\text{anisotropic},\text{nonzero singular}),\quad
(\text{nonzero singular},\text{anisotropic}).
$$
Their sizes are $1,28,35,2\cdot28$. The sizes in the other rows are obtained from the plus-type binary quadratic forms, or directly by substituting the $256$ vectors into $q(z)=z_1z_2+z_3z_4+z_5z_6+z_7z_8$ and the stated equality/orthogonality tests. Finally the admitted transvections are exactly those in the finite @{term:def:reflection-in-a-vector/reflection} subsystems of @thm:coble-four-arithmetic-cusp-groups, giving the last column.
:::

::: {.remark #rmk:what-this-withdraws-and-why-the-earlier-census-differed title="The coordinate class and the characteristic class"}
The coordinate classes $[H_0/2]$ and $[h/2]$ in $I_{1,8}(2)$ are different: the former has perpendicular @{term:def:lattice/lattice} $\langle-2\rangle^8$, the latter $E_8(-2)$. At cusp $2$ the @{term:def:hsd-parabolic-subgroup/parabolic} @{term:def:codomain-of-a-map/image} is $O(K)$. At the other cusps it is the @{term:def:codomain-of-a-map/inverse-image} of the action of $P_x$ from @lem:cusp-image-is-finite. Conjugation of the whole subgroup $P$ transports these @{term:def:codomain-of-a-map/images}; the @{term:def:two-elementary-isotropic-types/characteristic} class alone does not distinguish them.
:::

::: {.remark #rmk:the-lifting-theory-the-earlier-form-of-this-section-said-was-needed title="Parabolic images and root orbits"}
The integral lift correction is @lem:cusp-image-is-finite, and the four @{term:def:reflection-group/reflection-groups} are @thm:coble-four-arithmetic-cusp-groups. The @{term:def:facet-maximal-face/facet} and vertex calculations of @thm:coble-pair-semifan are also recorded in [research#781](https://github.com/dzackgarza/research/issues/781#issuecomment-7151621337).

Which roots represent effective component curves, with which relevance markings, in Coble degenerations? How do their KSBA contractions compare with these chambers? These are the geometric questions of @warn:coble-marking, @prob:affine-realization, @prob:algebraic-extension and @prob:component-classification.

Root @{term:def:group-orbit/orbits} whose @{term:def:reflection-in-a-vector/reflections} belong to $G_v$ are the chamber-stabilizer @{term:def:group-orbit/orbits} on the connected components of the graph of [odd]{.other-sense} finite Coxeter @{term:def:coxeter-diagram-edge/edges}. Individual @{term:not:coxeter-polytope-faces} @{term:def:group-orbit/orbits} under $S_v^+$ alone are not root @{term:def:group-orbit/orbits}: generators on an [odd]{.other-sense} Coxeter @{term:def:coxeter-diagram-edge/edge} are conjugate, while Coxeter abelianization distinguishes different odd-edge components. This describes roots whose @{term:def:reflection-in-a-vector/reflections} belong to $G_v$; roots whose @{term:def:reflection-in-a-vector/reflections} are excluded require their own $D_x$-orbit calculation.
:::

::: {.problem #prob:coxeter-completeness title="Cusp subdiagrams and arithmetic group actions"}
For the degree-two cover-tuple @{term:def:group/group} $\Gamma^{\mathrm{lab}}_{\Co,2}$, @thm:one-cusp-lattice gives the cusp @{term:def:lattice/lattice}, @thm:coble-four-arithmetic-cusp-groups gives the @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/images} and chamber @{term:def:group/groups}, and @prop:coble-recorded-facets-are-arithmetic-chambers identifies their [complete]{.other-sense} @{term:def:weyl-chamber/simple-systems}.

What are all [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} and @{term:def:elliptic-subdiagram/elliptic-subdiagrams} modulo each full @{term:def:hsd-arithmetic-subgroup/arithmetic} cusp @{term:def:group/group}?

For every zero-cusp of each other polarized Coble moduli functor, determine its @{term:def:hsd-arithmetic-subgroup/arithmetic} cusp @{term:def:lattice/lattice} and @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/image}. Compute the simple roots by Vinberg's algorithm or a two-sided root-link theorem, prove that they bound a fundamental chamber, and determine the chamber @{term:def:endomorphism-monoid/automorphism-group} and the @{term:def:reflection-in-a-vector/reflection} @{term:def:index}. Enumerate all [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} and @{term:def:elliptic-subdiagram/elliptic-subdiagrams} modulo the full cusp @{term:def:group/group}. How do these @{term:def:lattice/lattices}, @{term:def:group/groups}, chambers and @{term:def:coxeter-subdiagram} @{term:def:group-orbit/orbits} compare with those of $\Gamma^{\mathrm{lab}}_{\Co,2}$?
:::

The @{term:def:reflection-in-a-vector/reflections} of $T_\Co$ that lie in $\widetilde\Orth^+(T_\Co)$ are given by @prop:gamma-co-reflective-set, and the @{term:def:index} in $\widetilde\Orth^+(T_\Co)$ of the @{term:def:group/group} they generate is @qst:gamma-co-generators.

## Appendix: wall-slice arrangements {#sec-appendix-wall-slices}

The four arrangements are the chambers of @prop:coble-recorded-facets-are-arithmetic-chambers, with the Gram entry of @sec-gram-correction.

@{term:def:coxeter-vinberg-diagram/initial-white} vertices below have square $-2$ and @{term:def:coxeter-vinberg-diagram/black} vertices have square $-4$.
A double arrow denotes the non-simply-laced Coxeter @{term:def:coxeter-diagram-edge/edge} between roots of unequal [length]{.other-sense}; $==$ denotes a thick @{term:def:coxeter-diagram-edge/edge}; and $\cdots$ denotes a @{term:def:coxeter-vinberg-diagram/dotted} @{term:def:coxeter-diagram-edge/edge}.

### Slice over the triangular AEGS cusp {#sec-slice-2}

The arrangement $G_{\mathrm{slice}}^2$ has nine vertices.
The vertices $c_0,\ldots,c_7$ are @{term:def:coxeter-vinberg-diagram/black} and $c_8$ is @{term:def:coxeter-vinberg-diagram/white}.
Its @{term:def:coxeter-diagram-edge/edges} are

$$
c_0-c_3,
\qquad
c_1-c_2-c_3-c_4-c_5-c_6-c_7\dto c_8.
$$

This arrangement agrees with the standard unpolarized chamber after a relabelling.

### First square-cusp slice {#sec-slice-3}

The @{term:def:coxeter-vinberg-diagram/white} vertices are $c_0,c_7,c_8$ and the @{term:def:coxeter-vinberg-diagram/black} vertices are $c_1,\ldots,c_6,c_9,c_{10}$.
The nonzero @{term:def:coxeter-diagram-edge/edges} are

$$
c_0\dto c_1,
\qquad
c_0==c_8,
$$

$$
c_1-c_2-c_3-c_4-c_5-c_6\dto c_7,
$$

$$
c_3-c_9,
\qquad
c_7\dto c_{10},
\qquad
c_8\cdots c_{10}.
$$

### Second square-cusp slice {#sec-slice-4}

The @{term:def:coxeter-vinberg-diagram/white} vertices are $c_5,c_7$ and all other displayed vertices are @{term:def:coxeter-vinberg-diagram/black}.
The @{term:def:coxeter-diagram-edge/edges} are

$$
c_0-c_1-c_2-c_3-c_4\dto c_5,
$$

$$
c_0-c_6\dto c_7,
\qquad
c_0-c_8,
\qquad
c_4-c_9.
$$

### Third square-cusp slice {#sec-slice-5}

The @{term:def:coxeter-vinberg-diagram/white} vertices are $c_0,c_8,c_9,c_{10},c_{11}$ and the @{term:def:coxeter-vinberg-diagram/black} vertices are $c_1,\ldots,c_7,c_{12}$.
The @{term:def:coxeter-diagram-edge/edges} are

$$
c_0\dto c_1,
\qquad
c_0\dto c_7,
\qquad
c_0==c_{11},
$$

$$
c_1-c_2-c_3-c_4-c_5-c_6-c_7,
$$

$$
c_2\dto c_8,
\qquad
c_4\dto c_9,
\qquad
c_6\dto c_{10},
$$

$$
c_8\dto c_{12},
\qquad
c_{10}\dto c_{12},
\qquad
c_9==c_{11},
\qquad
c_{11}\cdots c_{12}.
$$
