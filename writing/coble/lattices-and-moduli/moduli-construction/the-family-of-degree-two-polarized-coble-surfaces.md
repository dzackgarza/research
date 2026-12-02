# D2b: the family of degree-$2$ polarized Coble surfaces {#sec-coble-family-d2b}

::: {.lemma #lem:d2-degree-two-polarization title="The degree-$2$ polarization of a Coble surface and the polarization vector of the Enriques quotient"}

Let $S=\Bl_{p_1,\dots,p_{10}}\PP^2$ be a classical Coble surface, $f\colon X\to S$ its K3 double cover, and $S_\Co\definedas f^*\Pic(S)\cong M$ and $K_S^{\perp}\cong E_{10}$ (@prop:canonical-perp-is-e10).

1. $f^*\colon\Pic(S)\to H^2(X)$ doubles the form, $f^*(x)\cdot f^*(y)=2\,x\cdot y$; its image is $S_\Co$; and $f^*(K_S^{\perp})$ is the orthogonal complement of $f^*K_S$ in $S_\Co$, of rank $10$, isometric to $U(2)\oplus E_8(2)$.
2. Let $h_\Co\in K_S^{\perp}$ be a degree-$2$ numerical polarization of @def:coble-polarization-classes(2), $h_\Co=F_1+F_2$ with $F_i^2=0$ and $F_1\cdot F_2=1$. Then $\tilde h\definedas f^*h_\Co$ has $\tilde h^2=4$, $\tilde h=f^*F_1+f^*F_2$ with $(f^*F_i)^2=0$ and $f^*F_1\cdot f^*F_2=2$, and $f^*$ identifies the sublattice $\generators{F_1,F_2}\cong U$ with $\generators{f^*F_1,f^*F_2}\cong U(2)$.
3. Consequently $\tilde h$ is the polarization vector (@def:polarization-vector) $h=e+f$ of [@AEGS25, Def. 2.5], $e,f$ the basis (@def:based-module) of $U(2)$ with $e^2=f^2=0$ and $e\cdot f=2$: the degree-$2$ numerical polarization $h_\Co$ of the Coble surface and the degree-$2$ polarization vector that [@AEGS25, Def. 2.5] fixes are the same vector of $S_\Co$, namely $f^*(h_\Co)$.
4. No automorphism $g$ of $X$ with $g\circ\iota'=\iota'\circ g$ has $H^2(X)^g=f^*(K_S^{\perp})$: the invariant lattice (@def:invariant_coinvariant_lattices) $S_\En$ is not the invariant lattice of an effective involution of $X$ commuting with $\iota'$, so the two degree-$2$ structures are compared through $f^*$ and not through a second involution of the same K3.
:::

::: {.proof}

(1) For a divisor class $x$ on $S$, $f^*(x)\cdot f^*(y)=2\,x\cdot y$ by the projection formula and $\deg f=2$. The image is $S_\Co\cong M$ by [@DK13, §3], where the classes $e_0,\dots,e_{10}$ of $f^*H,f^*E_1,\dots,f^*E_{10}$ generate it. By the projection formula and the integral identification $f^*\Pic(S)=S_\Co$, the image $f^*(K_S^{\perp})$ equals $(f^*K_S)^\perp\cap S_\Co$ integrally. The hyperplane class $H$ is not perpendicular to $K_S$ (their pairing is $-3$), so replacing $f^*K_S$ here by $e_0=f^*H$ would be incorrect. Its isometry class is that of $K_S^{\perp}(2)\cong E_{10}(2)=U(2)\oplus E_8(2)$ (@prop:canonical-perp-is-e10).
(2) is the computation of (1) applied to $F_1,F_2$: $F_i^2=0$ gives $(f^*F_i)^2=0$, and $F_1\cdot F_2=1$ gives $f^*F_1\cdot f^*F_2=2$; $h_\Co^2=(F_1+F_2)^2=2$ gives $\tilde h^2=4$.
(3) In $U(2)$ with basis $e,f$ one has $e^2=f^2=0$, $e\cdot f=2$ and $(e+f)^2=4$, which is (2) under the isometry $\generators{f^*F_1,f^*F_2}\cong U(2)$; the vector $h=e+f\in U(2)=S_{\dP}\subset S_\En$ is the one [@AEGS25, Def. 2.5] fixes as the polarization in both of its period problems, and $S_\En=U(2)\oplus E_8(2)$ is the lattice of (1).
(4) Put $M\definedas H^2(X)^{\iota'}=f^*H^2(S)$, of rank $11$. The class $[R]$ of the ramification curve $R\subset X$ of $f$ is $f^*(-K_S)$: indeed $f^*C_b=2R$ with $C_b=-2K_{S_b}$ (@lem:d2-unpolarised-family(1)), so $R=f^*(-K_S)$, $R^2=2(-K_S)^2=-2$, and $R\cdot f^*(K_S^{\perp})=2(-K_S)\cdot K_S^{\perp}=0$. Hence $f^*(K_S^{\perp})$ and $[R]$ are orthogonal sublattices of $M$ of ranks $10$ and $1$, and their ranks sum to $\mathrm{rk}M$, so they span $M$. An automorphism $g$ with $g\circ\iota'=\iota'\circ g$ preserves $M=H^2(X)^{\iota'}$, and $H^2(X)^g=f^*(K_S^{\perp})$ forces $g^*=-1$ on the orthogonal complement of $f^*(K_S^{\perp})$ in $M$, that is $g^*[R]=-[R]$. Since $H^2(X)$ is unimodular and $g$ is an involution, $g_*=(g^*)^{-1}=g^*$, so for the nef and big class $e_0=f^*H$ one has $(g^*e_0)\cdot R=e_0\cdot(g_*R)=e_0\cdot(-R)=-2\,H\cdot(-K_S)=-6<0$, while $R$ is an effective curve; so $g^*e_0$ is not nef, and $g^*$ cannot be induced by an automorphism, which carries the nef cone (@def:nef-cone) to itself.
:::

::: {.lemma #lem:d2b-polarization-is-a-class title="The degree-$2$ datum is a class: the decomposition is a case, not a definition"}

1. Let $X$ be an Enriques surface and $h\in E\definedas K_X^{\perp}\isoto U\oplus E_8$ a nef class (@def:nef-cone) with $h^2=2$. Then $h=F_1+F_2$ with $F_1,F_2$ nef, $F_i^2=0$, $F_1\cdot F_2=1$, or $h=2F_1+R$ with $F_1^2=0$ and $R$ a $(-2)$-curve [@CD89, Cor. 4.5.1], quoted in [@DK13, §7], where $h$ is called *non-degenerate* in the first case and *degenerate* otherwise.
2. In the degenerate case $F_1\cdot R=1$ and $h\cdot R=0$. In particular $h$ is not ample, and $X$ carries a $(-2)$-curve.
3. The dichotomy is stated for Enriques surfaces, and for Coble surfaces the source treats only the unnodal case, where by (2) the degenerate alternative cannot occur [@DK13, §8]. A moduli problem of degree-$2$ polarized Coble surfaces therefore does not have the nondegenerate decomposition available as a definition, and the datum is the class: a nef $h_\Co\in K_S^{\perp}$ with $h_\Co^2=2$ (@def:coble-polarization-classes(2), and item 2 of @def:coble-family-degree-two).
4. The degenerate locus of the base of @def:coble-family-unpolarized is not empty: at a point whose sextic has three collinear nodes, the proper transform (@def:strict-transform) of the line through them is a $(-2)$-curve with class $R=H-E_1-E_2-E_3\in K_S^{\perp}$ (@lem:d2-s10-not-free).
:::

::: {.proof}

(1) is the cited dichotomy, in the form in which [@DK13, §7] states it.

(2) By (1) $h=2F_1+R$ with $F_1^2=0$ and $R^2=-2$, so
$$h^2=4F_1\cdot R+R^2=4F_1\cdot R-2=2,\qquad h\cdot R=2F_1\cdot R+R^2=2F_1\cdot R-2,$$
hence $F_1\cdot R=1$ and $h\cdot R=0$. Since $R$ is an effective curve meeting $h$ in $0$, $h$ is not ample. The deposited extraction of [@DK13, §7] prints $F_1\cdot R=0$ at this point, which with $R^2=-2$ gives $h^2=-2$; the two displayed equations are what the stated hypotheses $h^2=2$ and $R^2=-2$ force, and they are what is used below. The arithmetic is verified on the lattice $E$ by `computations/reports/coble_787-degenerate-polarization.py`, recorded in `computations/reports/coble_787-degenerate-polarization-run.txt`.

(3) is a statement about the two cited sources: the dichotomy of (1) is [@CD89, Cor. 4.5.1] for Enriques surfaces, and the Coble case is treated in [@DK13, §8] under the hypothesis that $S$ has no $(-2)$-curve, which by (2) excludes the degenerate alternative. Nothing read supplies the dichotomy for a nodal Coble surface, so a definition that required the nondegenerate decomposition would exclude a case that no theorem excludes.

(4) Let $p_1,p_2,p_3$ be collinear nodes and $L$ the line they span. Since $L$ is a line and $\deg Z=6$, $L$ is not a component of $Z$, so its proper transform is a curve $R\subset S$ with class $H-E_1-E_2-E_3$; then $R^2=1-3=-2$ and $R\cdot K_S=-3+3=0$, so $R$ is a $(-2)$-curve with class in $K_S^{\perp}$. The sextic of @lem:d2-s10-not-free has exactly three nodes on the line $z=0$; the computation cited in (2) verifies that the three are collinear and that $R^2=-2$ and $R\cdot K_S=0$.
:::

::: {.remark #rmk:d2b-decomposition-locus title="Where the degree-$2$ class decomposes"}

For the family of @def:coble-family-degree-two the polarization is a class and not a decomposition (@lem:d2-degree-two-polarization(2), @lem:d2b-polarization-is-a-class). On the locus where $h_{\Co,y}$ is nondegenerate it splits as $F_1+F_2$ with $F_i$ nef and $F_i^2=0$, and then $\tilde h_y=f^*F_1+f^*F_2$ is the vector $h=e+f$ of [@AEGS25, Def. 2.5] (@lem:d2-degree-two-polarization(3), @lem:d2b-polarization-is-a-class(2)); on the degenerate locus it does not (@lem:d2b-polarization-is-a-class(3)), and that case is part of that moduli problem.
:::

::: {.definition #def:coble-family-degree-two title="D2b: the family of degree-$2$ polarized Coble surfaces" defines="degree-$2$ polarized Coble surface; $\Delta_2$"}

**The objects.** Over a complex space $Y$, an object is a tuple $\qty{\mcs\to Y,\ \mcx\to\mcs,\ \tilde h}$ in which

1. $\mcs\to Y$ is an object of @def:coble-family-unpolarized, with its K3 double cover $\mcx\to\mcs$ and involution $\iota$;
2. $\tilde h$ is a global section of the local system of lattices $f^*(K^\perp)$ of @lem:d2-degree-two-polarization(1) whose value at every $y\in Y$ is the pullback $\tilde h_y=f^*h_{\Co,y}$ of a nef class (@def:nef-cone) $h_{\Co,y}\in K_{S_y}^{\perp}$ with $h_{\Co,y}^2=2$: a degree-$2$ numerical polarization in the sense of @def:coble-polarization-classes(2).

The section is part of the objects and is not a marking: it is the polarization.

**The fibres** are the Coble surfaces $S_y$ of @def:coble-family-unpolarized with their degree-$2$ numerical polarization $h_{\Co,y}$; the K3 cover $X_y$ is a K3 surface with a marked class $\tilde h_y$ of square $4$.

**The local system of lattices** is $\bT$ of @lem:d2-local-system, the orthogonal complement of $\bM$ in $R^2f_*\underline\ZZ_\mcx$ modulo torsion; the polarization is a section of $\bM$, so $\bT$ is the same system for the polarized and the unpolarized family, and its fibre is $T_\Co$.

:::

::: {.lemma #lem:d2-degree-two-base title="The precise polarized period image and the arithmetic normalization of the Heegner divisor"}

Let $D^+$ be a period component of $T=T_\Co$, $Z_T$ its arrangement of mirrors of roots of square $-2$, $G=\Orth^+(T)$, and $H=R_{\gent}\cap G$. Use the compatible markings of @thm:gamma-co-is-the-stack-monodromy, with ramification label $\alpha\in M=S_\Co$ and numerical polarization pullback $h_M\in\alpha^\perp\cap M$, of squares $-2$ and $4$ respectively. Let $A=D^+\setminus\mathcal H_{10A_1}$ be the nodal-sextic period locus of @thm:gamma-co-is-stable, in a plane frame compatible with this marking, and put
$$
D_{\mathrm{cl}}=\bigcup_{g\in G}gA .
$$
Then:

1. The arithmetic period quotient $D^+/H$ is the normalization of the full Heegner divisor $\Delta_2$ in $F_{\En,2}$.
2. For the wider smooth Coble cover stack of @def:coble-moduli-functor, adding the same nef numerical class as in D2b, the period image in $D^+/H$ is exactly $(D^+\setminus Z_T)/H$. For the **classical** D2b of @def:coble-family-degree-two, the exact image is $D_{\mathrm{cl}}/H$. In particular $D_{\mathrm{cl}}\subset D^+\setminus Z_T$, and the union defining it is a finite union of translates of the open sextic locus. In both assertions every point of the stated locus is realized by an actual polarized cover with these two integral labels.
3. The monodromy of actual D2b is $H$ by @thm:gamma-co-is-the-stack-monodromy.
4. $\Delta_2$ is irreducible. Its assertion as the image of the smooth D2b moduli problem is **false**. There is a point of $\Delta_2$ with no lift from even the wider smooth polarized Coble stack.

:::

::: {.proof}

The finite arithmetic normalization is @thm:normalization, applied to the primitive embedding $T=\delta^{\perp T_{\En}}$, using the actual restricted stabilizer of @prop:gamma-co-images(3). A component-reversing isometry in the discriminant kernel identifies the two-component quotient with $D^+/H$ by @thm:coble-monodromy-versus-enriques(2). The domain is irreducible, so its quotient and finite image are irreducible. The group assertion is @thm:gamma-co-is-the-stack-monodromy.

**Realizing the two labels at an arbitrary smooth period.** Fix one Picard-general polarized classical object with the normalized labels $\alpha,h_M$, and write $C_0$ for its ample chamber in $M_\RR$. As proved in @thm:gamma-co-is-the-stack-monodromy, $h_M$ is in the closure of $C_0$, and the marked objects over the Picard-general period locus with invariant chamber $C_0$ have ramification class $\alpha$. Here the latter assertion uses actual marked families: the fixed curve class is locally constant, and the fixed-chamber section over the path-connected Picard-general locus is continuous. The chosen base object fixes that class.

Take any $x\in D^+\setminus Z_T$ (not necessarily Picard-general), and let $N_x=\Lambda\cap x^\perp$ be its integral algebraic lattice. The real $(1,1)$ space has signature $(1,19)$ and contains $M_\RR$. There is no square-minus-two vector of $N_x$ orthogonal to all of $M$: such a vector would be in the excluded arrangement of $T$. The root mirrors of $N_x$ are locally finite in the positive cone of the real $(1,1)$ space. Indeed, on a compact neighborhood of a positive vector, the orthogonal complements of the positive directions are negative definite with a uniform bound on the Euclidean norm of vectors of square $-2$. Only finitely many integral vectors can satisfy that bound. Choose a small ball about the positive vector $h_M$ so that the only root mirrors meeting the ball are those containing $h_M$. Since $h_M\in\overline{C_0}$, the ball meets the open cone $C_0$ in $M_\RR$. Every one of the finitely many remaining mirrors cuts a proper subspace of $M_\RR$. Choose a rational point $a$ in this intersection outside those subspaces. Then $a$ lies in a chamber $C_x$ of the full $(1,1)$ positive cone and the segment from $a$ towards $h_M$ avoids all mirrors except possibly at its endpoint: the mirrors in the ball contain $h_M$, and none contains $a$. Thus $h_M\in\overline{C_x}$. Scaling $a$ by a positive integer gives an invariant integral class in that same chamber.

The marked period and this chamber give an actual K3 with the involution, by [Alexeev--Engel--Han, *Compact moduli of K3 surfaces with a nonsymplectic automorphism*, Lemmas 2.7--2.8, manuscript pp. 5--6](https://hanchangho.github.io/Papers/nonsympK3.pdf) ([@AEH24]), whose hypotheses are exactly the excluded anti-invariant roots and the existence of this invariant ample class. The quotient is a smooth Coble surface by @thm:coble-period-surjectivity, and $h_M$ is nef. The marked local family around this point, shrinking about the chosen ample class, contains Picard-general periods with the same invariant chamber $C_0$ (the class $a$ stays ample). The ramification class is locally constant on this family and equals $\alpha$ on its Picard-general members, hence equals $\alpha$ at $x$. The integral equality $\Pic(S)(2)=M$ through pullback follows from the rank and determinant argument of @thm:gamma-co-is-the-stack-monodromy. Therefore $h_M$ descends integrally to a nef class on the quotient (by the projection formula against curves), has square two there, and is perpendicular to its canonical class. This gives the required actual object, not only a pair of abstract lattice labels. Necessity of avoiding $Z_T$ follows from @thm:coble-period-surjectivity(5), or directly from the effective-root argument of AEH Lemma 2.7(1): the covering involution would send an effective algebraic root to its negative.

**Keeping the original classical hypothesis.** In the compatible plane frame the effective sextic period theorem in [Yu--Zheng--Zhong, *Moduli spaces of sextic curves with simple singularities and their compactifications*, arXiv:2505.16727, Theorem 3.4, Proposition 6.5 and Proposition 6.6](https://arxiv.org/abs/2505.16727), used with the actual family in @thm:gamma-co-is-stable, gives precisely the marked period locus $A$ for the nodal type $10A_1$. The union of its $G$-translates is the period locus of classical unmarked Coble covers. In fact any classical cover admits the nodal plane presentation, and any two markings of its invariant and anti-invariant lattices differ by an ambient centralizer isometry, with restriction to $T$ in $G$ after choosing the period component. Conversely each $g\in G$ extends to an ambient centralizer isometry by discriminant gluing and Nikulin surjectivity, as in @thm:gamma-co-is-the-stack-monodromy, so $gx$ for $x\in A$ is realized by re-marking an actual classical cover. The plane frame is a marking of the same primitive invariant lattice, not an extra label of the D2b object. The locus $A$ is invariant under $\Gamma_{10A_1}$, which has finite index in $G$ by @thm:gamma-co-sextic-group(3), so only finitely many translates are required. Now for $x\in D_{\mathrm{cl}}$, the cover constructed with $h_M$ in its nef cone is isomorphic as an unpolarized pair to the classical cover having that period, by @thm:coble-torelli-for-pairs (the chamber comparison commutes with the involutions). Hence its quotient is classical, and it is an object of the original D2b. This proves the exact classical image without declaring every smooth Coble surface classical. Every such polarized point has genuine local polarized families: the ample class and compact-segment root bound in @thm:gamma-co-is-the-stack-monodromy preserve nefness of $h_M$ in sufficiently small marked charts, and the classical condition is open.

**A point of the full Heegner divisor with no smooth lift.** The original all-points assertion of research#787 concerns the divisor in the *full* arithmetic quotient, as in [Alexeev--Engel--Garza--Schaffler, *Compact moduli of Enriques surfaces of degree 2*, Nagoya Math. J. 259 (2025), Definition 2.7, printed p. 587](https://doi.org/10.1017/nmj.2025.10) ([@AEGS25]), not its open part obtained by removing additional root hyperplanes. In $T_{\En}=U\perp U(2)\perp E_8(2)$ write $e,f$ for the basis of $U$ and $e',f'$ for that of $U(2)$, and use the marking $\delta=e-f$ of @def:gamma-co-groups. Set
$$
r=e+f+e'-f'.
$$
Then $\delta^2=r^2=-2$ and $(\delta,r)=0$, since $(e+f)^2=2$ and $(e'-f')^2=-4$. Their span $A_0=\ZZ\delta\oplus\ZZ r$ is primitive: the matrix of its two columns on the $e,e'$ coordinates has determinant $1$, giving an integral projection which is an isomorphism on this span. It is negative definite of type $A_1^2$, and $A_0^\perp\otimes\RR$ has signature $(2,8)$.

Choose a period $x$ in this perpendicular with $T_{\En}\cap x^\perp=A_0$. Such a period exists: for every integral vector not in the rational span of $A_0$ its perpendicular in the type IV domain of $A_0^\perp$ is a proper analytic subset (the domain spans the complexified nondegenerate perpendicular); a countable union of these cannot cover the domain, by the Baire theorem. Primitivity gives the asserted integral equality. The only square-minus-two vectors of $A_0$ are $\pm\delta,\pm r$, by the Gram matrix $-2I_2$. The point $y=[x]$ in the full Enriques arithmetic quotient is in $\Delta_2$, since $x\perp\delta$.

Suppose a smooth polarized Coble cover had period mapping to $y$. In its normalized $T=\delta^\perp$ marking, its period $z$ would equal $gx$ for some $g\in\gent$ (taking both components if necessary). Hence $g^{-1}\delta$ is one of the four roots of $A_0$. There is another square-minus-two vector $v\in A_0$ perpendicular to it: take $r$ for $g^{-1}\delta=\pm\delta$ and $\delta$ for $g^{-1}\delta=\pm r$. Then $gv\in T$ has square $-2$ and is perpendicular to $z$. By necessity of avoiding $Z_T$ no smooth Coble cover with this period exists. This excludes *every* preimage branch over $y$, not just the one with the initially chosen $\delta$. Therefore $y$ is the required counterexample to surjectivity onto the full $\Delta_2$. The arithmetic normalization in (1) remains valid; the failure is the proposed moduli interpretation of all its points, not a failure of that finite arithmetic map.
:::

::: {.theorem #qst:coble-degree-two-torelli title="Torelli for actual nef degree-two Coble pairs on their exact period locus"}

With the marking and the actual groups of @lem:d2-degree-two-base, the period map gives a bijection on isomorphism classes of complex objects of the classical D2b problem with $D_{\mathrm{cl}}/H$, and of the wider smooth polarized problem with $(D^+\setminus Z_T)/H$. Neither statement identifies the actual cover-retaining stack with the quotient stack of its period domain, or asserts that the base of a particular chosen family is this quotient. The map to $\Delta_2$ is the composite of this period map with the arithmetic normalization map, and the full-divisor surjectivity assertion is refuted by @lem:d2-degree-two-base(4).

:::

::: {.proof}
The precise surjectivity assertions onto the two stated loci are @lem:d2-degree-two-base(2). Normalize both marked pairs using the ramification and numerical polarization labels $\alpha,h_M$, as in @thm:gamma-co-is-the-stack-monodromy. This normalization is integral by the orthogonal splitting by the canonical class, the norm-two orbit theorem in $E_{10}$, and unimodular gluing. If their periods coincide modulo $H$, an isometry in $H$ lifts to an ambient isometry preserving $M,\alpha,h_M$ by the two-label computation of that theorem. Thus there is a Hodge isometry $\varphi:H^2(X,\ZZ)\to H^2(X',\ZZ)$ intertwining the covering involutions and carrying the first pulled-back nef class to the second, denoted $h'$. The two relevant Kähler chambers lie in the same positive component because the positive-square vector $h'$ belongs to the closure of both (of the transported first chamber and the second chamber).

There is a unique Weyl element $w$ in the group generated by the algebraic square-minus-two reflections of $X'$ carrying the transported chamber to the Kähler chamber of $X'$; see the chamber theorem and source locators in @thm:coble-torelli-for-pairs. Both chambers are invariant under the second involution, so conjugation by that involution fixes $w$ by uniqueness. The closures of the chambers are fundamental domains for the Weyl action on the positive cone, hence two vectors of the closed Kähler chamber in the same Weyl orbit are equal. Both $h'$ and $w h'$ are in this closed chamber, the latter because $h'$ is also in the transported first chamber's closure. Thus $wh'=h'$. Strong Torelli applied to $w\varphi$ gives an actual isomorphism of the K3 surfaces, respecting the involutions and the numerical polarization (faithfulness of cohomology for the involutions), hence an isomorphism of their quotient Coble pairs respecting their nef classes. Conversely an isomorphism of polarized covers preserves the two labels and the oriented periods, so the two marked periods differ by an element of $H$ by the same integral stabilizer calculation. This proves injectivity on all actual objects, including special Picard lattices, not just a Picard-general open. No identification of arbitrary family bases or the inertia of the period map is needed.
:::

::: {.lemma #lem:d2b-forgets-to-d2a title="Forgetting the numerical polarization preserves the actual local system"}
For a connected base $Y$ and a D2b object of @def:coble-family-degree-two:

1. Forgetting $\tilde h$ gives a D2a object over $Y$, with the identical local system $\bT$. The monodromy representation on $Y$ is unchanged.
2. The resulting family classifies to the classical cover-retaining stack, not in general to the stack $\bar B$ of plane presentations. Its monodromy preserves the period component.
3. The universal degree-two monodromy is $H=R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. The arithmetic period quotient has the same monodromy image, but equality of images does not identify local systems on different bases or their inertia.
4. The forgetful morphism of actual stacks and their period maps are compatible with the quotient maps. No identification of an arbitrary family base with an arithmetic quotient is implied.

:::

::: {.proof}
The cover and involution have not changed in (1), and their anti-invariant local system is constructed functorially from relative cohomology. The definition of a stack classifying these families gives the actual forgetful map, proving (2); the oriented Hodge two-plane proves the component assertion. The comparison with $\bar B$ formerly used here is invalid by @prop:coble-plane-model-comparison, since a presentation carries additional data. The two equalities and the construction by actual stack paths are @thm:gamma-co-is-the-stack-monodromy. Equivariance of the period maps gives (4).
:::

::: {.remark #rmk:d2b-base-and-group title="The base and the group of D2b"}
The actual polarized stack forgets to the cover-retaining classical stack. In compatible markings its monodromy is $R_{\gent}\cap\Orth^+(T_\Co)$, by @thm:gamma-co-is-the-stack-monodromy, not the image of a purported classifying map to the plane-model stack. The period quotient is the arithmetic normalization of $\Delta_2$; identifying it with a particular base or with a stack is a separate assertion.
:::

::: {.lemma #lem:d2b-family-over-the-labelled-base title="A family of degree-$2$ polarized Coble surfaces over the base $B=V/\PGL_3$"}

Let $b=(Z;p_1,\dots,p_{10})\in V$ and, for each label $i$, let $C_i\subset\PP^2$ be the cubic through the nine nodes other than $p_i$, with class $F_i=3\varepsilon_0-\sum_{k\neq i}\varepsilon_k$ in the local system $\bM$ of @lem:d2-local-system(2).

1. $F_i^2=0$ and $F_i\cdot K_S=0$; $F_i$ is nef.
2. For $i\neq j$ the class $h_{ij}\definedas F_i+F_j$ is primitive, nef, of square $2$, and lies in $K_S^{\perp}$; hence $(S_b,h_{ij})$ is a degree-$2$ polarized Coble surface in the sense of @def:coble-polarization-classes(2) and @lem:d2b-polarization-is-a-class.
3. The classes $F_i$ are values of global sections of $\bM$, so the $\tilde h_{ij}\definedas f^*h_{ij}$ are flat sections of the local system $f^*(K^{\perp})$ and $(\mcs_V\to V,\ \mcx_V\to\mcs_V,\ \iota_V,\ \tilde h_{ij})$ is an object of @def:coble-family-degree-two over $V$, descending to the base $B=V/\PGL_3$.
4. Its monodromy group is $\Gamma_\Co(B)$ and is contained in $\widetilde\Orth^+(T_\Co)\subseteq\Gamma_{\Co,2}$. It is the image of a particular family, not the universal group.
5. The period map of this family lands in $\bD(T_\Co)/\Gamma_{\Co,2}$ (@eq-period-map-equivariance, @def:gamma-co-groups(5)) and its composite with the quotient to $\bD(T_\Co)/R_{\gent}$ has open image, since the period map of the underlying family is an isomorphism onto an open subset (@lem:d2a-period-map(3)). That the descended map is itself an isomorphism of the base onto an open subset of $\bD(T_\Co)/\Gamma_{\Co,2}$ is @qst:coble-degree-two-torelli; what is proved is the composite, which lands in the interior of the normalization of $\Delta_2$ (@lem:d2-degree-two-base(1)).
:::

::: {.proof}

(1) The class of the proper transform of $C_i$ is $3\varepsilon_0-\sum_{k\neq i}\varepsilon_k$; its square is $9-9=0$ and its intersection with $K_S=-3H+\sum_kE_k$ is $-9+9=0$. The class is nef, and no irreducibility of $C_i$ is needed. An irreducible curve of $S_b$ is one of the exceptional curves $\varepsilon_k$, or the proper transform of a plane curve. For the first, $F_i\cdot\varepsilon_k=1$ for $k\neq i$ and $0$ for $k=i$; for a proper transform $D$ that is not a component of $C_i$, the intersection number $D\cdot C_i$ is the sum of the local intersection multiplicities of the two plane curves over their common points outside the ten nodes, hence nonnegative. A curve meeting $F_i$ negatively is therefore a component of the member $C_i$. Its multiplicities at the nine nodes are $1$, since the coefficient of $\varepsilon_k$ in $F_i$ is $-1$; so a reducible member is a union of three lines carrying three nodes each and meeting pairwise away from the nodes, or a line carrying three nodes and a conic carrying six, a line carrying at most three because it meets $Z$ in $6$ points counted with multiplicity two at nodes and a conic at most six because it meets $Z$ in $12$. In the first case $F_i\cdot\ell_a=\ell_a^2+\ell_a\cdot\ell_b+\ell_a\cdot\ell_c=(1-3)+1+1=0$ for each line, and in the second $F_i\cdot\ell=(1-3)+2=0$ and $F_i\cdot q=(4-6)+2=0$. Hence $F_i$ meets every irreducible curve nonnegatively.

(2) $F_i\cdot F_j=9-8=1$ for $i\neq j$, so $h_{ij}^2=0+2\cdot1+0=2$, and $h_{ij}\cdot K_S=0+0=0$. The coefficient vector has a coordinate $1$ at $E_i$ and at $E_j$, so it is primitive. Nef is the sum of two nef classes. The identification of $(S_b,h_{ij})$ with a degree-$2$ polarized Coble surface is @def:coble-polarization-classes(2) together with the class reading of @lem:d2b-polarization-is-a-class(3).

(3) The eleven classes $\varepsilon_0,\dots,\varepsilon_{10}$ are values of global sections of $\bV$ (@lem:d2-local-system(2)), so $F_i$ is a global section of $\bM$ and $\tilde h_{ij}$ one of $f^*(K^{\perp})$; the family is @lem:d2-unpolarised-family(2) with the section added, and it descends to $B$ by @lem:d2-unpolarised-family(3).

(4) The numerical polarization does not change the anti-invariant local system. The family defines a morphism to the actual polarized stack, so the image inclusion also follows by pullback of that local system. The stable containment is @thm:gamma-co-is-stable(1), and the second containment is @thm:gamma-co-is-the-stack-monodromy.

(5) The period map of a degree-$2$ family is the map of its underlying unpolarized family, which is an isomorphism onto an open subset of $\bD(T_\Co)/\Orth(T_\Co)$ (@lem:d2a-period-map(3)); it is equivariant for $\Gamma_{\Co,2}$ and so descends to a map to $\bD(T_\Co)/\Gamma_{\Co,2}$ (@eq-period-map-equivariance), and the composite with the quotient by $R_{\gent}\supseteq\Gamma_{\Co,2}$ has image open in $\bD(T_\Co)/R_{\gent}$, whose quotient by $R_{\gent}$ is the normalization of $\Delta_2$ (@lem:d2-degree-two-base(1)). That the descended map is an isomorphism onto an open subset of $\bD(T_\Co)/\Gamma_{\Co,2}$ is @qst:coble-degree-two-torelli and is not used here. The computation `computations/reports/coble_787-explicit-d2b-family.py`, recorded in `computations/reports/coble_787-explicit-d2b-family-run.txt`, verifies items (1)--(3) for all $90$ ordered pairs of labels.
:::

::: {.lemma #lem:d2b-degree-two-family-carries-the-sign title="A genuine equation-marked degree-two family realizes the sign"}

Let $\widehat V$ consist of a labelled ten-nodal sextic with a nonzero defining polynomial, not merely its projective class. On it take the double cover with the multiplication section given by that polynomial and the numerical polarization $\tilde h_{ij}$ of @lem:d2b-family-over-the-labelled-base(3). Then the monodromy of its $T_\Co$ local system is the full stable positive group and in particular contains $-\id$. This is not a statement that an arbitrary cover lift of the family on $B$ has the same integral image.
:::

::: {.proof}
The scalar-coordinate loop of @prop:sign-is-a-loop-of-the-labelled-base acts as the deck sign. Forgetting the numerical polarization leaves the local system unchanged by @lem:d2b-forgets-to-d2a(1). The full image on $\widehat V$ is proved in that proposition. The actual D2b stack contains this family and retains its covering involution; its sign is also proved independently in @lem:d2b-sign-is-in-gamma-co-2.
:::
::: {.lemma #lem:d2b-sign-is-in-gamma-co-2 title="$-\id_{T_\Co}$ lies in $\Gamma_{\Co,2}$"}

Let $\Gamma_{\Co,2}$ be the monodromy group of @def:gamma-co-groups(5), read as @def:gamma-co-groups(1) reads $\Gamma_\Co$ --- on the fundamental groupoid of the moduli stack of @def:coble-family-degree-two (@def:coble-moduli-functor; the functor is a stack in groupoids by the argument of @lem:coble-moduli-functor-stack, the additional datum $\tilde h$ being a section of a local system and a local system a sheaf), not on a chosen base. Then
$$
-\id_{T_\Co}\in\Gamma_{\Co,2}.
$$
:::

::: {.proof}

*The covering involution is an automorphism of every object.* By @def:coble-moduli-functor the objects over $Y$ are the triples $\qty{\mcs\xrightarrow{f}Y,\ \mcx\xrightarrow{\pi}\mcs,\ \iota}$ with $\iota$ the covering involution of $\pi$, and the morphisms over $Y$ are the Cartesian squares over $Y$ commuting with $\pi$ and $\iota$; @def:coble-family-unpolarized and @def:coble-family-degree-two keep $\mcx$ and $\iota$ among the objects and require the same of their morphisms. The pair $(\id_\mcs,\iota)$ is a Cartesian square over $\id_Y$, because $\pi\circ\iota=\pi$, and it commutes with $\iota$ trivially; it is therefore an automorphism of the object. It is not the identity, because $\iota\neq\id_\mcx$: the fixed locus of $\iota$ is the branch curve $\mcC$ of @def:coble-moduli-functor(1), which is nonempty. It preserves the polarization, because $\tilde h=f^*h$ for a section $h$ of $f^*(K^\perp)$ and $f\circ\iota=f$. The pair is an automorphism of the object in the sense of @rmk:d2-involution-moduli-of-ae22, where $(\id_{S_b},\iota_b)$ is an automorphism of every object and the stabiliser of a geometric point is an extension of $\Aut(S_b)$ by $\theset{\id,\iota_b}$. This is the isotropy that @rmk:coble-labelled-versus-unlabelled(1) records for the labelled objects, where $\iota$ is a nontrivial automorphism of every object acting as $-\id$ on $T_\Co$; the degree-$2$ object retains the same two data and adds $\tilde h$, which $\iota$ preserves. The reading is forced by the morphisms of @def:coble-moduli-functor, which commute with $\iota$; the presentation $[V/\SL_3]$ of @lem:d2a-moduli-stack is that of the underlying surfaces, and the stabiliser that the cover adds is the one recorded at @rmk:d2-marked-moduli-and-the-sign.

*Its action on $T_\Co$ is $-\id$.* By @lem:d2-local-system(2)--(3) the local system $\bM$ has fibre $M=f^*H^2(S)$, spanned by the classes of $f^*H,f^*E_1,\dots,f^*E_{10}$ and primitive in $H^2(X,\ZZ)$, and $\bT=\bM^{\perp\bV}$ has fibre $T_\Co=M^{\perp}$. By @prop:coble-cover-marking, restated as @def:marked-coble-cover(2), the invariant lattice $H^2(X,\ZZ)^\iota$ is $M$ and $\iota$ acts on $T_\Co$ by $-\id$; explicitly, for $x\in T_\Co$ and $y\in M$ one has $\iota x\cdot y=x\cdot\iota y=0$, so $\iota x\in T_\Co$, and then $x+\iota x\in H^2(X,\ZZ)^\iota\cap T_\Co=M\cap M^\perp=0$.

*The automorphism is a loop, and the loop acts as $-\id$.* An automorphism of an object of a stack is an element of the inertia group at that point, and the inertia group of a topological stack maps to its fundamental group: over the constant path at the point, with the automorphism as the endpoint identification, it gives the loop $\omega_x(\gamma)$ of [@Noo05, Definition 17.2], whose action on a covering of stacks is computed in [@Noo05, §18.2, the paragraph before Lemma 18.14] as composition with $\gamma$; the monodromy representation of a local system on a topological stack is $\rho\colon\pi_1(X,x)\to\Aut(T)$ of @thm:monodromy-exact-sequence. A local system on a stack is a functor on its fundamental groupoid, so its monodromy representation assigns to this loop the action of $\gamma$ on the fibre (@def:geometric-monodromy, where the orbifold monodromy group is defined on the fundamental groupoid; the same principle is used in the proof of @thm:sign-is-isotropy, and @rmk:d2-marked-moduli-and-the-sign records the resulting gerbe structure for the marked Coble covers). The same contribution is recorded for the local system of invariant lattices at @lem:coble-invariant-lattice-in-families(4), where an automorphism of an object acts on the fibre and the monodromy group of the system on the stack contains its image. With $\gamma=\iota$ that action is $-\id$ on $T_\Co$, so the image of this loop in $\Gamma_{\Co,2}$ is $-\id$.
:::

::: {.remark #rmk:d2b-sign-is-a-loop-of-a-family title="The loop is realised by a family over $\CC^*$"}

The inertia loop of @lem:d2b-sign-is-in-gamma-co-2 is also the monodromy of a loop of the base of an object of @def:coble-family-degree-two. Let $S$ be a Coble surface of @def:coble-moduli-functor, $\mcC\in\abs{-2K_S}$ its branch curve, $s$ a section of $\OO(-2K_S)$ with $\mcC=\theset{s=0}$, and $h$ a degree-$2$ numerical polarization of $S$ (@def:coble-polarization-classes(2)), which exists for the classical members (@lem:d2b-family-over-the-labelled-base(2)). The double cover of $S$ branched along $\mcC$ is $\Spec_{\OO_S}\qty(\OO_S\oplus\OO_S(K_S))$ with the square of the second summand given by $s$ (@def:coble-moduli-functor(2), [@EV92, §3, Chapter I]). On $S\times\CC^*$ let $\mcx$ be the relative spectrum of the $\OO_{S\times\CC^*}$-algebra $\OO\oplus\OO(K_S)$ whose multiplication on the second summand is $t\,s$; then $\mcx\to S\times\CC^*$ is a flat projective family of $\mathrm{K3}$ covers branched along $\mcC\times\CC^*$, with covering involution $\iota$, and with the constant section $\tilde h$ it is an object of @def:coble-family-degree-two over $\CC^*$. Over $t=u^2$ the fibre is identified with the fibre at $t=1$ by scaling the second summand by $u$, so the family is isotrivial, and a generator of $\pi_1(\CC^*)$ replaces $u$ by $-u$: its monodromy is the deck involution $\iota$ of the fibre, that is $-\id$ on $T_\Co$ (@prop:coble-cover-marking). The local system of lattices of this family is the pullback of $\bT$ along the classifying map of the family to the moduli stack, so this loop also has image $-\id$ in $\Gamma_{\Co,2}$.
:::

::: {.proposition #prop:d2b-base-covers-delta title="The arithmetic degree-two period quotient is the normalization of the Heegner divisor"}
Put $H=R_{\gent}\cap\Orth^+(T_\Co)$. For the actual D2b stack of @def:coble-family-degree-two:

1. $\Gamma_{\Co,2}=H$. The arithmetic map $D^+/\Gamma_{\Co,2}\to D^+/H$ is an isomorphism (also of the corresponding arithmetic quotient stacks). Its index and generic degree are one.
2. There are no two distinct $\Gamma_{\Co,2}$-orbits in a single $H$-orbit. The strictness and lower bound of $96$ (or $192$) previously asserted here are false for the actual stack.
3. $D^+/H$ is the arithmetic normalization of $\Delta_2$, by @thm:normalization and @prop:gamma-co-images(3). The exact actual classical period image in the arithmetic normalization is $D_{\mathrm{cl}}/H$ by @lem:d2-degree-two-base(2), with the wider smooth image $(D^+\setminus Z_T)/H$. The point of $\Delta_2$ in @lem:d2-degree-two-base(4) has no smooth preimage on any branch. Neither image identifies an arbitrary family base with the normalization.
:::

::: {.proof}
The group equality is @thm:gamma-co-is-the-stack-monodromy, and the exact image and the counterexample are @lem:d2-degree-two-base(2), (4). A positive-square reflection in the discriminant kernel exchanges the two components and belongs to $R_{\gent}$ by @thm:coble-monodromy-versus-enriques(2), so the two-component arithmetic quotient by $R_{\gent}$ is the single-component quotient by $H$. The normalization theorem applies to this arithmetic map, not to an arbitrary family period map. Equality of the subgroups proves (1)--(2). In particular $-\id_T\in\Gamma_{\Co,2}$, also independently proved by @lem:d2b-sign-is-in-gamma-co-2. The general sign-selected degree formula of the preceding argument (research#824) is retained: for a finite-index $G\subseteq H$, the generic degree of the arithmetic map $D^+/G\to D^+/H$ is $[H:G\{\pm\id\}]$, since the generic stabilizer in $H$ is $\{\pm\id\}$. Thus it is $[H:G]$ when $-\id\in G$, and half that index otherwise. For the actual group $G=H$ the first case gives degree one.
:::

::: {.proposition #prop:d2b-index-exact title="The degree-two index for the actual stack"}
In the notation of @def:gamma-co-groups,
$$
[R_{\gent}:\Gamma_{\Co,2}]=2,\qquad
[\Gamma_{\Co,2}:\widetilde\Orth^+(T_\Co)]=696\,729\,600,\qquad
[R_{\gent}:\widetilde\Orth^+(T_\Co)]=1\,393\,459\,200.
$$
The group $\Gamma_{\Co,2}$ contains the stable positive group, and its discriminant image is $P$.
:::

::: {.proof}
The actual equality with $R_{\gent}\cap\Orth^+(T_\Co)$ is @thm:gamma-co-is-the-stack-monodromy. By @prop:gamma-co-images(3), the full group is the preimage of $P$, of order $696\,729\,600$. The positive-square reflection in the discriminant kernel supplies the other component coset (@thm:coble-monodromy-versus-enriques(2)), so restriction to the component-preserving subgroup leaves the discriminant image unchanged. The indices follow by the group isomorphism theorem.
:::

::: {.remark #rmk:d2b-index-not-the-reverse-inclusion title="The index and the reverse inclusion"}
Both are now established for the actual cover-retaining stack by @thm:gamma-co-is-the-stack-monodromy and @prop:d2b-index-exact. These statements do not compute the monodromy of a particular chosen plane-model family.
:::

::: {.remark #rmk:d2-degree-two-vs-DK13 title="The moduli space $\mcm_\Co(2)$ of Dolgachev--Kondo"}

[@DK13, §8] considers, for an unnodal Coble surface, a polarization $h=[F_1+F_2]$ of degree $2$, corresponding to an embedding $U\injects E$ of the Enriques lattice into $K_S^{\perp}$, and writes the resulting moduli space $\mcm_\Co(2)$; the rational map $\Phi'\colon\mcm_\Co(2)\dashrightarrow\mcm_\Co$ has degree $2^7\cdot17\cdot31$ [@DK13, §8]. That is the same moduli problem as @def:coble-family-degree-two: by @lem:d2-degree-two-polarization the class $h_\Co=F_1+F_2$ is the vector $\tilde h$ of type $\Gamma_{\tilde h}$, so the period map of $\mcm_\Co(2)$ lands in $\bD(T_\Co)/\Gamma_{\tilde h}$, which is the normalization of $\Delta_2$ by @lem:d2-degree-two-base(1), and the identification of the marked space of $\mcm_\Co(2)$ with it is @qst:coble-degree-two-torelli; under that identification the degree of $\Phi'$ is the index $[\Orth(T_\Co):\Gamma_{\tilde h}]=[\Orth(T_\Co):R_{\gent}]=2^7\cdot17\cdot31=67\,456$ of @prop:coble-degree-two-space(2), which is what that degree checks. The unnodal locus is the complement of the $(-2)$-Heegner divisors in $\bD(T_\Co)$, so the period image of $\mcm_\Co(2)$ is open in the normalization of $\Delta_2$ and the two agree birationally. The two objects are therefore not different, as @rmk:degree-two-two-meanings(3) formerly recorded, but the same moduli problem read on the two sides of the cover.
:::

::: {.remark #rmk:degree-two-two-meanings title="The meanings of degree $2$"}

The phrase occurs in three senses, and two of them agree.

1. *The Coble polarization.* That of @def:coble-family-degree-two and of @def:coble-polarization-classes(2): a class $h_\Co\in K_S^{\perp}$ with $h_\Co^2=2$, split as $F_1+F_2$ with $F_i^2=0$, $F_1\cdot F_2=1$ [@DK13, §8]. This is the object D2b asks for, and its base is $\Delta_2$ (@lem:d2-degree-two-base).
2. *The Enriques polarization.* The same class read on the K3 cover: $\tilde h=f^*h_\Co\in S_\En=U(2)\oplus E_8(2)$, of square $4$, which is the vector $h=e+f$ of [@AEGS25, Def. 2.5] fixed by $\gent$ [@AEGS25, Def. 2.6] (@lem:d2-degree-two-polarization). Readings 1 and 2 are the same datum, which is why the divisor $\Delta_2$ of the Enriques period domain and the degree-$2$ polarized Coble moduli space coincide up to normalization; and it is why the base is a divisor of $\fentwo$ and not of the whole space.
3. *The plane model.* The degree is $H^2=2$ of the K3 double cover $X\to\PP^2$ itself, that is the statement that $X$ is a double plane whose branch sextic is $Z$ and whose Coble quotient is $S=\Bl_{10}\PP^2$ (@prop:coble-period-domain(1), @prop:coble-is-the-ten-nodal-sextic-type). It restricts nothing: every classical Coble surface has it, so on this reading the base is the whole of $B$ and not a divisor.

Readings 2 and 3 are not interchangeable: reading 2 is a condition on the Enriques quotient, which is one quotient of the K3 surface and is not the Coble surface, whereas reading 3 is automatic, and a definition that used it would define the unpolarized moduli problem again under another name.
:::

::: {.remark #rmk:d2-what-is-open title="What no source read supplies"}

1. **The coarse space and the family.** $M_\Co$ is a coarse space and carries no family; the family of D2a lives over $B$, which is what @lem:d2-unpolarised-family(3) and @lem:d2-labelled-base-monodromy construct. Nothing here claims a universal family over $M_\Co$, and none exists: a Coble surface with nontrivial automorphism acting nontrivially on $T_\Co$ has no universal family over the coarse space. The universal local system is on the cover-retaining Coble stack, not the coarse space. The actual plane presentation and its lift are distinguished by @thm:gamma-co-is-stable; the unmarked stack image is computed in @thm:gamma-co-is-the-stack-monodromy.
2. **The comparison of the bases.** $B\to\bar B$ is the principal $S_{10}$-bundle of stacks of @lem:d2-labelling-cover, with coarse space $V/(\SL_3\times S_{10})$ over $B$, and $\bar B\to M_\Co$ forgets the sextic; whether the second is birational, that is whether a ten-nodal sextic is determined by its ten nodes, is settled: in a fixed plane it is, by the Bézout count, and the map to the moduli of surfaces is not injective, because a Coble surface has several plane models (@prop:coble-plane-model-comparison(1) and (3)). What is proved is that the base $B=V/\PGL_3$ has group $\Gamma_\Co(B)\subseteq\widetilde\Orth^+(T_\Co)$ and the unlabelled one $\Gamma_\Co(\bar B)\subseteq\Gamma_{10A_1}$, with $[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=10!$ and $[\Gamma_{10A_1}:\widetilde\Orth^+(T_\Co)]=10!$ (@thm:gamma-co-is-stable(1), @lem:gamma-co-labelled-index, @thm:gamma-co-sextic-group(3)--(4)); both inclusions are open as equalities, at @qst:gamma-co-sign-is-realised.
3. **The reverse inclusion for the degree-two family.** The actual equality with the positive restricted stabilizer is proved by @thm:gamma-co-is-the-stack-monodromy. Torelli on actual polarized isomorphism classes and the precise period locus are proved in @qst:coble-degree-two-torelli. This does not identify a particular family base with its period image.
4. **Ample against nef.** [@AEGS25, §1] asks for an *ample* numerical polarization of degree $2$, whereas the degree-$2$ polarized Coble moduli space is defined with a *nef* class of square $2$ [@DK13, §7], called an almost polarization in [@Ste91, §2]. The two conditions differ on the boundary of the cone of curves: $h=F_1+F_2$ with $F_1,F_2$ nef is nef and big on a Picard-general surface (@prop:coble-degree-two-space(1)) but the degenerate split $h=2F_1+R$ with $R$ a $(-2)$-curve is not ample [@DK13, §7]. The full arithmetic divisor $\Delta_2$ is not the base of the smooth moduli problem: @lem:d2-degree-two-base proves the actual classical period image and refutes all-points surjectivity.
5. **The compactification.** Both definitions are stated over the open base. Their extensions over the boundary, and which boundary strata are Coble, are not part of D2 and are not asserted.
:::

::: {.remark #rmk:d2-corrections title="What this section corrects"}

Five corrections to the earlier form of this section, each at its file and line in the commit that introduces this remark.

1. *The family is constructed, not declared.* The earlier definition listed three bases and called the choice part of the definition, while the base named for $\Gamma_\Co$ carried no family; @lem:d2-unpolarised-family now constructs the family and @lem:d2-local-system its local system, and the group is the monodromy of that system.
2. *The labels are a torsor of stacks, not a principal bundle of coarse spaces.* The finite-cover statement, formerly introduced without proof, is @lem:d2-labelling-cover, which proves the torsor statement for the quotient stacks and records that the induced map of coarse spaces is not a covering.
3. *The degree-$2$ object is the Coble polarization.* The earlier definition took an ample degree-$2$ class on the Enriques quotient instead of the class $h_\Co\in K_S^{\perp}$ of @def:coble-polarization-classes(2); @lem:d2-degree-two-polarization proves that the two are the same class on the K3 cover, so the definition can and now does use the Coble class, which is the one @def:gamma-co-groups names.
4. *The base is $\Delta_2$ by normalization, not by inheritance.* The earlier proof applied the pointwise description of the divisor in the full quotient $\bD(\ten)/\Orth(\ten)$ through the finite map $\fentwo\to\bD(\ten)/\Orth(\ten)$ in the wrong direction; @lem:d2-degree-two-base now identifies the two period spaces directly, through @thm:normalization and @prop:coble-degree-two-space(2).
5. *The map $B\to\bar B$ forgetting the order of the labels is a principal $S_{10}$-bundle of stacks in the sense of [@Noo05, Definition 3.3], and the reverse inclusion is not proved.* The earlier proof of $\widetilde\Orth^+(T_\Co)\subseteq\Gamma_\Co$ applied a period map $\per_M\colon V\to\bD(T_\Co)/\widetilde\Orth^+(T_\Co)$ and asserted that it is injective; it is not, since $\PGL_3$-orbits in $V$ give isomorphic $M$-marked K3 covers. The earlier form of @lem:d2-labelling-cover then asserted a principal $S_{10}$-bundle of the coarse spaces $B\to\bar B$, which need not be a covering: a projectivity carrying a sextic to itself and permuting its nodes identifies two points of $B$ over one point of $\bar B$. @lem:d2-labelling-cover now proves the torsor statement for the quotient stacks, and @lem:d2-label-lift proves the fundamental-group sequence from the connectedness of $B$ (@lem:d2-incidence-connected). What those give is the kernel identity $\Gamma_\Co(B)=\Gamma_\Co(\bar B)\cap\ker\bar\rho$ and the index $\abs{\bar\rho(\Gamma_\Co(\bar B))}$, which is $10!$ (@lem:gamma-co-labelled-index); they do not give the reverse inclusion, which is open (@thm:gamma-co-is-stable, @qst:gamma-co-sign-is-realised).
:::
