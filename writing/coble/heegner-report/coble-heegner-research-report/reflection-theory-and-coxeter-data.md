# Reflection theory and Coxeter data {#sec-coxeter}

## The unpolarized cusp chamber {#sec-unpolarized-coxeter}

Write

\[
I_{1,8}(2)
 =\bZ H_0\oplus\bigoplus_{i=1}^8\bZ E_i,
\qquad
H_0^2=2,
\qquad
E_i^2=-2.
\]

Define

\[
r_0=H_0-E_1-E_2-E_3,
\]

\[
r_i=E_i-E_{i+1}\quad(1\le i\le7),
\qquad
r_8=E_8.
\]

Then

\[
r_0^2=\cdots=r_7^2=-4,
\qquad
r_8^2=-2.
\]

::: {.theorem #thm:unpolarized-coxeter title="unpolarized Coble Coxeter chamber"}
A fundamental chamber (@cons:chamber-cone) for the reflection group (@def:reflection-group) (@def:group) of $I_{1,8}(2)$ is defined, for

\[
x=aH_0-\Sum_{i=1}^8b_iE_i,
\]

by

\[
b_1\ge b_2\ge\cdots\ge b_8\ge0,
\qquad
 a\ge b_1+b_2+b_3.
\]

The simple roots are $r_0,\ldots,r_8$.
The diagram is the chain

\[
r_1-r_2-r_3-r_4-r_5-r_6-r_7\dto r_8
\]

with $r_0$ attached to $r_3$ by a single edge.
:::

::: {.proof}
Signed permutations of the $E_i$ reduce to the ordered region, and the Cremona reflection in $r_0$ reduces the final inequality.
This is the standard Vinberg chamber for $I_{1,8}$, with the form scaled by $2$.

The unique maximal parabolic subdiagram (@def:parabolic-subdiagram) is obtained by deleting $r_1$ and has type $\widetilde B_7$.
The rank-$8$ elliptic subdiagrams (@def:elliptic-subdiagram) are listed in @tbl-unpolarized-elliptic.

| Deleted node | Elliptic type |
| :--- | :--- |
| $r_0$ | $B_8$ |
| $r_2$ | $A_1+B_7$ |
| $r_3$ | $A_1+A_2+B_5$ |
| $r_4$ | $A_4+B_4$ |
| $r_5$ | $D_5+B_3$ |
| $r_6$ | $E_6+B_2$ |
| $r_7$ | $E_7+A_1$ |
| $r_8$ | $E_8$ |

: Rank-$8$ elliptic subdiagrams of the unpolarized chamber. {#tbl-unpolarized-elliptic}
:::

## Orthogonal wall links {#sec-orthogonal-link}

Let $a$ be a $(-2)$ root in a hyperbolic lattice $M$, and let $b$ be another negative wall normal.
The normal inside $a^\perp$ to the intersection $b^\perp\intersect a^\perp$ is the primitive vector proportional to the orthogonal projection of $b$ to $a^\perp$.

::: {.construction #cons:wall-link title="orthogonal wall link" defines="orthogonal wall link; $b_{\operatorname{link}}$"}
Define

\[
b_{\operatorname{link}}
 :=\operatorname{prim}\bigl(2b+(b,a)a\bigr).
\]
:::

The formula is integral and defines the correct hyperplane in $a^\perp$.
It does not imply that $b_{\operatorname{link}}$ is a root of the orthogonal lattice.

## The composite involution at a cusp {#sec-cusp-coble-involution}

At the full K3-lattice level one has the composite involution $I_{\Co}=w_\alpha I_{\mathrm{En}}$.
If a primitive isotropic line $e$ is orthogonal to $\alpha$, the involutions induce actions on the cusp quotient $e^\perp/e$.
This suggests the cusp-level candidate $J_{\Co}=w_{\bar\alpha}J_{\mathrm{En}}$, where $\bar\alpha$ is the image of $\alpha$ in the cusp lattice.

This formula is not yet a direct folding theorem.
One must prove that the cusp action lifts through the full discriminant gluing and corresponds to the geometric involution, just as AEGS separately prove their lifting lemma.

## Gram data of the square K3 cusp diagram {#sec-gram-correction}

In the square K3 cusp diagram of AEGS, the two black roots $\alpha_{20}$ and $\alpha_{21}$ both have square $-4$.
The edge joining them is thick.
Therefore $(\alpha_{20},\alpha_{21})=4$.

The value $2$ gives a Gram matrix of rank $20$, incompatible with the rank-$18$ cusp lattice.
The value $4$ gives the correct rank $18$.

## Candidate wall-slice diagrams {#sec-wall-slices}

With the Gram entry of @sec-gram-correction, intersect selected Enriques chambers with selected white-root hyperplanes.
This produces four explicit hyperplane arrangements, denoted

\[
G_{\mathrm{slice}}^2,
\quad
G_{\mathrm{slice}}^3,
\quad
G_{\mathrm{slice}}^4,
\quad
G_{\mathrm{slice}}^5.
\]

The chosen roots are $\alpha_{10}$, $\alpha_0$, $\alpha_6$, and $\alpha_{16}$, respectively.
Whether the displayed walls form a complete simple system is @prob:coxeter-completeness.

::: {.theorem #thm:one-cusp-lattice title="one cusp lattice for every $0$-cusp of $\bD(T_\Co)$"}
Let $\Gamma\le\Orth(T_\Co)$ be any arithmetic subgroup (@def:hsd-arithmetic-subgroup) and let $e$ be a primitive isotropic vector (@def:isotropic-subspace) of $T_\Co$ whose line is a $0$-cusp of $\bD(T_\Co)/\Gamma$.
Then
$$e^{\perp}/\bZ e\cong I_{1,8}(2).$$
In particular the four $0$-cusps of $\bD(T_\Co)/R_{\gent}$ and the one $0$-cusp of $F^{\mathrm{un}}_{\Co}$ have one and the same cusp lattice, and the Coxeter data by which they differ are the images $\Gamma_e\le\Orth(I_{1,8}(2))$ of their stabilizers (@def:group-orbit), not the lattice.
:::

::: {.proof}
By @prop:tco-as-twist, $T_\Co=I_{2,9}(2)$, and $O^+(T_\Co)$ is transitive on the primitive isotropic vectors of $T_\Co$ (@thm:unpolarized-cusps, whose proof is @lem:I29-plus-line-transitivity).
So there is an isometry $g$ of $T_\Co$ with $g(e)=e_0$ for the representative $e_0$ of @thm:unpolarized-cusps; it carries $\bZ e$ onto $\bZ e_0$ and hence induces an isometry $e^{\perp}/\bZ e\to e_0^{\perp}/\bZ e_0$, which is $I_{1,8}(2)$ by that theorem.
The cusp lattice therefore depends on no orbit (@def:group-orbit), and in particular on no arithmetic group (@def:arithmetic-group).
:::

::: {.remark #rmk:what-this-fixes-in-prob-coxeter-completeness-and-what-it-leaves title="The lattice, parabolic image and chamber are different inputs"}
All four arithmetic cusps have the lattice $K_v=v^\perp/\bZ v\cong I_{1,8}(2)$ by @thm:one-cusp-lattice. Their stabilizer images need not coincide. The finite datum to reduce is the entire decomposition $A_{T_\Co}=\langle c\rangle\perp H\perp V$ preserved by $P=O(H)\times O(V)$, where $c=[h/2]$, $H=A_{U(2)}$ and $V=A_{E_8(-2)}$. The characteristic class $c$ alone cannot distinguish the four images: every discriminant isometry fixes it.

Use $R=\rho_{T_\Co}^{-1}(P)$ for the full congruence group in the following arithmetic statements. For the connected type-IV domain the fixed group is $\Gamma^{\mathrm{lab}}_{\Co,2}=R\cap O^+(T_\Co)$ of @thm:B25; this concerns that theorem's cover-tuple stack, with the comparison to other surface functors stated separately. It is not the member-dependent chamber group $\Gamma^{\mathrm{dir}}_{\Co,2,b}$.
:::

::: {.lemma #lem:cusp-image-is-finite title="Exact integral parabolic image from the finite quadratic datum"}
Fix a primitive isotropic vector $v\in T_\Co$, put $x=[v/2]\in A_{T_\Co}$, $K_v=v^\perp/\bZ v$, and $P_x=\Stab_P(x)$. The identification
\[
A_{K_v}\cong x^\perp/\langle x\rangle
\]
uses orthogonality for the discriminant bilinear form. Then
\[
G_v:=\operatorname{im}\bigl(\Stab_R(v)\longrightarrow O(K_v)\bigr)
 =\rho_{K_v}^{-1}\!\left(\operatorname{im}\bigl(P_x\longrightarrow O(x^\perp/\langle x\rangle)\bigr)\right).
\]
The integral parabolic kernel is infinite. Its image on the finite discriminant group is the finite kernel needed to correct a block lift; finiteness of the discriminant datum is not finiteness of that integral kernel.

Choose a positive-cone sheet of $K_v\otimes\bR$ compatible with the domain component and the oriented ray $\bR_{>0}v$. The image of $\Stab_{\Gamma^{\mathrm{lab}}_{\Co,2}}(v)$ is $G_v^+=G_v\cap O^+(K_v)$. An unoriented line stabilizer and its projective action must retain the central sign separately.
:::

::: {.proof}
Split $T_\Co=U(2)\perp K_v$ with $U(2)=\langle v,w\rangle$, $(v,w)=2$, as in @thm:one-cusp-lattice and @prop:cusp-stabilizer-orthogonal-coble. The kernel of $\Stab_{O(T_\Co)}(v)\to O(K_v)$ consists exactly of the isometries
\[
u_t(v)=v,\qquad u_t(z)=z-\frac{(z,t)}2v,\qquad
u_t(w)=w+t-\frac{t^2}{4}v,
\quad z\in K_v,\quad t\in K_v,\quad t^2\in4\bZ.
\]
Indeed, the $K_v$ component of the image of $w$ determines $t$, and preservation of its square and all pairings determines the remaining coefficients. The displayed formula is integral, preserves the form and has inverse $u_{-t}$. Taking nonzero $t$ in $2K_v$ proves that this kernel is infinite.

Write $y=[w/2]$ and $a=[t/2]$. Its discriminant action is
\[
x\mapsto x,\qquad y\mapsto y+a-q(a)x,\qquad
z\mapsto z-2b(z,a)x\quad(z\in A_{K_v}),
\]
where $q(a)$ is integral modulo $2$. Every such $a$ has a representative $t/2$ with $t^2\in4\bZ$. Conversely, a discriminant isometry fixing $x$ and acting trivially on $x^\perp/\langle x\rangle$ must send $y$ to $y+a+\lambda x$; its square forces $\lambda=q(a)$ and integral $q(a)$, and its pairings with $y$ force the displayed action on $A_{K_v}$. Thus the integral unipotents surject onto this finite parabolic kernel.

For $g\in O(K_v)$, the block lift $1_{U(2)}\perp g$ can therefore be corrected by an integral $u_t$ to have discriminant action $p\in P_x$ exactly when $\rho_{K_v}(g)$ is the action induced by $p$. This proves both inclusions in the formula. The block lift preserves the type-IV component exactly when $g$ preserves the chosen positive-cone sheet, and the unipotents preserve that component, proving the assertion for $G_v^+$.
:::

::: {.lemma #lem:root-reflections-in-the-labelled-cusp title="Short reflections belong to every congruence cusp image"}
Every $(-2)$-reflection of $K_v$ belongs to $G_v^+$.
:::

::: {.proof}
For $r^2=-2$, $s_r(z)=z+(z,r)r$. For $z\in K_v^*$ the coefficient $(z,r)$ is integral, so $s_r$ is trivial on $A_{K_v}$. The inverse-image formula of @lem:cusp-image-is-finite places it in $G_v$, and reflection in a negative vector preserves the positive-cone sheet. This proof applies to every finite subgroup of the discriminant isometry group containing the identity.
:::

::: {.lemma #lem:cusp-image-is-the-stabilizer-of-a-class title="The characteristic-class description at the pure hyperbolic cusp"}
For the representative $v=e$ of the displayed $U(2)$ summand, corresponding to cusp $2$, the quotient is $K=\langle h\rangle\perp E_8(-2)$ and
\[
G_v=\rho_K^{-1}\bigl(O(A_K)\bigr)=O(K)
 =\rho_K^{-1}\bigl(\Stab_{O(A_K)}([h/2])\bigr).
\]
This single-class formula is special to this representative; it is not the formula for the other three cusps.
:::

::: {.proof}
Here $x=[e/2]\in H$ is nonzero singular and $x^\perp/\langle x\rangle=\langle c\rangle\perp V$. Reduction of $P_x$ gives all of $O(V)$. Every isometry of $A_K$ fixes its characteristic class $c=[h/2]$ and restricts to an arbitrary isometry of $V=c^\perp$, so this is all of $O(A_K)$. Apply @lem:cusp-image-is-finite.
:::

::: {.theorem #thm:labelled-chamber-is-the-unpolarized-chamber title="The cusp-2 chamber is the full nine-wall chamber"}
At the representative of @lem:cusp-image-is-the-stabilizer-of-a-class, $G_v^+=O^+(K)$ and its reflection subgroup is $W^{(2,4)}(K)$. Its chamber is the nine-wall chamber of @thm:unpolarized-coxeter. The other three degree-two cusps have the different groups and chambers of @thm:coble-four-arithmetic-cusp-groups.
:::

::: {.proof}
The equality of groups is the preceding lemma. The full reflection chamber for the lattice with invariants $(r,a,\delta)=(9,9,1)$ is [@AN06, §7.1, Table 1 and §9.4.5, case 10a], also recorded in @thm:unpolarized-coxeter.
:::

::: {.theorem #thm:coble-four-arithmetic-cusp-groups title="The four arithmetic cusp images and their full reflection chambers"}
Let $Q=(x^\perp\cap c^\perp)/\langle x\rangle$, an eight-dimensional plus-type binary quadratic space. Write $x=(a,b)\in H\perp V$, let $D_x$ be the image of $P_x$ on $Q$, and let $\widetilde D_x$ be its inverse image in $W(E_8)\to O(Q)$. Put $N=W^{(-2)}(K)$, and let $W_v$ be generated by all integral hyperplane reflections belonging to $G_v^+$. Then
\[
G_v^+=N\rtimes\widetilde D_x,\qquad W_v=N\rtimes W(R_x),
\qquad G_v^+=W_v\rtimes S_v^+,
\]
where $S_v^+$ is the stabilizer of a chosen chamber and the data are as follows.

| Cusp | Type of $(a,b)$ | $D_x\le O(Q)$ | $R_x$ | AN chamber | Walls | $[O(Q):D_x]$ | $|S_v^+|$ |
|---|---|---|---|---|---:|---:|---:|
| $2$ | nonzero singular, $0$ | $O(Q)$ | $E_8$ | $10a$ | $9$ | $1$ | $1$ |
| $3$ | both anisotropic | stabilizer of the anisotropic class $[a]=[b]$ | $E_7+A_1$ | $10i$ | $11$ | $120$ | $1$ |
| $4$ | both nonzero singular | stabilizer of the nonzero singular class $[a]=[b]$ | $D_8$ | $10f$ | $10$ | $135$ | $1$ |
| $5$ | $0$, nonzero singular | $O(H)\times O^+(6,2)$ | $A_7+A_1$ | $10c$ | $13$ | $4320$ | $2$ |

All four chambers have finite hyperbolic volume. For the full group defined using $R$ one has
\[
G_v=\{\pm1_K\}\times G_v^+.
\]
The finite faithful action on inward facet normals is an action of $S_v^+$; the central sign must be removed before making the corresponding projective statement.
:::

::: {.proof}
For cusp $2$, parabolic reduction retains $V$. At cusps $3$ and $4$, it fixes $[a]=[b]$. An element of $P_x$ acting trivially on $Q$ fixes $b^\perp\subset V$ pointwise, because its $H$ component is zero there, whereas a nonzero multiple of $x$ has nonzero $H$ component. Such an isometry is the identity, or the transvection in $b$ when $b$ is anisotropic. In case $3$ the kernel is the order-two pair of transvections in $a,b$; in case $4$ it is trivial. Comparing stabilizer orders in the isometric plus spaces $V,Q$ gives the full stabilizers stated. In case $5$, splitting a hyperbolic plane through $b$ realizes every isometry of $b^\perp/\langle b\rangle$, giving the displayed product. The first three indices count the appropriate vector orbits. The last counts hyperbolic planes: $135$ nonzero singular vectors, $64$ singular partners pairing to $1$, and two ordered hyperbolic bases per plane give $135\cdot64/2=4320$.

The lattice result used next is [@AN06, §7.1 and the proof of Lemma 7.12, case $N=10$]:
\[
O^+(K)=W^{(2,4)}(K)=N\rtimes W(E_8),\qquad
W(E_8)\twoheadrightarrow O(Q),\quad\ker=\{\pm1_{E_8}\}.
\]
Short reflections act trivially on the discriminant, so the inverse-image formula gives $G_v^+=N\rtimes\widetilde D_x$. The long reflections are the $N$-conjugates of finite $E_8$ root reflections. Those lying in $G_v^+$ are exactly the ones whose anisotropic transvections belong to $D_x$.

These finite root subsystems can be checked in the unscaled positive $E_8$. Opposite root pairs represent the $120$ anisotropic classes bijectively: two distinct nonopposite congruent roots would have a half-difference of positive even norm less than $2$. Fixing an anisotropic class gives its perpendicular $E_7$ and its own $A_1$. For the singular class represented by $2e_1$, exactly the integral roots $\pm e_i\pm e_j$ pair evenly, giving $D_8$. For a hyperbolic plane choose the singular classes represented by
\[
X=2e_1,\qquad Y=(3/2,-1/2,1/2,\ldots,1/2).
\]
Their norms are $4$ and their mutual pairing is odd. The plane's anisotropic root is $X-Y$; the roots in its orthogonal complement modulo $2$ form $A_7$, orthogonal to that root. This gives $A_7+A_1$. Hence $W_v=N\rtimes W(R_x)$.

The chamber construction and its wall vectors are [@AN06, Theorem 6.4 and §9.4.5, cases $10a,10i,10f,10c$]. The normal reflection subgroup acts simply transitively on its chambers, so every element of $G_v^+$ has a unique product of an element of $W_v$ and a chamber stabilizer. The walls span $K_\bR$, so a stabilizer fixing their primitive inward normals is the identity. The orders follow from $|W(E_8)|=696729600$, $|W(E_7+A_1)|=5806080$, $|W(D_8)|=2^7\,8!$, $|W(A_7+A_1)|=2\,8!$ and the finite indices above. Each $W_v$ has finite index in $O^+(K)$, proving finite volume. Finally $1_{U(2)}\perp(-1_K)$ has trivial discriminant action and reverses the positive-cone sheet, proving the central-sign decomposition.
:::

::: {.proposition #prop:coble-recorded-facets-are-arithmetic-chambers title="The recorded Sterk facets give the actual four chambers"}
For the four embeddings and root lists used in @thm:coble-pair-semifan, the distinct projected walls are the walls of a fundamental chamber of the actual group $W_v$ of @thm:coble-four-arithmetic-cusp-groups. Equality of diagrams alone is not the assertion: the inclusion of the recorded reflection group in that specific subgroup is part of the proof.
:::

::: {.proof}
Use $p=\alpha+(\alpha,\delta)\delta/2$ for each listed wall root $\alpha$ other than $\delta$. The integral vectors are those in \texttt{computations/reports/coble\_enriques-white-root-facets.py}; the complete square, integrality and proportional-hyperplane tests are also the inputs to @thm:coble-pair-semifan. There are $9,11,10,13$ distinct primitive normals, all integral in $K_v$, with squares $-2$ or $-4$.

Here is the finite discriminant membership check for all the long normals. Number the input roots by the one-based \texttt{ROOTS} lists in that file, not by a different figure convention. Let $i$ denote the $i$th simple-root class in $V$, and put $I=2+5+7$ in the binary space. In every row the $h$ coordinate of $p$ is even.

| Cusp | Long-normal indices | Classes of $p/2$ |
|---|---|---|
| $2$ | $1,\ldots,8$ | $1,\ldots,8$ in $V$ |
| $3$ | $1,\ldots,7,9$ | $1,\ldots,7,I$ in $V$ |
| $4$ | $1,\ldots,7,9$ | $2,\ldots,8,I$ in $V$ |
| $5$ | $1,\ldots,8$ | $2,3,4,5,6,7$ in $V$, $[(e'+f')/2]$ in $H$, $I$ in $V$ |

The formula for a long reflection induces the orthogonal transvection in $[p/2]$. Each displayed class lies entirely in $H$ or $V$, so that transvection preserves the decomposition and belongs to $P$. Short reflections have trivial discriminant action. The integral reflections therefore belong to $R$, fix $v$ and preserve the positive sheet. This proves $W_{\mathrm{facet}}\subseteq W_v$.

For the exact Gram comparison, the AN normal order in [@AN06, §9.4.5] maps to these original facet-node labels:

| Cusp | AN order mapped to the facet labels | AN basis indices of Gram determinant absolute value $512$ |
|---|---|---|
| $2$ | $3,4,2,1,5,6,7,8,9$ | $1,2,3,4,5,6,7,8,9$ |
| $3$ | $3,12,2,1,6,7,8,10,9,4,11$ | $1,2,3,4,5,6,7,9,10$ |
| $4$ | $10,6,1,2,3,4,5,11,8,7$ | $1,2,3,4,5,6,7,9,10$ |
| $5$ | $14,2,1,8,7,6,5,4,9,3,13,12,10$ | $1,2,3,4,5,6,7,9,11$ |

The entries are obtained by $(p_i,p_j)=(\alpha_i,\alpha_j)+(\alpha_i,\delta)(\alpha_j,\delta)/2$ and the published AN coordinate vectors; thus this is an equality of Gram matrices including norms and all pairings. Each indicated subset is an integral basis, because its determinant equals $|\det K_v|=512$. The resulting integral isometry carries the entire AN inward-wall set to the facet normals. The facet reflection group and $W_v$ consequently have equal finite covolume. Together with the proved inclusion, the index/covolume formula gives $W_{\mathrm{facet}}=W_v$.

The numerical equality of these Gram entries is finite substitution in the displayed coordinate lists, not a search conjectured to be exhaustive. Completeness comes from the published fundamental chamber and the inclusion-plus-covolume argument. This certifies the specified integral transcription; a different transcription must pass the same membership and Gram comparison.
:::

::: {.proposition #prop:coble-cusp-root-orbits title="Root-line orbits for the four actual cusp images"}
For either length, the orbits of all root lines under $G_v^+$ are the $D_x$-orbits on the $120$ anisotropic classes of $Q$. The two lengths are not identified with each other.

| Cusp | Short-root-line orbits | All long-root-line orbits | Finite class-orbit sizes | Long-root orbits whose reflections belong to $G_v$ |
|---|---:|---:|---|---|
| $2$ | $1$ | $1$ | $120$ | $120$ |
| $3$ | $3$ | $3$ | $1,63,56$ | $1,63$ |
| $4$ | $2$ | $2$ | $56,64$ | $56$ |
| $5$ | $4$ | $4$ | $1,28,35,56$ | $1,28$ |

The sizes count finite discriminant classes, not lattice vectors. For signed roots the same counts hold under the full group $G_v$, which contains $-1_K$.
:::

::: {.proof}
The short-root chamber of $N$ is the union of the full chambers under $W(E_8)$; its $240$ inward wall normals are $h+\beta$, with $\beta$ a root of $E_8(-2)$ [@AN06, §9.4.5]. Distinct such walls have nonnegative even pairings, so their Coxeter graph has no odd finite edge. Each gives a different conjugacy class of simple reflections in $N$: odd-edge components classify such classes, since odd dihedral relations give conjugacy while the Coxeter abelianization distinguishes the components. As $G_v^+=N\rtimes\widetilde D_x$ and $-1_{E_8}\in\widetilde D_x$, its orbits correspond exactly to $D_x$-orbits on the $120$ opposite root pairs.

Every long reflection is an $N$-conjugate of a finite $E_8$ root reflection. This follows from the full chamber and $O^+(K)=N\rtimes W(E_8)$. Distinct finite reflections have different projections to $W(E_8)$, which conjugation by $N$ cannot change. Their $G_v^+$-orbits therefore give the same finite $D_x$-orbits, including the long reflections excluded from $G_v$.

At cusp $3$, the invariants are equality with the distinguished anisotropic class, orthogonality without equality, and nonorthogonality. At cusp $4$, they are orthogonality or nonorthogonality to the distinguished nonzero singular class. Witt extension gives transitivity on each of these sets. At cusp $5$, write $Q=H\perp Q_6$; the four types are
\[
(\text{anisotropic},0),\quad(0,\text{anisotropic}),\quad
(\text{anisotropic},\text{nonzero singular}),\quad
(\text{nonzero singular},\text{anisotropic}).
\]
Their sizes are $1,28,35,2\cdot28$. The sizes in the other rows are obtained from the plus-type binary quadratic forms, or directly by substituting the $256$ vectors into $q(z)=z_1z_2+z_3z_4+z_5z_6+z_7z_8$ and the stated equality/orthogonality tests. The transitivity proof is what turns that finite count into an orbit count. Finally the admitted transvections are exactly those in the finite reflection subsystems of @thm:coble-four-arithmetic-cusp-groups, giving the last column.
:::

::: {.remark #rmk:what-this-withdraws-and-why-the-earlier-census-differed title="Two distinct errors in the earlier single-class criterion"}
The coordinate classes $[H_0/2]$ and $[h/2]$ in $I_{1,8}(2)$ are different: the former has perpendicular lattice $\langle-2\rangle^8$, the latter $E_8(-2)$. Correcting that confusion establishes the full chamber at cusp $2$. It does not establish the same chamber at cusps $3,4,5$. Transport to another cusp must conjugate the whole subgroup $P$ and reduce its stabilizer of $[v/2]$, as in @lem:cusp-image-is-finite. Transporting only the characteristic class loses exactly the data distinguishing the other three rows.
:::

::: {.remark #rmk:the-lifting-theory-the-earlier-form-of-this-section-said-was-needed title="What the parabolic computation supplies to the geometric programme"}
The integral lift correction is supplied explicitly by the unipotents in @lem:cusp-image-is-finite; it is not an assertion that the integral parabolic kernel is finite. The four arithmetic reflection groups are supplied by @thm:coble-four-arithmetic-cusp-groups. Their actual recorded Sterk facets, including the integral membership of each projected reflection and the exact chamber comparison, are recorded with the corrected wall and vertex calculations in @thm:coble-pair-semifan and [research#781, comments 7151596522 and 7151621337](https://github.com/dzackgarza/research/issues/781#issuecomment-7151621337). The facet inclusion and equality of finite covolumes prove that these are chambers of the actual reflection subgroups, not merely isometric diagrams.

Neither that arithmetic theorem nor finite volume identifies a root with an effective component curve, chooses its relevance marking, constructs a Coble degeneration, or identifies its KSBA contraction. Those are the geometric comparisons in @warn:coble-marking, @prob:affine-realization, @prob:algebraic-extension and @prob:component-classification. The chamber theorem is their arithmetic input.

For root-orbit computations, first take connected components of the graph of odd finite Coxeter edges and then chamber-stabilizer orbits of those components. Individual wall orbits under $S_v^+$ alone are not root orbits: generators on an odd Coxeter edge are conjugate, while Coxeter abelianization distinguishes different odd-edge components. This describes roots whose reflections belong to $G_v$; roots whose reflections are excluded require their own $D_x$-orbit calculation.
:::

::: {.problem #prob:coxeter-completeness title="Required theorem (Coble Vinberg and root completeness)"}
For every polarized Coble $0$-cusp:

1. determine the arithmetic cusp lattice and the image of its stabilizer;

2. run Vinberg's algorithm or prove a two-sided root-link theorem;

3. prove that the resulting simple roots define a fundamental chamber;

4. compute the chamber automorphism group and reflection index; and

5. enumerate all maximal parabolic and elliptic subdiagrams modulo the full arithmetic group.
:::

The reflections of $T_\Co$ that lie in $\widetilde\Orth^+(T_\Co)$ are given by @prop:gamma-co-reflective-set, and the index in $\widetilde\Orth^+(T_\Co)$ of the group they generate is @qst:gamma-co-generators.

## Appendix: candidate wall-slice arrangements {#sec-appendix-wall-slices}

This appendix gives the finite arrangements obtained by slicing selected AEGS Enriques chambers by selected white-root hyperplanes, with the Gram entry of @sec-gram-correction.
Whether each is a complete Coxeter diagram is @prob:coxeter-completeness.

White vertices below have square $-2$ and black vertices have square $-4$.
A double arrow denotes the non-simply-laced Coxeter edge between roots of unequal length; $==$ denotes a thick edge; and $\cdots$ denotes a dotted edge.

### Slice over the triangular AEGS cusp {#sec-slice-2}

The arrangement $G_{\mathrm{slice}}^2$ has nine vertices.
The vertices $c_0,\ldots,c_7$ are black and $c_8$ is white.
Its edges are

\[
c_0-c_3,
\qquad
c_1-c_2-c_3-c_4-c_5-c_6-c_7\dto c_8.
\]

This arrangement agrees with the standard unpolarized chamber after a relabelling.

### First square-cusp slice {#sec-slice-3}

The white vertices are $c_0,c_7,c_8$ and the black vertices are $c_1,\ldots,c_6,c_9,c_{10}$.
The nonzero edges are

\[
c_0\dto c_1,
\qquad
c_0==c_8,
\]

\[
c_1-c_2-c_3-c_4-c_5-c_6\dto c_7,
\]

\[
c_3-c_9,
\qquad
c_7\dto c_{10},
\qquad
c_8\cdots c_{10}.
\]

### Second square-cusp slice {#sec-slice-4}

The white vertices are $c_5,c_7$ and all other displayed vertices are black.
The edges are

\[
c_0-c_1-c_2-c_3-c_4\dto c_5,
\]

\[
c_0-c_6\dto c_7,
\qquad
c_0-c_8,
\qquad
c_4-c_9.
\]

### Third square-cusp slice {#sec-slice-5}

The white vertices are $c_0,c_8,c_9,c_{10},c_{11}$ and the black vertices are $c_1,\ldots,c_7,c_{12}$.
The edges are

\[
c_0\dto c_1,
\qquad
c_0\dto c_7,
\qquad
c_0==c_{11},
\]

\[
c_1-c_2-c_3-c_4-c_5-c_6-c_7,
\]

\[
c_2\dto c_8,
\qquad
c_4\dto c_9,
\qquad
c_6\dto c_{10},
\]

\[
c_8\dto c_{12},
\qquad
c_{10}\dto c_{12},
\qquad
c_9==c_{11},
\qquad
c_{11}\cdots c_{12}.
\]
