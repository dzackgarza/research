# Polarizing divisors for the moduli of Coble surfaces {#sec-coble-polarizing-divisors}

A KSBA compactification of a moduli space of K-trivial surfaces is the closure of a space of pairs $(X,\eps R)$, so it needs a polarizing divisor $R$ on each surface (@def:ksba-compactification).
In the sources the divisor is a *canonical choice*: a rational section of the projective bundle of a relatively big and nef line bundle over the moduli stack, equivalently an ample divisor on the generic surface [@AE23, Def. 6.1, arXiv v3 p. 16], or an algebraically varying big and nef divisor defined over a Zariski dense subset of the moduli space [@AEH24, Def. 3.3, arXiv v2 p. 8].
This page treats the existence of such canonically chosen polarizing divisors and the compactifications obtained after adding specified polarizing data. An ordinary polarized moduli problem retains a chosen ample line bundle or class: it does not require that every automorphism of the underlying unpolarized surface preserve that choice. The automorphism obstruction below applies to a divisor assigned canonically to the unpolarized object.

The results of this page that are not attributed to a source are original to this volume, and each is proved here.
A statement that rests on another page of this volume, or on a published statement whose hypotheses are only checked here, says so in its text.

The results are these.

1. On $F^{\mathrm{un}}_\Co = \bD(T_\Co)/\Orth(T_\Co)$ no canonical polarizing divisor of the above kind exists. The classes that are invariant under the automorphisms of a general surface are the multiples of the canonical class (@thm:coble-invariant-classes), no line bundle among them is big (@cor:coble-no-canonical-polarization), and the period map of a family that has a polarization factors through a cover of $F^{\mathrm{un}}_\Co$ of degree divisible by $527$ (@thm:coble-polarized-family).
2. A polarization is an added structure. Its arithmetic period quotient $\bD(T_\Co)/\Gamma_\lambda$ is a finite cover of $F^{\mathrm{un}}_\Co$ (@prop:coble-polarized-moduli); the actual polarized geometric locus is a separate matter (@prop:coble-polarized-actual-period-loci). No finite representable cover of the actual unmarked stack supplies a big and nef class (@thm:coble-finite-stack-cover-obstruction).
3. Two such structures occur in the sources: the plane model (@prop:coble-plane-model-space, @thm:coble-plane-model-compactification) and the numerical polarization of degree $2$ (@prop:coble-degree-two-space, @thm:coble-degree-two-compactification). Their actual stable-pair loci have projective closures with the normalized compactifications of @cor:coble-polarized-semitoroidal-closures.
4. For $F^{\mathrm{un}}_\Co$ itself each cover gives the finite map to the Baily--Borel compactification (@prop:coble-bb-finite). The semifans of the degree-$2$ structure computed in @thm:coble-pair-semifan are not $\Orth(T_\Co)$-invariant (@prop:coble-degree-two-semifan-not-invariant). For the plane model the same question is not decided (@rmk:coble-plane-model-invariance-open). Nonetheless @thm:coble-symmetrized-compactification constructs a normal projective semitoroidal compactification of the unpolarized coarse arithmetic quotient by taking all conjugate polarized limits and their common refinement.

## The surface and its automorphisms

::: {.notation #not:coble-polarizing-setting title="The surface, its K3 cover and the level-two group" defines="$\bar C$; $S_\Co$; $e_0$; $\Lambda$; $x_A$; $\mathcal C_\Lambda$; level-two group; $\Gamma_2$"}

On this page $S = \Bl_{p_1,\dots,p_{10}}\PP^2$, the classes $H, E_1,\dots,E_{10}$ and the K3 double cover $f\colon X\to S$ are as in @not:coble-ten-point-blowup, where $p_1,\dots,p_{10}$ are the nodes of an irreducible rational plane sextic $B$ [@DK13, §3, arXiv v1 p. 5].
The curve $C\iscontainedin S$ is the proper transform (@def:strict-transform) of $B$. It is the only member of $\abs{-2K_S}$, it is a smooth rational curve, and $C = -2K_S$ in $\Pic(S)$, so $C^2 = -4$ (@lem:coble-boundary-self-intersection, @prop:canonical-perp-is-e10).
The involution $\sigma$ is the covering involution of $f$, and $\bar C\definedas f^{-1}(C)$ is its fixed curve, a $(-2)$-curve with $f^*C = 2\bar C$ (@prop:coble-k3-cover).
The lattice $S_\Co\definedas f^*\Pic(S)$ is the invariant lattice $H^2(X,\ZZ)^{\sigma}$, it is isometric to $\latI_{1,10}(2)$, and $T_\Co$ is its orthogonal complement in $H^2(X,\ZZ)$ (@prop:coble-invariant-lattice; [@DK13, (3.7), arXiv v1 p. 5]).
Put $e_0\definedas f^*H$.

Put $\Lambda\definedas K_S^{\perp}\iscontainedin\Pic(S)$.
Then $\Pic(S) = \ZZ K_S\perp\Lambda$ and $\Lambda\cong E_{10}$ (@prop:canonical-perp-is-e10 and its proof).
For an ample class $A$ on $S$ put $x_A\definedas A+(A\cdot K_S)K_S$. Then $x_A\cdot K_S = 0$ and $x_A^2 = A^2+(A\cdot K_S)^2>0$, because $K_S^2=-1$.
Let $\mathcal C_\Lambda$ be the connected component of $\theset{x\in\Lambda\tensor\RR\st x^2>0}$ that contains the classes $x_A$. The ample cone (@def:ample-cone) of $S$ is connected, so there is one such component.
The *level-two group* of $\Lambda$ is
$$
\Gamma_2\definedas\theset{g\in\Orth(\Lambda)\st g(\mathcal C_\Lambda)=\mathcal C_\Lambda,\ g(x)-x\in 2\Lambda\ \text{for all } x\in\Lambda}.
$$
:::

::: {.definition #def:picard-general-coble title="Picard-general Coble surface" defines="Picard-general"}

The surface $S$ of @not:coble-polarizing-setting is *Picard-general* if $\Pic(X) = f^*\Pic(S)$.
:::

Picard-general surfaces exist, and their periods are dense.
The periods of the surfaces $X$ fill an open subset of $\bD(T_\Co)/\Orth(T_\Co)$ [@DK13, Prop. 3.2, arXiv v1 p. 5].
The lattice $S_\Co$ is primitive, so $\Pic(X)\neq S_\Co$ exactly when the period of $X$ is orthogonal to a nonzero vector of $T_\Co$, and the periods with that property form a countable union of proper closed analytic subsets of $\bD(T_\Co)$.

::: {.lemma #lem:coble-k3-negative-curves title="Curves of negative square on the K3 cover, and the classes orthogonal to the canonical class"}

Let $S$ be Picard-general (@def:picard-general-coble).

1. An irreducible curve $D\iscontainedin X$ with $D^2<0$ is $\bar C$ or $f^*E$ for a $(-1)$-curve $E\iscontainedin S$.
2. For every $(-1)$-curve $E\iscontainedin S$ and every $x\in\mathcal C_\Lambda$ one has $x\cdot E>0$.
3. For every $x\in\mathcal C_\Lambda$ the class $f^*x$ is nef with $(f^*x)^2>0$, and $\bar C$ is the only irreducible curve $D$ with $f^*x\cdot D = 0$.
4. $S$ has no $(-2)$-curve.
:::

::: {.proof}

(1) By adjunction on the K3 surface $X$, $D^2 = 2p_a(D)-2\ge-2$, so $D$ is a $(-2)$-curve.
Its class lies in $\Pic(X) = f^*\Pic(S)$, on which $\sigma$ acts trivially, so $\sigma(D)$ and $D$ have the same class, $D\cdot\sigma(D) = D^2<0$, and $\sigma(D) = D$.
If $\sigma$ is the identity on $D$ then $D$ lies in the fixed locus of $\sigma$, and $D=\bar C$.
Otherwise put $E\definedas f(D)$. Then $f^{-1}(E) = D\cup\sigma(D) = D$, and $f$ is unramified at the generic point of $D$, so $f^*E = D$ and $2E^2 = (f^*E)^2 = -2$, that is $E^2=-1$.
The curve $E$ is irreducible and is not $C$, so $K_S\cdot E = -\tfrac12 C\cdot E\le0$. Adjunction on $S$ gives $2p_a(E)-2 = -1+K_S\cdot E$, so $K_S\cdot E$ is odd and at least $-1$; hence $K_S\cdot E=-1$ and $p_a(E)=0$. So $E$ is a $(-1)$-curve.

(2) Put $E'\definedas E-K_S$. Then $E'\cdot K_S = -1+1 = 0$, so $E'\in\Lambda$, and $E'^2 = -1+2-1 = 0$. The class $E'$ is not zero, because $E$ is effective and $K_S$ is not.
For $x\in\Lambda\tensor\RR$ one has $x\cdot E = x\cdot E'$.
The lattice $\Lambda$ has signature (@def:signature) $(1,9)$, so no vector of positive square is orthogonal to a nonzero isotropic vector (@def:isotropic-subspace): the form would be positive semidefinite (@def:calculus-real-positivity) on their span, of dimension $2$, and that span would meet a negative definite (@def:definiteness) subspace of dimension $9$.
So $x\mapsto x\cdot E'$ has no zero on the connected set $\mathcal C_\Lambda$.
At $x_A$ its value is $A\cdot E+(A\cdot K_S)(K_S\cdot E) = A\cdot E+\tfrac12A\cdot C>0$.

(3) One has $f^*x\cdot\bar C = x\cdot C = -2x\cdot K_S = 0$ and $f^*x\cdot f^*E = 2x\cdot E>0$ by (2), and $(f^*x)^2 = 2x^2>0$.
The class $f^*A$ is ample and $f^*x_A\cdot f^*A = 2(A^2+(A\cdot K_S)^2)>0$, so $f^*x_A$ lies in the component $\mathcal C_S$ of the positive cone of $\Pic(X)\tensor\RR$ that contains the ample cone (@lem:k3-positive-cone-component); $f^*\mathcal C_\Lambda$ is connected, so it lies in $\mathcal C_S$.
A class of $\mathcal C_S$ that is nonnegative on every $(-2)$-curve is nef [@AE22, §4D, arXiv v2 p. 17], and by (1) the $(-2)$-curves are $\bar C$ and the curves $f^*E$. So $f^*x$ is nef.
If $D$ is irreducible with $f^*x\cdot D=0$, then $D^2<0$ by the Hodge index theorem, and by (1) and the two intersection numbers $D=\bar C$.

(4) Let $G\iscontainedin S$ be a $(-2)$-curve. Then $G\neq C$ and $K_S\cdot G = 0$, so $G\cdot C = 0$ and $f$ is unramified over $G\cong\PP^1$. So $f^{-1}(G)$ is a disjoint union of two curves that $\sigma$ exchanges, each of square $-2$. By the proof of (1) every irreducible curve of negative square on $X$ is preserved by $\sigma$, which is a contradiction.
:::

::: {.lemma #lem:coble-hodge-isometries title="The Hodge isometries of the transcendental lattice"}

Let $S$ be Picard-general (@def:picard-general-coble). Then the group (@def:group) $G_X$ of Hodge isometries of $T_X = T_\Co$ (@not:k3-automorphism-data) is $\theset{\pm\id}$, and $\sigma_*$ acts on $T_X$ as $-\id$.
:::

::: {.proof}

Let $g\in G_X$ and let $\omega$ span $H^{2,0}(X)$.
The isometry $g$ preserves the real plane $(H^{2,0}\oplus H^{0,2})\intersect(T_X\tensor\RR)$, on which the form is positive definite (@def:definiteness), and its orthogonal complement in $T_X\tensor\RR$, on which the form is negative definite (@def:definiteness). So $g$ lies in a compact group and in the discrete group $\Orth(T_X)$, and has finite order.
Let $g\omega = \zeta\omega$, with $\zeta$ a primitive $m$-th root of unity, and let $K\iscontainedin T_X\tensor\QQ$ be the kernel (@def:kernel-cokernel) of $\Phi_m(g)$, for $\Phi_m$ the $m$-th cyclotomic polynomial.
Eigenvectors of an isometry for the eigenvalues $\mu,\mu'$ are orthogonal unless $\mu\mu'=1$, so the sum $K'$ of the kernels of the other cyclotomic factors is orthogonal to $K$ and to $\omega$.
The integral classes of $K'$ are then of type $(1,1)$, so they lie in $\Pic(X)\intersect T_X = 0$.
Hence $K = T_X\tensor\QQ$, the characteristic polynomial of $g$ is a power of $\Phi_m$, and $\varphi(m)$ divides $\rank T_X = 11$.
Since $\varphi(m)$ is even for $m>2$, this gives $m\in\theset{1,2}$ and $g=\pm\id$.

The involution $\sigma_*$ has invariant lattice $S_\Co$ (@prop:coble-invariant-lattice), which meets $T_X$ in $0$. So $\sigma_*$ has no nonzero fixed vector in $T_X$, and it is $-\id$ there.
:::

::: {.proposition #prop:coble-automorphisms title="The automorphism groups of a Picard-general Coble surface and of its K3 cover"}

Let $S$ be Picard-general (@def:picard-general-coble), and identify $\Pic(X)$ with $\Pic(S)(2) = (\ZZ K_S\perp\Lambda)(2)$ through $f^*$.

1. The map $\varphi\mapsto\varphi_*|_{\Pic(X)}$ has kernel (@def:kernel-cokernel) $\theset{\id,\sigma}$, and its image is the group (@def:group) $A_1 = P_S\intersect\widetilde\Orth(\Pic(X))$ of @cor:k3-aut-projection-kernels. So $\Aut(X)\cong A_1\times\generators{\sigma}$.
2. $A_1 = \theset{\id_{\ZZ K_S}\perp g\st g\in\Gamma_2}$.
3. Every automorphism of $X$ commutes (@def:commutative-diagram) with $\sigma$, and $\Aut(S)\cong\Aut(X)/\generators{\sigma}\cong\Gamma_2$. The group $\Aut(S)$ fixes $K_S$ and acts on $\Lambda$ through $\Gamma_2$.
4. $\Gamma_2$ has finite index (@def:index) in $\Orth(\Lambda)$.
:::

::: {.proof}

For the unnodal Coble surfaces the inclusion $\Aut(S)\supseteq W_{10}(2)$, with $W_{10}(2)$ the subgroup of the Weyl group of $E_{10}$ that acts trivially on $E_{10}/2E_{10}$, is [@CD12, Thm. 3.5, arXiv v2 p. 20], and the equality for a general surface is stated in [@CD12, Remark after the proof of Thm. 3.5, arXiv v2 p. 24]. The proposition does not use them.


(1) By @thm:k3-aut-fibre-product, $\varphi\mapsto(\varphi_*|_{\Pic(X)},\varphi_*|_{T_X})$ is an isomorphism from $\Aut(X)$ onto the fibre product $P_S\times_QG_X$.
By @lem:coble-hodge-isometries, $G_X=\theset{\pm\id}$. The group $A_{T_X}$ is $2$-elementary, so $-\id$ acts trivially on it and $b(\pm\id)=1$.
The fibre product is therefore $\ker a\times\theset{\pm\id} = A_1\times\theset{\pm\id}$, and $\sigma$ is the element $(\id,-\id)$ by @lem:coble-hodge-isometries.

(2) *The inclusion $\supseteq$.* Let $g'\in\Gamma_2$ and $g\definedas\id_{\ZZ K_S}\perp g'$.
The dual lattice of $\Pic(X) = \Pic(S)(2)$ is $\tfrac12\Pic(X)$, so $A_{\Pic(X)}\cong\Pic(S)/2\Pic(S)$, and $g$ acts trivially on it. So $g\in\widetilde\Orth(\Pic(X))$.
It remains to show that $g$ preserves $\Amp(X)$.
Let $\Delta$ be the set of classes of square $-2$ in $\Pic(X)$. A *chamber* is a connected component of the complement in $\mathcal C_S$ of the hyperplanes $\delta^{\perp}$, $\delta\in\Delta$, and $\Amp(X)$ is a chamber (@cons:chamber-cone).
For $\delta\in\Delta$, Riemann--Roch on the K3 surface gives $\chi(\OO_X(\delta))=2+\delta^2/2=1$; Serre duality implies $h^0(\delta)+h^0(-\delta)\ge1$. Both signs cannot be effective because an ample class pairs strictly positively with any nonzero effective divisor. Thus exactly one sign is effective.

Let $x\in\mathcal C_\Lambda$ and $p\definedas f^*x$.
By @lem:coble-k3-negative-curves(3), $p$ is nef of positive square and $\bar C$ is the only irreducible curve orthogonal to $p$. If an effective root $\delta\in\Delta$ satisfies $\delta\cdot p=0$, take any effective representative $D=\sum_i m_iD_i$, with distinct irreducible curves $D_i$ and positive integer multiplicities $m_i$. Nefness gives $p\cdot D_i\ge0$ for all $i$, and $\sum_i m_i(p\cdot D_i)=0$ forces each summand to vanish. The Hodge index theorem gives $D_i^2<0$ because $p^2>0$ and the class of each $D_i$ is nonzero (it pairs positively with an ample class). The preceding lemma then forces every $D_i$ to be $\bar C$. Thus $D=m\bar C$, and $-2=D^2=-2m^2$ gives $m=1$. This proves the required assertion about roots orthogonal to $p$ without assuming that an arbitrary effective root divisor has only negative-square irreducible components.
Only finitely many classes of $\Delta$ are orthogonal to a point of a compact neighbourhood $V$ of $p$ in $\mathcal C_S$: for $y\in V$ the form $N_y(v)\definedas 2(v\cdot y)^2/y^2-v^2$ is positive definite and depends continuously on $y$, and a class $\delta\in\Delta$ with $\delta\cdot y=0$ has $N_y(\delta)=2$, so these classes lie in a bounded subset of the lattice.
So $p$ has a convex open neighbourhood $U_p\iscontainedin\mathcal C_S$ that meets no hyperplane $\delta^{\perp}$, $\delta\in\Delta$, other than $\bar C^{\perp}$.
The half $U_p^+\definedas\theset{y\in U_p\st y\cdot\bar C>0}$ is convex and meets no hyperplane, so it lies in one chamber. For an ample class $A'$ and small $t>0$ the class $p+tA'$ is ample and lies in $U_p^+$. So $U_p^+\iscontainedin\Amp(X)$.

The class $p'\definedas g(p) = f^*(g'x)$ is of the same kind, because $g'x\in\mathcal C_\Lambda$. So $g$ preserves $\mathcal C_S$, it permutes the classes of $\Delta$, and it permutes the chambers.
Since $g$ fixes the class $\bar C = -f^*K_S$, the set $g(U_p^+)$ consists of classes that are positive on $\bar C$, and it contains points of $U_{p'}$; so it meets $U_{p'}^+\iscontainedin\Amp(X)$.
The chamber $g(\Amp(X))$ contains $g(U_p^+)$, so it meets $\Amp(X)$, and $g(\Amp(X))=\Amp(X)$, that is $g\in P_S$.

*The inclusion $\iscontainedin$.* Let $s\in A_1$, and let $\varphi\in\Aut(X)$ be the automorphism with $\varphi_* = s\perp\id_{T_X}$.
Then $\varphi_*$ commutes with $\sigma_*$, so $\varphi$ commutes with $\sigma$ by (1), and $\varphi$ preserves the fixed curve $\bar C$.
So $s$ fixes $f^*K_S = -\bar C$, and $s = \id_{\ZZ K_S}\perp s'$ with $s'\in\Orth(\Lambda)$.
The group $P_S$ preserves $\mathcal C_S$ (@lem:k3-positive-cone-component), and $f^*\mathcal C_\Lambda$ is the set of classes of $\mathcal C_S$ orthogonal to $\bar C$; so $s'(\mathcal C_\Lambda)=\mathcal C_\Lambda$.
Since $s$ acts trivially on $\Pic(S)/2\Pic(S)$ and $\Lambda$ is a direct summand of $\Pic(S)$, $s'$ acts trivially on $\Lambda/2\Lambda$. So $s'\in\Gamma_2$.

(3) By (1) the element $\sigma_*$ is central, and $\varphi\mapsto\varphi_*$ is injective, so every $\varphi\in\Aut(X)$ commutes with $\sigma$ and descends to $S = X/\sigma$. An automorphism of $X$ over $S$ is $\id$ or $\sigma$.
An automorphism $\psi$ of $S$ preserves $C$, the only member of $\abs{-2K_S}$. The cover $f$ is defined by the line bundle $\OO_S(-K_S)$ and a section of its square with zero locus $C$ (@prop:coble-k3-cover), and $\psi$ carries these data to themselves up to a scalar on the section; so $\psi$ lifts to $X$.
Hence $\Aut(S)\cong\Aut(X)/\generators{\sigma}\cong A_1$, and the action on $\Pic(S)$ is the one in (2), because $f^*\psi_* = \varphi_*f^*$ for a lift $\varphi$ of $\psi$.

(4) The kernel of $\Orth(\Lambda)\to\mathrm{GL}(\Lambda/2\Lambda)$ has finite index, and the subgroup of $\Orth(\Lambda)$ that preserves $\mathcal C_\Lambda$ has index $2$. $\Gamma_2$ is their intersection.
:::

::: {.lemma #lem:finite-index-no-finite-orbit title="A subgroup of finite index has no nonzero vector with a finite orbit"}

Let $G\iscontainedin\Orth(\Lambda)$ be a subgroup of finite index (@def:index), and let $v\in\Lambda\tensor\QQ$ have a finite $G$-orbit. Then $v=0$.
:::

::: {.proof}

The stabilizer (@def:group-orbit) of $v$ in $G$ has finite index in $\Orth(\Lambda)$, so it is enough to treat a vector $v$ that $G$ fixes.
Let $e\in\Lambda$ be isotropic (@def:orthogonal-complement) and $a\in\Lambda$ with $a\cdot e=0$. The Eichler--Siegel transvection $E_{e,a}$ of @def:eichler-siegel maps $\Lambda$ to itself, because $\Lambda$ is even (@def:even-bilinear-form) and hence $a^2$ is even for $a\in\Lambda$ (@prop:eichler-integrality-criterion), and a substitution in its formula gives $E_{e,a}E_{e,b} = E_{e,a+b}$ for $a,b$ orthogonal to $e$.
So the elements $E_{e,ka}$, $k\in\ZZ$, form a cyclic subgroup, and $E_{e,Na}\in G$ for some $N\ge1$.
Then
$$
0 = E_{e,Na}(v)-v = N(e\cdot v)\,a-\bigl(N(a\cdot v)+\tfrac12N^2a^2(e\cdot v)\bigr)e.
$$
For $a$ not proportional to $e$ this gives $e\cdot v=0$ and then $a\cdot v=0$.
The vectors $a\in e^{\perp}$ not proportional to $e$ span $e^{\perp}$, so $v$ is orthogonal to $e^{\perp}$, that is $v\in\QQ e$.
The lattice $\Lambda\cong U\oplus E_8$ has two isotropic vectors (@def:isotropic-subspace) that are not proportional. So $v=0$.
:::

## No polarizing divisor on the unpolarized surfaces

::: {.theorem #thm:coble-invariant-classes title="The classes with a finite orbit are the multiples of the canonical class"}

Let $S$ be Picard-general (@def:picard-general-coble).

1. If the $\Aut(S)$-orbit of $L\in\Pic(S)\tensor\QQ$ is finite, then $L\in\QQ K_S$.
2. If the $\Aut(X)$-orbit of $L\in\Pic(X)\tensor\QQ$ is finite, then $L\in\QQ\bar C$.

In particular $(\Pic(S)\tensor\QQ)^{\Aut(S)} = \QQ K_S$ and $(\Pic(X)\tensor\QQ)^{\Aut(X)} = \QQ\bar C$.
:::

::: {.proof}

Write $L = aK_S+L'$ with $L'\in\Lambda\tensor\QQ$.
By @prop:coble-automorphisms(3), $\Aut(S)$ fixes $K_S$ and acts on $\Lambda$ through $\Gamma_2$, so the $\Gamma_2$-orbit of $L'$ is finite.
By @prop:coble-automorphisms(4) and @lem:finite-index-no-finite-orbit, $L'=0$.
For (2), $\Pic(X)\tensor\QQ = f^*\Pic(S)\tensor\QQ$, the group (@def:group) $\Aut(X)$ acts on it through $A_1$ (@prop:coble-automorphisms(1) and (2)), and $f^*K_S = -\bar C$.
:::

::: {.corollary #cor:coble-no-canonical-polarization title="No invariant big class, and the invariant effective divisors"}

Let $S$ be Picard-general (@def:picard-general-coble).

1. A line bundle on $S$ whose class is $\Aut(S)$-invariant is $\OO_S(aK_S)$, and $h^0(S,\OO_S(aK_S))\le1$ for every $a\in\ZZ$. So no such line bundle is big.
2. An effective divisor on $S$ that $\Aut(S)$ preserves is $mC$ with $m\ge0$.
3. A line bundle on $X$ whose class is $\Aut(X)$-invariant is $\OO_X(a\bar C)$. It is not big, and it is nef only for $a=0$. An effective divisor on $X$ that $\Aut(X)$ preserves is $m\bar C$ with $m\ge0$.
:::

::: {.proof}

(1) The class is $aK_S$ by @thm:coble-invariant-classes, and $K_S$ is primitive (@def:primitive-embedding) in $\Pic(S)$.
For $a>0$, $h^0(aK_S)=0$ on the rational surface $S$.
Let $a=-m<0$ and $D\in\abs{-mK_S}$. Then $D\cdot C = 2mK_S^2 = -2m<0$, so $C$ is a component of $D$ and $D-C\in\abs{-(m-2)K_S}$.
By induction, $\abs{-mK_S}=\theset{\tfrac m2C}$ for even $m$, and $\abs{-mK_S}$ is empty for odd $m$ because $\abs{-K_S}$ is empty.

(2) The class of the divisor is $-mK_S$ with $m\ge0$ by @thm:coble-invariant-classes, and (1) gives the divisor.

(3) The class is $a\bar C$ by @thm:coble-invariant-classes. The curve $\bar C$ is a $(-2)$-curve, so $h^0(a\bar C)\le1$ for all $a$, $\abs{m\bar C}=\theset{m\bar C}$ for $m\ge0$, and $a\bar C\cdot\bar C=-2a$, which is negative for $a>0$; for $a<0$ the class $a\bar C$ is negative on an ample class.
:::

::: {.remark #rmk:coble-canonical-means-invariant title="A canonical choice is invariant under automorphisms"}

A canonical choice of polarizing divisor is a section of a bundle over the moduli stack [@AE23, Def. 6.1, arXiv v3 p. 16], and where the stack has generic inertia the divisor "must be preserved" by it [@AE23, Rem. 6.10, arXiv v3 p. 17]; in [@AEH24, Def. 3.3 and Def. 3.4, arXiv v2 p. 8] it is a divisor in every flat family of K3 surfaces with automorphism.
For the K3 surfaces with an involution of type $(11,11,1)$ the coarse space of that stack is an open subset of $\bD(T_\Co)/\Orth(T_\Co)$ [@AE22, §2C, arXiv v2 p. 7], and the inertia group of the surface $(X,\sigma)$ is $\Aut(X,\sigma)$, which is $\Aut(X)$ for a Picard-general surface (@prop:coble-automorphisms(3)).
So a canonical choice on an open subset of that moduli space gives, on every Picard-general surface in it, an $\Aut(X)$-invariant big and nef divisor. By @cor:coble-no-canonical-polarization(3) there is none.
The fixed curve $\bar C$ is the specified functorially chosen effective divisor, and it fails the ampleness condition, which is @thm:coble-n-recognizable-verdict.

The following shorter argument reaches the same conclusion from three statements, and each of the three holds.
A functorially chosen polarizing divisor is invariant under $\Aut(X,\sigma)$.
The automorphisms of a K3 surface that preserve a big and nef line bundle form a finite group; this is the step used in [@AEH24, Prop. 2.12 and its proof, arXiv v2 p. 6].
The general K3 surface of type $(11,11,1)$ has an infinite automorphism group: of the $75$ families, $51$ satisfy the genus assumption, and the only other family with $\abs{\Aut(X)}<\infty$ is $(g,k,\delta)=(1,9,1)$ [@AEH24, §1, arXiv v2 p. 2], while $(11,11,1)$ has $g=k=0$ (@prop:nikulin-fixed-locus); here it is @prop:coble-automorphisms(4).
@thm:coble-invariant-classes is sharper: it names the invariant classes, and it excludes a finite set of big classes that the automorphisms permute.
The same finiteness holds for stable pairs, whose automorphism groups are finite [@AE23, §6B, arXiv v3 p. 17].
:::

::: {.theorem #thm:coble-finite-stack-cover-obstruction title="Finite covers of the unmarked stack do not supply a polarization"}

Work over $\CC$, and let $\mcM$ be the actual cover-retaining unpolarized Coble stack of @def:coble-moduli-functor, with the local cover presentations and descent of @lem:coble-moduli-functor-stack. Let $a:\mcP\to\mcM$ be a morphism of stacks. Suppose its geometric $2$-fibre over a Picard-general Coble cover $x=(X\to S,\sigma)$ is nonempty and has finitely many isomorphism classes. Then on $\mcP$ no assignment of a rational divisor class on the Coble surface or on its K3 cover, compatible with isomorphisms, can be big and nef over $x$. In particular a finite representable surjective morphism to a nonempty open substack of $\mcM$ cannot supply such a class on all its objects. This also holds for a finite collection of classes permuted by isomorphisms if each class is big and nef.

In contrast, the arithmetic finite covers furnished by polarizations are covers of the separated period quotient, not finite representable covers of this stack. For the actual degree-two forgetful morphism of @def:coble-family-degree-two, the geometric $2$-fibre over a Picard-general point has infinitely many isomorphism classes, although the forgetful map of arithmetic quotients has degree $67\,456$.

:::

::: {.proof}

An object of the $2$-fibre is a pair $(y,\theta:a(y)\simeq x)$; an isomorphism from $(y,\theta)$ to $(y',\theta')$ is an isomorphism $b:y\simeq y'$ such that $\theta' a(b)=\theta$. The group $A=\Aut_{\mcM}(x)$ acts on its isomorphism classes by postcomposition of $\theta$. For any chosen $(y,\theta)$ the stabilizer of its class is exactly the image of $\Aut_{\mcP}(y)$ in $A$ under $b\mapsto\theta a(b)\theta^{-1}$: indeed, fixing the class is precisely the existence of such an isomorphism (inverting it if necessary). The orbit-stabilizer bijection identifies the index of this image with the orbit's cardinality, so the index is finite. No assertion of injectivity on inertia is needed for this argument.

An assigned divisor class at $y$, transported by $\theta$ to the underlying surface or K3 cover of $x$, is invariant under this finite-index image. Consequently its $A$-orbit is finite. For a finite collection the stabilizer of any member has finite index in that image as well. By @prop:coble-automorphisms(1)--(4), on the Picard-general cover the images of $A$ on the two Picard groups are the automorphism actions used in @thm:coble-invariant-classes: automorphisms of the Coble surface lift to the cover, and the cover automorphisms commute with $\sigma$. Thus the finite-orbit theorem forces the class to be a rational multiple of $K_S$ or $\bar C$. Such a class is either zero or of strictly negative square. A big and nef rational class on a smooth projective surface has positive square (its volume is its self-intersection), hence none of these classes is big and nef. A finite representable morphism has a finite algebraic-space fibre, which over an algebraically closed field is a finite scheme with finitely many geometric points; this gives the asserted special case. Picard-general points meet every nonempty open of the period locus by the density argument preceding @lem:coble-k3-negative-curves and the local marked families of @thm:gamma-co-is-the-stack-monodromy.

For the degree-two forgetful morphism, a choice in the $2$-fibre over $x$ is exactly a nef degree-two numerical class on the fixed surface $S$, since $\theta$ identifies the underlying object and its cover. Its isomorphisms must induce the identity on that object via $\theta$; distinct classes are therefore not isomorphic in the $2$-fibre. Such classes exist by @prop:coble-degree-two-space(1), and the orbit of each under $A$ is infinite by the finite-orbit theorem just used. On passing instead to isomorphism classes of unmarked objects, classes on a fixed surface are taken modulo its automorphism group. Their number at the Picard-general point is the finite index computed in @prop:coble-degree-two-space(3). This is why the arithmetic covering degree does not contradict the infinite geometric fibre of the actual forgetful morphism.

:::

::: {.theorem #thm:coble-polarized-family title="A polarized family has a period map of degree divisible by $527$"}

Let $g\colon\mathcal X\to B$ be a smooth proper family of K3 surfaces over a connected complex manifold, with an involution $\sigma_B$ of $\mathcal X$ over $B$, such that every fibre $(X_b,\sigma_b)$ is the K3 cover of a Coble surface as in @not:coble-polarizing-setting.
Suppose that $\mathcal X$ has a line bundle that is big and nef on every fibre.
Then the period map (@def:period-map) $p\colon B\to\bD(T_\Co)/\Orth(T_\Co)$ factors through $\bD(T_\Co)/\Gamma'$ for a subgroup $\Gamma'\iscontainedin\Orth(T_\Co)$ that contains the discriminant kernel (@def:mm-integral-spinor-data) and whose index (@def:index) is divisible by $17\cdot31=527$.
If $p$ is a dominant generically finite algebraic map of integral varieties, its degree (@def:graded-object) is divisible by $527$. More generally the same conclusion holds when $p$ restricts to a finite surjective map over a nonempty Zariski open of the period quotient. In particular no such map is birational. For an arbitrary holomorphic parameter space the factorization still holds, but it does not by itself assign a global finite degree to the parameterization.
:::

::: {.proof}

Let $M$ be the line bundle. The class $\lambda\definedas c_1(M)+\sigma_B^*c_1(M)$ is a section of $R^2g_*\ZZ$ that is $\sigma_B$-invariant, and $\lambda_b^2>0$, because $\lambda_b$ is a sum of two big and nef classes (@def:nef-cone).
Fix $b\in B$, put $S_b\definedas H^2(X_b,\ZZ)^{\sigma_b}\cong S_\Co$ and $T_b\definedas S_b^{\perp}\cong T_\Co$, and let $\mu$ be the monodromy representation (@def:transport-and-monodromy) of $\pi_1(B,b)$ on $H^2(X_b,\ZZ)$.
It commutes (@def:commutative-diagram) with $\sigma_b^*$, so it preserves $S_b$ and $T_b$; write $\mu_S$ and $\mu_T$ for the two restrictions.
By @cor:lifting-unimodular the discriminant actions of $\mu_S(c)$ and $\mu_T(c)$ correspond under the gluing isometry $\gamma_q$, for every $c$.

The group (@def:group) $\mu_S(\pi_1(B,b))$ fixes $\lambda_b$, so it lies in $F\definedas\Stab_{\Orth(S_b)}(\lambda_b)$.
The lattice $S_b$ has signature $(1,10)$ and $\lambda_b^2>0$, so $F$ acts faithfully on the negative definite (@def:definiteness) lattice $\lambda_b^{\perp}\intersect S_b$, and $F$ is finite.
An element of prime order $\ell$ of $\mathrm{GL}_{11}(\ZZ)$ has a primitive $\ell$-th root of unity among its eigenvalues, so $\ell-1\le11$. So $F$ has no element of order $17$ or $31$, and $\abs F$ is prime to $17\cdot31$.
Let $\bar F$ be the image of $F$ in $\Orth(q_{S_b})$ and $\Gamma'\iscontainedin\Orth(T_b)$ the preimage of $\gamma_q\bar F\gamma_q^{-1}$ under $\rho\colon\Orth(T_b)\to\Orth(q_{T_b})$.
Then $\mu_T(\pi_1(B,b))\iscontainedin\Gamma'$ and $\ker\rho\iscontainedin\Gamma'$.
The map $\rho$ is surjective (@thm:two-elementary-surjectivity) and $\abs{\Orth(q_{T_\Co})} = 2^{21}\cdot3^5\cdot5^2\cdot7\cdot17\cdot31$ (@prop:coble-discriminant-group), so $[\Orth(T_b):\Gamma'] = \abs{\Orth(q_{T_b})}/\abs{\bar F}$ is divisible by $17\cdot31$.

On the universal cover of $B$ the local system $R^2g_*\ZZ$ is trivial, and the period map lifts to a map to $\bD(T_b)$ that is equivariant for $\mu_T$. So $p$ factors through $\bD(T_b)/\mu_T(\pi_1(B,b))$, and hence through $\bD(T_b)/\Gamma'$.
Both $\Gamma'$ and $\Orth(T_b)$ contain $-\id$, and $\Orth(T_b)/\theset{\pm\id}$ acts effectively on $\bD(T_b)$, so $\bD(T_b)/\Gamma'\to\bD(T_b)/\Orth(T_b)$ has degree $[\Orth(T_b):\Gamma']$. In the algebraic case the intermediate lift can be taken algebraic: over the open on which the finite arithmetic cover is étale, its pullback to the normal parameter space is finite étale, and the holomorphic lift selects a connected component of degree one. Connected components of a finite étale cover of a complex algebraic variety agree with those of its analytification, by the Riemann existence theorem; the degree-one component is an algebraic section. Thus on this open the lift is algebraic. Dominance of the composite implies dominance of the lift, since the finite map between the integral period varieties preserves dimensions of closed images. Hence the extension of function fields factors through the field of the intermediate period variety and degrees multiply.

In the other stated case, restrict the nonempty Zariski open further to the smooth locus of the target away from the branch locus of the finite arithmetic cover and of the given finite surjective map. These branch loci are proper closed analytic subsets on that open; they need not be algebraic for the latter map. The resulting restriction of the intermediate period variety is connected: first a nonempty Zariski open in an irreducible variety is connected, and deleting proper closed analytic subsets from its connected smooth locus leaves it path connected. The lift then gives a covering of that restriction: locally it is a map over the common base between finite topological covering spaces, so its image is a union of connected components. It is nonempty, hence surjective, and its degree is constant. The covering degrees again multiply. A holomorphic choice of a single local sheet over a small analytic open has no such consequence; it is not a birational map to the arithmetic quotient.
:::

## Polarizations as added structures

Fix a primitive embedding $S_\Co\iscontainedin\lkt$ with orthogonal complement $T_\Co$, let $\rho\colon\Orth(T_\Co)\to\Orth(q_{T_\Co})$ be the discriminant representation, and let $a$ and $b$ be the maps of @not:k3-automorphism-data for the pair $(S_\Co,T_\Co)$: $a(s)$ is the discriminant action of $s\in\Orth(S_\Co)$, and $b(t)$ is the discriminant action of $t\in\Orth(T_\Co)$ transported to $A_{S_\Co}$ by the gluing isometry.

::: {.proposition #prop:coble-polarized-moduli title="The moduli space of Coble surfaces with a polarization of a fixed type"}

Let $\lambda\in S_\Co$ with $\lambda^2>0$, and put
$$
\Gamma_\lambda\definedas\theset{\gamma|_{T_\Co}\st\gamma\in\Orth(\lkt),\ \gamma(S_\Co)=S_\Co,\ \gamma(\lambda)=\lambda}.
$$
A pair $(S,\ell)$ of a Coble surface and a nef class (@def:nef-cone) $\ell\in\Pic(S)$ is *of type $\lambda$* if there is an isometry $\phi\colon H^2(X,\ZZ)\to\lkt$ with $\phi(f^*\Pic(S))=S_\Co$ and $\phi(f^*\ell)=\lambda$.

1. $\Gamma_\lambda = b^{-1}\bigl(a(\Stab_{\Orth(S_\Co)}(\lambda))\bigr)$. It contains $\ker\rho$, the group (@def:group) $\Stab_{\Orth(S_\Co)}(\lambda)$ is finite, and
$$
[\Orth(T_\Co):\Gamma_\lambda] = \frac{\abs{\Orth(q_{T_\Co})}}{\abs{a(\Stab_{\Orth(S_\Co)}(\lambda))}},
$$
which is divisible by $527$.
2. The period $\phi_\CC(H^{2,0}(X))$ of a pair of type $\lambda$ is well defined in $\bD(T_\Co)/\Gamma_\lambda$, and two pairs of type $\lambda$ with Picard-general (@def:picard-general-coble) surfaces are isomorphic if and only if their periods in $\bD(T_\Co)/\Gamma_\lambda$ are equal.
3. On a Picard-general surface $S$ whose K3 cover has a marking $\phi$ with $\phi(f^*\Pic(S))=S_\Co$, the nef classes $\ell$ with $(S,\ell)$ of type $\lambda$ form $[\Orth(T_\Co):\Gamma_\lambda]$ orbits (@def:group-orbit) of $\Aut(S)$, each of them infinite.
:::

::: {.proof}

(1) By @cor:lifting-unimodular, $s\perp t$ extends to $\lkt$ exactly when $a(s)=b(t)$, which is the first formula; it gives $\ker\rho=\ker b\iscontainedin\Gamma_\lambda$.
The stabilizer (@def:group-orbit) is finite, and the order of its image is prime to $17\cdot31$, by the argument of the proof of @thm:coble-polarized-family.
The map $b$ is surjective by @thm:two-elementary-surjectivity, which gives the index (@def:index), and the order of $\Orth(q_{T_\Co})$ is in @prop:coble-discriminant-group.

(2) Two markings as in the definition differ by an isometry of $\lkt$ that preserves $S_\Co$ and fixes $\lambda$, so the period is well defined modulo $\Gamma_\lambda$, and isomorphic pairs have the same period.
Conversely let $(S,\ell)$ and $(S',\ell')$ have markings $\phi,\phi'$ with the same period. Then $\psi\definedas\phi'^{-1}\phi$ is a Hodge isometry from $H^2(X,\ZZ)$ to $H^2(X',\ZZ)$ with $\psi(f^*\ell)=f'^*\ell'$ and $\psi(\Pic(X))=\Pic(X')$.
The classes $f^*\ell$ and $f'^*\ell'$ are nef of positive square, so $\psi$ carries the positive cone of $X$ to that of $X'$, and there is a unique $w$ in the group generated by the reflections in the $(-2)$-classes of $\Pic(X')$ such that $w\psi$ carries the Kähler cone (@def:closed-cone) of $X$ to that of $X'$ [@AE23, §2A, arXiv v3 p. 5].
Then $w\psi = \varphi_*$ for an isomorphism (@def:isomorphism-of-objects) $\varphi\colon X\to X'$ [@AE23, Thm. 2.3, arXiv v3 p. 5].
The classes $f'^*\ell'$ and $w(f'^*\ell')=\varphi_*(f^*\ell)$ are both nef, and the closure of $\Amp(X')$ is a fundamental domain (@def:fundamental-domain) for that reflection group (@def:reflection-group) [@PS24, Proposition 19.1.3(2)], so they are equal.
The isometry $\varphi_*$ carries $\sigma_*$, which is $\id\perp-\id$ on $\Pic(X)\perp T_X$ (@lem:coble-hodge-isometries), to $\sigma'_*$; so $\varphi$ commutes (@def:commutative-diagram) with the involutions, it descends to an isomorphism $S\to S'$, and that isomorphism carries $\ell$ to $\ell'$.

(3) Let $x\in\bD(T_\Co)$ be the period of $(X,\phi)$ and $t\in\Orth(T_\Co)$. The map $a$ is surjective (@thm:two-elementary-surjectivity), so $t$ extends to an isometry $\gamma$ of $\lkt$ that preserves $S_\Co$, and $\gamma\phi$ is a marking with period $tx$. The class $\phi^{-1}\gamma^{-1}(\lambda)$ lies in $\Pic(X)$ and has positive square; a product $w$ of reflections in $(-2)$-classes and of $\pm\id_{\Pic(X)}$ carries it to a nef class $f^*\ell$, and $\gamma\phi w^{-1}$ is a marking of $(S,\ell)$ with period $tx$, because $w$ acts trivially on the discriminant group and extends by the identity of $T_X$ or by $-\id$.
So every point of the fibre of $\bD(T_\Co)/\Gamma_\lambda\to\bD(T_\Co)/\Orth(T_\Co)$ over the class of $x$ is the period of a pair $(S,\ell)$, and by (2) the fibre is the set of $\Aut(S)$-orbits of such classes. Its cardinality is the index, the stabilizers in $\Orth(T_\Co)/\theset{\pm\id}$ of a Picard-general period being trivial by @lem:coble-hodge-isometries.
An orbit is infinite because the stabilizer of $\ell$ in $\Aut(S)$ is finite, as in (1), and $\Aut(S)$ is infinite (@prop:coble-automorphisms).
:::

::: {.proposition #prop:coble-plane-model-space title="The plane model"}

Let $\lambda = e_0 = f^*H$, of square $2$, and write $\Gamma_P\definedas\Gamma_{e_0}$.

1. $\Stab_{\Orth(S_\Co)}(e_0)$ is the group (@def:group) of signed permutations of $f^*E_1,\dots,f^*E_{10}$, its image under $a$ is the symmetric group $S_{10}$, and
$$
[\Orth(T_\Co):\Gamma_P] = \frac{2^{21}\cdot3^5\cdot5^2\cdot7\cdot17\cdot31}{10!} = 2^{13}\cdot3\cdot17\cdot31 = 12\,951\,552 .
$$
2. Let $F_2 = \bD(e_0^{\perp})/\theset{\gamma\in\Orth(\lkt)\st\gamma(e_0)=e_0}$ be the moduli space of polarized K3 surfaces of degree (@def:graded-object) $2$ [@AE23, Thm. 2.11, arXiv v3 p. 6]. The map $\bD(T_\Co)/\Gamma_P\to F_2$ is finite onto a closed subset (@def:closed-subset) $Z_P$ and injective (@def:injective-map) on the Picard-general (@def:picard-general-coble) periods. The general point of $Z_P$ is the double plane branched along an irreducible rational sextic with ten nodes.
3. $\bD(T_\Co)/\Gamma_P$ has exactly five $0$-cusps. In the basis (@def:based-module) $[\tfrac12e_0],[\tfrac12f^*E_1],\dots,[\tfrac12f^*E_{10}]$ of $A_{S_\Co}$ they are the $S_{10}$-orbits of the nonzero isotropic classes (@def:descent-class) $\sum_ka_k[\,\cdot\,]$, $a_k\in\theset{0,1}$, namely those with $a_0=0$ and $4$ or $8$ further coordinates equal to $1$, and those with $a_0=1$ and $1$, $5$ or $9$ further coordinates equal to $1$; the orbits (@def:group-orbit) have $210$, $45$, $10$, $252$ and $10$ elements.
:::

::: {.proof}

That $Z_P$ is an algebraic subvariety of $F_2$, and that $\bD(T_\Co)/\Gamma_P$ is its normalization, is the statement used for the Enriques locus in [@AEGS25, Lemma 2.8, arXiv v2 p. 6] and for the Heegner divisor in @thm:normalization; the proof below gives the analytic statement and does not prove algebraicity.


(1) An isometry of $S_\Co\cong\latI_{1,10}(2)$ that fixes $e_0$ is an isometry of $e_0^{\perp}\cong\generators{-2}^{10}$, and those are the signed permutations of the ten basis vectors; each of them extends by $e_0\mapsto e_0$.
A signed permutation acts on $A_{S_\Co}\cong\Pic(S)/2\Pic(S)$ by the underlying permutation of the classes of the $E_i$. So the image has order $10!=2^8\cdot3^4\cdot5^2\cdot7$, and @prop:coble-polarized-moduli(1) gives the index.

(2) An isometry of $\lkt$ preserves $S_\Co$ exactly when it preserves $T_\Co$, so $\Gamma_P$ is the image of the stabilizer of $T_\Co$ in the group of $F_2$, and the map is defined.
Put $N\definedas S_\Co\intersect e_0^{\perp}\cong\generators{-2}^{10}$.
A translate of $\bD(T_\Co)$ by an element $\gamma$ of the group of $F_2$ is $\bD(N'^{\perp})$ for $N'=\gamma(N)$, and $N'$ is spanned by ten vectors of square $-2$ that are orthogonal to every period of the translate.
For a compact set $K$ of periods, the vectors of square $-2$ of $e_0^{\perp}$ that are orthogonal to a point of $K$ are finitely many: such a vector $v$ is orthogonal to the positive definite plane $P_x$ spanned by the real and imaginary parts of the period $x$, the form $-v^2+2\abs{\operatorname{pr}_{P_x}v}^2$ is positive definite and continuous in $x$, and it takes the value $2$ at $v$.
So only finitely many translates meet $K$, the union of the translates is a closed analytic subset, and the map from $\bD(T_\Co)/\Gamma_P$ onto its image $Z_P$ is proper with finite fibres: the elements $\gamma$ with a given $\gamma(N)$ form one coset of the stabilizer of $T_\Co$.
If $x$ and $\gamma x$ are Picard-general periods in $\bD(T_\Co)$, then $\gamma$ carries $x^{\perp}\intersect\lkt=S_\Co$ to $(\gamma x)^{\perp}\intersect\lkt=S_\Co$, so $\gamma|_{T_\Co}\in\Gamma_P$.
The general point is the pair $(X,e_0)$ of @not:coble-polarizing-setting: the linear system $\abs{e_0}$ is the composite of $f$ with the blowdown $S\to\PP^2$, a double cover of $\PP^2$ branched along $B$ [@DK13, §3, arXiv v1 p. 5].

(3) $\Gamma_P$ contains $\ker\rho$, so by @thm:cusp-lifting(1) its orbits of primitive isotropic vectors correspond to the orbits of $\rho(\Gamma_P)$ on the nonzero isotropic classes of $A_{T_\Co}$, and by @prop:coble-polarized-moduli(1) and (1) these are the orbits of $S_{10}$ on the nonzero isotropic classes of $A_{S_\Co}$, the gluing isometry preserving isotropy.
The class with coordinates $a_k$ has $q$-value $\tfrac12\bigl(a_0-\sum_{i\ge1}a_i\bigr)$ modulo $2$, because $(\tfrac12e_0)^2=\tfrac12$ and $(\tfrac12f^*E_i)^2=-\tfrac12$. It is isotropic exactly when $a_0-\sum_{i\ge1}a_i$ is divisible by $4$, which gives the five orbits, and $\binom{10}4+\binom{10}8+\binom{10}1+\binom{10}5+\binom{10}9 = 527$, the number of nonzero isotropic classes (@thm:coble-zero-cusp-count(1)).
:::

::: {.proposition #prop:coble-degree-two-space title="The numerical polarization of degree $2$"}

Let $h = F_1+F_2\in\mathcal C_\Lambda$ with $F_1,F_2\in\Lambda$, $F_i^2=0$ and $F_1\cdot F_2=1$, a degree-$2$ numerical quasi-polarization (@def:coble-polarization-classes), and $\lambda=\tilde h=f^*h$, of square $4$.
Take the embedding $S_\Co\iscontainedin\lkt$ and the vector $\delta$ of @def:gamma-co-groups, so that $\delta$ is the class of $\bar C$, $S_\En = \delta^{\perp}\intersect S_\Co = f^*\Lambda$ and $T_\Co=\delta^{\perp}\intersect T_\En$, with $\tilde h$ the polarization vector (@def:polarization-vector) of [@AEGS25, Def. 2.5, arXiv v2 p. 6].

1. On a Picard-general (@def:picard-general-coble) surface $h$ is nef and big, and $C$ is the only irreducible curve on which it is zero.
2. $\Gamma_{\tilde h} = R_{\gent}$, the restricted stabilizer (@def:group-orbit) of @def:gamma-co-groups(4). Its index in $\Orth(T_\Co)$ is $2^7\cdot17\cdot31 = 67\,456$, and $\bD(T_\Co)/R_{\gent}$ is the normalization of the Heegner divisor $\mch_{-2}/\gent$ of $\fentwo$ (@prop:gamma-co-images(3), @thm:normalization).
3. On a Picard-general surface the degree-$2$ numerical polarizations form $67\,456$ orbits (@def:group-orbit) of $\Aut(S)$.
:::

::: {.proof}

(1) is @lem:coble-k3-negative-curves(3), with the remark that an irreducible curve $G\iscontainedin S$ with $h\cdot G=0$ has $f^*h\cdot f^*G=0$.

(2) The group (@def:group) $\gent$ is the image in $\Orth(T_\En)$ of the isometries of $\lkt$ that commute with $I_\En$ and fix $\tilde h$, and $I_\En$ is $\id$ on $S_\En$ and $-\id$ on $T_\En$ [@AEGS25, Def. 2.3 and Def. 2.6, arXiv v2 pp. 5--6].
Let $\gamma\in\Orth(\lkt)$ preserve $S_\Co$ and fix $\tilde h$.
The orthogonal complement of $\tilde h$ in $S_\Co\cong(\ZZ K_S\perp\Lambda)(2)$ is isometric to $(\generators{-1}\perp\generators{-2}\perp E_8)(2)$, whose only vectors of square $-2$ are $\pm\delta$; so $\gamma(\delta)=\pm\delta$.
The reflection $s_\delta$ preserves $S_\Co$, fixes $\tilde h$ and acts trivially on $T_\Co$, so after composing with it $\gamma(\delta)=\delta$.
Then $\gamma$ preserves $S_\En$ and $T_\En$, commutes (@def:commutative-diagram) with $I_\En$, and its restriction to $T_\En$ is an element of $\gent$ that fixes $\delta$. So $\gamma|_{T_\Co}\in R_{\gent}$.
Conversely an element of $\Stab_{\gent}(\delta)$ is the restriction of an isometry $\gamma$ of $\lkt$ that commutes with $I_\En$ and fixes $\tilde h$; it preserves $T_\Co=\delta^{\perp}\intersect T_\En$, hence $S_\Co$, so its restriction to $T_\Co$ lies in $\Gamma_{\tilde h}$.
The index and the normalization are the cited statements.

(3) is @prop:coble-polarized-moduli(3). Every degree-$2$ numerical polarization $h' = F_1'+F_2'\in\mathcal C_\Lambda$ is nef by (1) and is of type $\tilde h$: the sublattice $\generators{F_1',F_2'}\cong U$ is unimodular, so $\Lambda$ is the orthogonal sum (@def:orthogonal-sum) of it and of an even unimodular negative definite (@def:definiteness) lattice of rank $8$, which is $E_8$, as in the proof of [@AEGS25, Lemma 2.4, arXiv v2 p. 6]. So an isometry $u$ of $\Lambda$ carries $F_i'$ to $F_i$; it preserves $\mathcal C_\Lambda$ because $h',h\in\mathcal C_\Lambda$, and $\id_{\ZZ K_S}\perp u$ extends to an isometry of $\lkt$ that preserves $S_\Co$, because $b$ is surjective.
:::

::: {.remark #rmk:coble-half-pencil title="A half-pencil alone is not a polarization"}

A primitive isotropic class $F\in\Lambda$ in the closure of $\mathcal C_\Lambda$ has an infinite stabilizer in $\Aut(S)$ for $S$ Picard-general: the transvections $E_{F,2a}$ of @def:eichler-siegel, with $a\in\Lambda$ orthogonal to $F$, fix $F$, act trivially on $\Lambda/2\Lambda$, and preserve $\mathcal C_\Lambda$ because they fix the boundary class $F$; so they lie in $\Gamma_2$, and for $a$ not proportional to $F$ they have infinite order.
The stabilizer of a class of positive square is finite (@prop:coble-polarized-moduli(1)). So no nef and big class is determined by the pair $(S,F)$, and the elliptic fibration $\abs{2F}$ needs a further choice before it gives a polarization. A second half-pencil $F'$ with $F\cdot F'=1$ gives the degree-$2$ polarization $F+F'$.
:::

## The two compactifications

::: {.lemma #lem:coble-hyperplane-class-nef title="The hyperplane class is nef on every $S_\Co$-quasipolarized surface"}

Let $\varepsilon_1,\dots,\varepsilon_{10}>0$ with $\sum_i\varepsilon_i^2<\tfrac15$, and $h_\varepsilon\definedas e_0-\sum_i\varepsilon_if^*E_i\in S_\Co\tensor\RR$.
Let $X'$ be a K3 surface and $j\colon S_\Co\to\NS(X')$ a primitive embedding (@def:primitive-embedding) with $j(h_\varepsilon)$ big and nef.
Then $j(e_0)$ is big and nef.
:::

::: {.proof}

Suppose a $(-2)$-curve $D$ has $D\cdot j(e_0)<0$, and let $v=c_0e_0+\sum_ic_if^*E_i$ be the orthogonal projection of $D$ to $j(S_\Co)\tensor\QQ$, written without $j$. Then $D\cdot e_0=2c_0$ and $D\cdot f^*E_i=-2c_i$, so $c_0\le-\tfrac12$.
The orthogonal complement of $j(S_\Co)$ in $\NS(X')$ is negative definite (@def:definiteness), so $v^2\ge D^2=-2$, that is $\sum_ic_i^2\le c_0^2+1\le5c_0^2$.
Since $j(h_\varepsilon)$ is nef, $0\le D\cdot h_\varepsilon = 2c_0+2\sum_i\varepsilon_ic_i$, so $\abs{c_0}\le\sum_i\varepsilon_ic_i\le\bigl(\sum_i\varepsilon_i^2\bigr)^{1/2}\sqrt5\,\abs{c_0}<\abs{c_0}$, which is a contradiction.
So $j(e_0)$ is nonnegative on every $(-2)$-curve, it has square $2$ and $j(e_0)\cdot j(h_\varepsilon)=2>0$, and it is nef and big.
:::

::: {.theorem #thm:coble-plane-model-compactification title="The compactification by the plane model"}

Let $\oF_2^R$ be the KSBA compactification of $F_2$ for the ramification divisor (@thm:degree-two-k3-semifan), and let $Z_P\iscontainedin F_2$ be as in @prop:coble-plane-model-space.

1. For a Picard-general (@def:picard-general-coble) surface, let $X\to\bar X$ be the contraction of the ten curves $f^*E_i$ and $\bar R\iscontainedin\bar X$ the image of $\bar C$. Then $\bar X$ is the double plane branched along $B$, $\bar R$ is the ramification divisor of $\bar X\to\PP^2$, its pullback to $X$ is $\bar C+\sum_if^*E_i\in\abs{3e_0}$, and $(\bar X,\eps\bar R)$ is the pair that $\oF_2^R$ assigns to $(X,e_0)$. It is KSBA-stable, and so is the pair $\bigl(\PP^2,\tfrac{1+\eps}2B\bigr)$.
2. The closure $\bar Z_P$ of the arithmetic locus $Z_P$ in $\oF_2^R$ is a closed subset (@def:closed-subset) of a projective variety (@def:projective-variety) whose points are KSBA-stable pairs. The actual irreducible ten-nodal stable-pair locus is a dense open of this closure; it is the plane-model moduli locus, not all of $Z_P$.
:::

::: {.proof}

(1) The linear system $\abs{e_0}$ gives the double cover of $\PP^2$ branched along $B$, which factors through the contraction of the curves on which $e_0$ is zero. By @lem:coble-k3-negative-curves(1) such a curve is $\bar C$ or $f^*E$, and $e_0\cdot\bar C = H\cdot C = 6$, while $e_0\cdot f^*E = 2H\cdot E$ is zero exactly for the ten curves $E_i$ that $S\to\PP^2$ contracts. The covering involution of the double plane lifts to $\sigma$, whose fixed curve is $\bar C$, so the ramification divisor is the image of $\bar C$.
From $C = 6H-2\sum_iE_i$ one gets $3e_0 = f^*(\tfrac12C+\sum_iE_i) = \bar C+\sum_if^*E_i$.
The divisor on $(X,e_0)$ is the pullback of the ramification locus [@AE23, Ex. 9.20, arXiv v3 p. 33; @AET23, Thm. 1.2 and the paragraph before it, arXiv v3 p. 3].
A K3 surface with ADE singularities and an effective ample divisor gives a stable pair [@AEH24, §3A, arXiv v2 p. 7], and $(X,\eps R)$ is stable exactly when the branch pair is (@ex:degree-two-k3-branch-pair).

(2) $\oF_2^R$ is projective and its points are stable pairs [@AE23, Thm. 6.13, arXiv v3 p. 17], and it contains $F_2$ as an open subset because the ramification divisor is recognizable [@AE23, Prop. 6.12 and Ex. 9.20, arXiv v3 pp. 17, 33]. So $Z_P=\bar Z_P\intersect F_2$ is open in $\bar Z_P$. The actual nodal-sextic locus in the normalization of $Z_P$ is the open of [@YZZ25, Theorem 3.4 and Remark 3.10]; it is dense. Over a point represented by an irreducible ten-nodal double plane, the perpendicular root lattice to its hyperplane class in its Picard lattice is exactly the lattice generated by the ten exceptional $A_1$-roots, by the same source theorem. Thus any preimage in this normalization has the same invariant lattice, namely the primitive closure of the hyperplane class and these ten roots; the finite map of @prop:coble-plane-model-space(2) has only one preimage there. The image of the complement of the actual nodal locus is closed by finiteness and disjoint from the nodal locus, so the nodal locus is open in $Z_P$ and hence in $\bar Z_P$. Its closure equals $\bar Z_P$ by density. This is the stable-pair closure of the actual nodal locus.
:::

::: {.remark #rmk:coble-plane-model-semitoroidal title="The published restriction statement, with its hypotheses checked"}

[@AE23, Prop. 9.4, arXiv v3 p. 30] reads: for primitive hyperbolic sublattices $M\iscontainedin M'\iscontainedin\lkt$ and $L\in M$, if $R\in\abs L$ is recognizable for the stack of $M$-quasipolarized surfaces, then its restriction to the stack of $M'$-quasipolarized surfaces is recognizable, and the semifan for $M'$ is the restriction of the semifan for $M$ to the subspaces $\delta^{\perp}_{M'^{\perp}}/\delta$.
With [@AE23, Thm. 9.1, arXiv v3 p. 29] it gives a semitoroidal normalization.
For the plane model the hypotheses are these.

- $M=\ZZ e_0$ and $M'=S_\Co$ are primitive hyperbolic sublattices of $\lkt$, of ranks $1$ and $11$, and $L=3e_0\in M$.
- $R\in\abs{3e_0}$ is recognizable for $M$ [@AE23, Ex. 9.20, arXiv v3 p. 33], with semifan the one of [@AET23, Thm. 1.2, arXiv v3 p. 3] (@thm:degree-two-k3-semifan).
- The stack of $M'$-quasipolarized surfaces depends on a very irrational vector of $M'\tensor\RR$ [@AE23, Def. 2.6, arXiv v3 p. 5], and the map to the stack for $M$ needs $j(e_0)$ to be big and nef. For the vector $h_\varepsilon$ of @lem:coble-hyperplane-class-nef, with very irrational coordinates, it is.

The conclusion is a statement about $F_{S_\Co}=\bD(T_\Co)/\ker\rho$, the space of surfaces with the ten curves ordered, and not about $\bD(T_\Co)/\Gamma_P$: the map from $F_{S_\Co}$ to the pairs forgets the order, so it has degree $10!$ onto $Z_P$ and is not the embedding that [@AE23, Rem. 6.10 and Prop. 6.12, arXiv v3 p. 17] suppose. So [@AE23, Thm. 9.1] is to be read for the group $\Gamma_P$: the normalization of $\bar Z_P$ is the semitoroidal compactification of $\bD(T_\Co)/\Gamma_P$ for the restricted semifan, which is $\Gamma_P$-invariant because the semifan of $F_2$ is invariant under the group of $F_2$.
The proof in [@AE23] of the restriction statement is two sentences and rests on "the functoriality of the stable pair and semitoroidal constructions under restriction to Noether--Lefschetz subdomains"; the same step is used for the Enriques locus in the proof of [@AEGS25, Thm. 5.9, arXiv v2 p. 31], for a group that is also a stabilizer and not a pointwise stabilizer of $M'$.
The normalized-closure assertion is proved below in @thm:coble-semitoroidal-normalized-closure and applied in @cor:coble-polarized-semitoroidal-closures. This supplies the geometric normalization part of @prob:restricted-semifan without assuming the general combinatorial constancy statement for the Coble stable-pair family.

A second published statement applies to the divisor of (1): for a K3 surface with a nonsymplectic group action, a combination of fixed curves and of $(-2)$-curves of the generic Picard lattice that is big and nef is said to be recognizable "with the same proof" [@AEH24, §5B, arXiv v2 p. 17]. The divisor $\bar C+\sum_if^*E_i$ is such a combination. The ten curves are not preserved by the monodromy of $\bD(T_\Co)/\Orth(T_\Co)$, so the statement is again one about a cover.
:::

::: {.theorem #thm:coble-degree-two-compactification title="The compactification by the degree-$2$ polarization"}

Let $\overline{\fentwo}$ be the KSBA compactification (@def:ksba-compactification) of [@AEGS25, Def. 2.10, arXiv v2 p. 8], let $\overline{\fentwo}^{\mcf}$ be the semitoroidal compactification (@def:semitoroidal-compactification) that is its normalization [@AEGS25, Thm. 5.9, arXiv v2 p. 31], and let $\Delta_2\definedas\mch_{-2}/\gent\iscontainedin\fentwo$ be the Coble divisor.

1. For an unnodal (@def:nodal-enriques-surface) surface $S$ with a degree-$2$ polarization $h$, the pair $\bigl(S,\tfrac12C+\eps W\bigr)$ of @thm:coble-pair-ksba is KSBA-stable, where $W$ is the fixed curve of the deck transformation of the map given by $\abs{2h}$. A Picard-general (@def:picard-general-coble) surface is unnodal (@lem:coble-k3-negative-curves(4)).
2. The image $\bar\Delta$ of the closure $W_\Delta$ of $\Delta_2$ in $\overline{\fentwo}^{\mcf}$ is a closed subset (@def:closed-subset) of the projective variety (@def:projective-variety) $\overline{\fentwo}$, whose points are KSBA-stable pairs (@def:ksba-compactification).
3. The normalization of $W_\Delta$ is a normal compactification of $\bD(T_\Co)/R_{\gent}$, and it maps finitely onto $\bar\Delta$. This map is birational exactly when the map $\fentwo\to\overline{\fentwo}$ is generically injective (@def:injective-map) on $\Delta_2$.
:::

::: {.proof}

(1) is @thm:coble-pair-ksba.
(2) The normalization map is finite, so the image of the closed set (@def:closed-subset) $W_\Delta$ is closed, and it is the closure of the image of $\Delta_2$.
(3) $\overline{\fentwo}^{\mcf}$ contains $\fentwo$ as an open subset, so $\Delta_2$ is open in $W_\Delta$, and the normalization of $W_\Delta$ contains the normalization of $\Delta_2$ as an open dense subset; the latter is $\bD(T_\Co)/R_{\gent}$ by @thm:normalization. The map to $\bar\Delta$ is the composite of two finite maps, and a finite surjective map of irreducible varieties is birational exactly when it is generically injective.
:::

::: {.proposition #prop:coble-nodal-ksba-specialization title="The stable pair at the general Coble period"}

At a Picard-general point of $\Delta_2$ in the non-unigonal degree-$2$ model, write $S$ for the smooth Coble surface, $C$ for its anti-bicanonical curve, and $W$ for the divisorial fixed locus of the degree-$2$ deck transformation. Let $\mu\colon S\to Z$ contract $C$, and let $\bar W=\mu_*W$. For the rational coefficient $0<\eps\ll1$ of [@AEGS25, Def. 2.10], the pair assigned to this period by the normalization map $\overline{\fentwo}^{\mcf}\to\overline{\fentwo}$ is $(Z,\eps\bar W)$.

:::

::: {.proof}

**The parameter and its smoothing.** Use the non-unigonal diagram [@AEGS25, §2.1, pp. 584--585] with $Y=\PP^1\times\PP^1$, $\tau(x,y)=(-x,-y)$, and $D=Y/\tau$. The discriminant is the locus with a node fixed by the lifted Enriques involution [@AEGS25, Def. 2.7 and the discussion following it, p. 587]; the unigonal locus is a distinct Heegner divisor there. At the Picard-general Coble period the orthogonal complement of $\tilde h$ in $S_\Co$ is $(\generators{-1}\perp\generators{-2}\perp E_8)(2)$, with just the two opposite roots $\pm\delta$ (@prop:coble-degree-two-space). Thus the degree-four K3 model has exactly the one contracted $(-2)$-curve, and in the non-unigonal model its double-cover branch divisor has precisely an ordinary node at one fixed point of $\tau$ and no other singularities. This is the degree-two Coble model of [@DK13, §8, p. 522]. In particular we are working on a dense locus of the Coble divisor, not on a family of higher-codimension degenerations.

Take the invariant branch section $f_0\in H^0(Y,\OO_Y(4,4))^\tau$ of this model, with $f_0(p)=0$ at that fixed point. Choose an invariant section $g$ nonzero at $p$ and a pencil $f_t=f_0+tg$ whose general member is smooth and misses all four fixed points. Such a pencil exists: the four corner monomials span the values at the four fixed points and generate the line bundle everywhere, so the invariant linear system is base-point-free and Bertini applies. After shrinking the base curve $A$ about $0$, the only singular branch fibre is the central one. Let $\pi\colon\mathcal X\to Y\times A$ be the finite flat double cover given in the total space of $\OO_Y(2,2)$ by $z^2=f_t$. Let $\mathcal R=(z=0)$ and let $\iota$ be the lift of $\tau$ acting as minus the natural linearization on the covering coordinate. Its fixed locus consists of the central point over $p$: the natural linearization of $\OO_Y(2,2)$ has eigenvalue $+1$ at each fixed point of $\tau$. Put $q\colon\mathcal X\to\mathcal Z=\mathcal X/\iota$, and let $\mathcal W=\mathcal R/\iota\subset\mathcal Z$. The quotient is projective and flat over $A$; invariants are a direct summand over the characteristic-zero base, and taking them commutes with base change. The branch divisor and hence $\mathcal R$ are flat over $A$, and exactness of invariants gives the flat closed divisor $\mathcal W$ with the stated fibres. Away from the central fixed point $q$ is étale of degree two. The generic fibre $(\mathcal Z_t,\eps\mathcal W_t)$ is precisely the pair in [@AEGS25, §2.1, Def. 2.10].

**Stability, including the singular point.** The double-cover canonical bundle formula gives $K_{\mathcal X_t}\sim0$ and $\mathcal R_t\sim\pi_t^*\OO_Y(2,2)$, which is ample. The surfaces $\mathcal X_t$ are normal, and at the central $A_1$ point the pair is analytically $(\{xy=z^2\},\eps(z=0))$. The finite cover $(u,v)\mapsto(u^2,v^2,uv)$ is étale in codimension one and pulls the boundary back to the two coordinate axes, each with coefficient $\eps$. That pair on $\AA^2$ is log canonical for $0<\eps\le1$. For a finite morphism in characteristic zero with $K_{X'}+B'=\nu^*(K_X+B)$, log canonicity is equivalent upstairs and downstairs [@KM98, Prop. 5.20]. Applying this first to the $A_1$ chart and then to $q_t$ proves log canonicity on $\mathcal Z_t$. The latter equality of log canonical divisors holds because the quotient is étale in codimension one, and the divisors are rational Cartier: sufficiently divisible powers of the naturally linearized $\omega_{\mathcal X/A}$ and $\OO_{\mathcal X}(\mathcal R)$ descend to the quotient (the square of a linearized line bundle has trivial stabilizer actions for this order-two group). Thus $q_t^*(K_{\mathcal Z_t}+\eps\mathcal W_t)\sim_\QQ\eps\mathcal R_t$ is ample; finite surjective pullback detects ampleness. Every fibre is normal, so log canonicity gives semi-log canonicity.

For the family condition, for each $m\in\ZZ$ and integer $k$ the sheaf
$$
\bigl(q_*(\omega_{\mathcal X/A}^{\otimes m}(k\mathcal R))\bigr)^\iota
$$
is flat over $A$ and commutes with base change, since the relative dualizing sheaf of the double cover is invertible and compatible with base change, the morphism $q$ is finite, and the invariant projector is $(1+\iota)/2$. On every fibre it is $S_2$: the source is a Cohen--Macaulay hypersurface, an invertible sheaf has depth two at its closed points, and depth at a closed point of the finite target is computed by local cohomology supported on its finite inverse image. Taking a direct summand preserves this depth bound. On the complement of the fixed point it is the usual descended log pluricanonical sheaf. Fibrewise $S_2$ extension across the codimension-two exceptional set therefore identifies these sheaves with the relative reflexive log pluricanonical sheaves, also after base change: the base-changed modules are flat with $S_2$ fibres and hence have relative depth at least two along that set. Taking $k=\lfloor m\eps\rfloor$ gives the base-change condition for the stable pair family; sufficiently divisible $m$ give an invertible relatively ample sheaf. This verifies the family condition, not just the numerical stability of individual fibres.

**The point of the period quotient.** The central K3 surface has an $A_1$ singularity and the lifted involution fixes its node; by @prop:coble-quarter-singularity the central quotient is $Z$ and its minimal resolution is $S$. The strict transform of $\mathcal W_0$ on $S$ is $W$: off the contracted curve both are the divisorial ramification of the map to $D$, and the strict transform is determined there. The periods of the smooth members specialize to the central discriminant period: after the quadratic base change of the $A_1$ smoothing, simultaneous resolution gives a smooth K3 family, with the polarization pulled back from $Y$ and with the vanishing root $\delta$ algebraic at the central period. The polarized period quotient in [@AEGS25, Defs. 2.5--2.7] identifies this limit with the degree-$2$ Coble point. Equivalently, the two rulings on $Y$ give the two half-pencil classes on the quotient resolution: each pullback of a ruling has square zero, and their intersection upstairs is two, so their descended classes have intersection one. The line bundles descend on the central quotient by choosing the sign of each linearization to be trivial at its only fixed point; pulling back to $S$ gives $F_1,F_2$ perpendicular to $C$. Their sum is $h$ and its pullback to the resolved K3 is the class $\tilde h$ of Def. 2.5. In particular the pencil realizes the stated polarization, not merely an unpolarized Coble period.

The stable pair family gives a classifying map to the proper separated KSBA space. By [@AEGS25, Thm. 5.9] the normalization map agrees on the smooth Enriques locus with this classifying map, and two maps agreeing on the punctured curve agree at the central point by separatedness. The pair at that point is consequently $(Z,\eps\bar W)$. This is distinct from the pair on the smooth resolution in @thm:coble-pair-ksba.

:::

::: {.proposition #prop:coble-two-pair-log-volumes title="Log divisors and volumes of the two degree-two Coble pairs"}

In the setting of @prop:coble-nodal-ksba-specialization, use the same sufficiently small positive rational $\eps$ for the stable resolved pair $(S,\frac12C+\eps W)$ and the contracted stable pair $(Z,\eps\bar W)$. Then
$$
\mu^*(K_Z+\eps\bar W)=K_S+\frac{1+\eps}{2}C+\eps W,
$$
whereas $K_S+\frac12C+\eps W\sim_\QQ\eps W$. Their log canonical volumes are respectively $8\eps^2$ for the contracted pair and $7\eps^2$ for the resolved pair.
:::

::: {.proof}

By @prop:coble-pair-class, $C^2=-4$, $W^2=7$ and $W\cdot C=2$. The relation $C\sim-2K_S$ gives $K_S\cdot C=2$. Both $\mu^*\bar W-W$ and $\mu^*K_Z-K_S$ are rational multiples of $C$. Intersection with $C$, using the projection formula, gives coefficient $1/2$ in each case. This proves the log-divisor formula. The log divisors are ample on their respective stable surfaces, and the square of a rational Cartier divisor is preserved by birational pullback. The two volumes are therefore
$$
\eps^2(W+C/2)^2=\eps^2(7+2-1)=8\eps^2,\qquad \eps^2 W^2=7\eps^2.
$$
:::

::: {.theorem #thm:coble-two-pair-arcwise-models title="The two stable reductions on one trait"}
Fix $\eps$ as in @prop:coble-two-pair-log-volumes. Let $U$ be the common dense locus of numerical degree-two Coble data on which both stable-pair constructions above are defined. Let $Y_{\mathrm{res}}$ and $Y_{\mathrm{con}}$ be the normalizations of the respective reduced coarse KSBA closures of $(S,\frac12C+\eps W)$ and $(Z,\eps\bar W)$, in their own stable-pair moduli spaces, in particular with their different log volumes. Over $U$, contraction and minimal resolution identify the general isomorphism classes, recovering $h$ from $W\sim K_S+2h$ as in @cor:coble-degree-two-ksba-normalization.

Put $c_0=1/2$ and $c_1=(1+\eps)/2$. Let $(T,0)$ be a trait over $\CC$ whose generic point lies in $U$. After one common finite base extension, choose the stable reduction $f_0:(X_0,\Delta_0)\to T$ of $(S,c_0C+\eps W)$, and the stable reduction $f_1:(X_1,\Delta_1)\to T$ of the canonical model of $(S,c_1C+\eps W)$. Thus the generic family of $f_1$ is $(Z,\eps\bar W)$; the first marked divisor is zero, since $K_S+c_1C+\eps W$ is big and nef but not ample. Write $F_i$ for the reduced special fibre of $X_i$.

There is a regular projective common log resolution $M\to T$ with birational morphisms $p_i:M\to X_i$ such that, for each $i$,
$$X_i\simeq\operatorname{Proj}_T\bigoplus_m f_{M*}\OO_M(mD_i),$$
where, in the same divisible Veronese indexing,
$$D_i=K_{M/T}+V+H+c_iC_M+\eps W_M.$$
Here $V$ is the reduced special fibre, $H$ is the **reduced sum of all** horizontal primes exceptional over $S_\eta$, and $C_M,W_M$ are the closures of the generic divisors. The output and its divisor are independent of the common log resolution and of the generic modification. In the second model the first marked divisor is zero, so it is the contracted stable reduction.

If $V_j$ maps birationally onto a component $F_{ij}$ of $F_i$, write $g:V_j\to B_{ij}$ for the induced map to its normalization, $G_{ij}$ for its reduced preimage of the conductor, and $\Delta_{ij}^{\nu}$ for the pulled-back stable boundary. Thus $K_{B_{ij}}+G_{ij}+\Delta_{ij}^{\nu}$ is the different of $(X_i,\Delta_i+F_i)$ along $F_{ij}$; the total space $X_i$ is normal, so no total-space double locus contributes along $F_{ij}$. Write $\Phi=f_M^*(0)=\sum_km_kV_k$ for the full special fibre. Then $m_j=1$, and the exact normalization-conductor comparison is
$$K_{V_j}+\sum_{k\ne j}V_k|_{V_j}+H|_{V_j}+c_iC_M|_{V_j}+\eps W_M|_{V_j}
\sim_{\QQ}g^*(K_{B_{ij}}+G_{ij}+\Delta_{ij}^{\nu})+E_i|_{V_j},$$
with $E_i|_{V_j}\ge0$. The actual normalized component types and conductor gluing are not inferred from this numerical formula alone.
:::

::: {.proof}
Flatness and the reduced $S_2$ fibres make the total spaces normal. Indeed, the total space satisfies $S_2$: over the special point flatness adds the uniformizer to a regular sequence, while the generic surface is already normal. At a codimension-one point of $X_i$ over $0$, the total local ring is one-dimensional and the uniformizer generates its maximal ideal because the quotient by it is the reduced local ring of the special fibre. At a codimension-one point over the generic point, normality of the generic surface gives regularity. Serre's criterion applies. Consequently $(X_i,\Delta_i+F_i)$ is log canonical by the stable-family condition, equivalently inversion of adjunction over the trait.

A common regular log resolution exists with all the stated supports in simple normal crossings. Put $L_i=K_{X_i/T}+\Delta_i+F_i$. Write $E_i=D_i-p_i^*L_i$. At a prime divisor not exceptional for $p_i$, the two local rings at its generic point are the same discrete valuation ring, so the coefficient in $E_i$ vanishes. At a vertical exceptional prime it is discrepancy plus one, hence nonnegative by log canonicity, even if the full special fibre pulls back with multiplicity greater than one. For $P\subseteq H$, restrict to the generic fibre: the discrepancy-plus-one coefficient is again nonnegative for either endpoint. The remaining possibility is $P=C_M$. At $i=1$, @prop:coble-two-pair-log-volumes gives the exact coefficient zero there; at $i=0$, $C_M$ is not exceptional. These cases cover every prime, so $E_i$ is effective and $p_i$-exceptional.

For every sufficiently divisible $m$, normality gives $(p_i)_*\OO_M(mE_i)=\OO_{X_i}$: a pullback with a pole along a prime divisor of $X_i$ cannot have that pole cancelled by the exceptional divisor $mE_i$. Thus
$$ (p_i)_*\OO_M(mD_i)=\OO_{X_i}(mL_i).$$
After applying $f_{i*}$, the equalities are exactly the section rings in the statement. Relative ampleness of $K_{X_i/T}+\Delta_i$ recovers $X_i$ as their relative Proj after the same Veronese reindexing; finite generation follows because the target is already a stable reduction. Since $F_i=f_i^*(0)$, the twist by the pulled-back special fibre does not alter relative Proj. For independence on a fixed arc, dominate two common models by $q:N\to M$. The same four-case calculation gives $D_{N,i}=q^*D_{M,i}+E$ with $E\ge0$ exceptional, and normality gives $q_*\OO_N(mE)=\OO_M$. Common domination makes the resulting section-ring identifications transitive. This proves independence for the fixed arc and its fixed stable reductions, not a comparison between different arcs.

Since $p_i^*F_i=\Phi$ is the full special fibre and $F_i$ is reduced, the component $V_j$ dominating a component of $F_i$ has $m_j=1$; no multiplicity is claimed for other components. By absolute adjunction and $K_{M/T}=K_M-\Phi$,
$$
(K_{M/T}+V)|_{V_j}
= K_{V_j}+(V-V_j)|_{V_j}-\Phi|_{V_j}
\sim_{\QQ} K_{V_j}+\sum_{k\ne j}V_k|_{V_j},
$$
because $\Phi|_{V_j}$ is the pullback of a point divisor on $T$ and hence trivial in divisor class, whatever the $m_k$ are. On the other hand, normalization adjunction for the special slc component gives $(K_{X_i/T}+\Delta_i+F_i)|_{F_{ij}}$ as $K_{B_{ij}}+G_{ij}+\Delta_{ij}^{\nu}$. Restricting $D_i=p_i^*L_i+E_i$ therefore gives the displayed formula. No restriction of $E_i$ contains $V_j$, so it is effective. The pullback of each special fibre is trivial in divisor class. This is a formula on each surviving component; it neither computes the singularities lost by the other components nor identifies an actual gluing involution. In particular, multiplicity in $V$ itself is not what makes the left side zero.
:::

::: {.theorem #thm:coble-weighted-model-over-graph title="The normal coarse closure over the normalized graph"}
Keep $U$, $Y_{\mathrm{res}}$ and $Y_{\mathrm{con}}$ as in @thm:coble-two-pair-arcwise-models, and let $G$ be the reduced closure of the graph over $U$ in $Y_{\mathrm{res}}\times Y_{\mathrm{con}}$, with normalization $\nu:G^{\nu}\to G$. Choose a rational $\eps'$ with $\eps<\eps'\le1/2$, and put $a=(c_1,\eps')$, $b_i=(c_i,\eps)$. After shrinking the dense locus to the log-terminal simple-normal-crossing pairs, there are a proper normal variety $Y_a$ and proper birational morphisms
$$\phi_0:Y_a\longrightarrow Y_{\mathrm{res}},\qquad
\phi_1:Y_a\longrightarrow Y_{\mathrm{con}}.$$
Their product lifts uniquely to a proper birational surjection $q:Y_a\to G^{\nu}$ with $\phi_i=\pi_i\circ q$, where $\pi_i:G^{\nu}\to Y_i$ are the two graph projections. Neither $\phi_i$ nor $q$ is asserted to be finite.
:::

::: {.proof}
The affine formula
$$K_S+c_1C+\eps'W=\mu^*(K_Z+\eps\bar W)+(\eps'-\eps)W$$
shows that the $a$-pair is stable: the pullback is big and nef and the added divisor is ample. After shrinking to transverse simple-normal-crossing boundaries, the boundary coefficients are less than one, so the pair is log terminal. At $b_0$ the original resolved pair is ample; at $b_1$ the identity of @prop:coble-two-pair-log-volumes makes it big and nef, with canonical model $(Z,\eps\bar W)$. The first divisor in this canonical model is zero. This is compatible with the marked-family definition: coefficient $c_1$ stays positive while the zero divisor occupies the first label. Every prime divisor in a marked family must dominate the base, so that label stays empty on the irreducible contracted closure.

Apply the normalized wall-crossing construction of Ascher--Bejleri--Inchiostro--Patakfalvi, *Wall crossing for moduli of stable log pairs* (2023), to a quasicompact locally closed log-terminal $a$-stable substack having the generic locus as a dense open. Definitions 1.3 and 1.6 formalize the three normalized closures, and Definition 7.3 applied independently to $a\mapsto b_0$ and $a\mapsto b_1$ supplies two reductions. Theorem 1.8 gives the marked normalized families and Theorem 1.9 the quasi-finite normalized $\beta$-steps. Compatibility off a straight line of weights is not asserted. Tame finite group quotients make the coarse space of a normal stack normal; normalizing a reduced proper stack then has the corresponding normalization on coarse spaces.

ABIP Definitions 2.7, 2.11, and 2.12 provide the relative-divisor and marked-family conditions; Remarks 2.8--2.9 and the paragraph following Remark 2.9 give the generic Cartier condition and the divisorial pullback operation with a common denominator. The forgetful map has finite geometric fibres: the labels' supports lie inside a fixed weighted sum and their positive weights bound the finitely many nonnegative integral multiplicities at each prime. Over a normal trait, extend a generic marking by divisorial closure, with no added vertical divisors. Its new supports stay inside those of the slc stable boundary, so Kollár's Mumford condition in *Families of varieties of general type*, Temporary Definition 4.2.4, is inherited: an slc pair is smooth at the generic support points. Flatness of the horizontal closure follows from the absence of base-parameter torsion; its support has pure one-dimensional fibres by the principal ideal theorem, and properness gives nonempty specialization of every horizontal component. This support statement does not assert that the scheme fibre has no embedded points. At each such generic support point the morphism is smooth; after localizing to that smooth locus, Kollár's Theorem 4.4 gives the required relative Cartier property there, rather than asserting Cartierness globally. With those four conditions, ABIP's cited pullback operation applies to every further base change and two closures with a common generic marking coincide. Hence the valuative criterion gives properness.

The refined point is that the set-theoretic map $\varphi_t$ in ABIP Definition 1.6 takes a marked generic object to the canonical model of its prescribed marked divisors. The labels on each reduction's source-normalized family are therefore exactly those prescribed by the source family on its dense open, not arbitrary alternate decompositions of the underlying effective rational divisor. On this dense open, forgetting labels is the identity on each of the two original manuscript closures. Consequently the restriction to the normalized image closure is proper and birational, and is a finite birational isomorphism of the normal coarse closures, without any claim that a differently assembled marking is unique at every boundary point.

On the generic locus the reduction at $b_0$ leaves both $S,C,W$ unchanged. At $b_1$, minimal resolution of the unique cyclic quotient singularity of type $\frac14(1,1)$ recovers $S,C$ and the strict transform of $W$, and $W\sim K_S+2h$ recovers $h$ as in @cor:coble-degree-two-ksba-normalization. Hence the reductions are generically one-to-one on coarse points and birational, independently of Corollary 7.10, whose generic-stability hypothesis is not used here. The generic identifications of the graph show that the product lands in $G$; density and properness give surjectivity there, and normality gives the unique lift $q$ to $G^{\nu}$.
:::

::: {.proposition #prop:coble-normalized-graph-fibre-criterion title="Fibre criterion for the normalized graph"}
Use the notation of @thm:coble-weighted-model-over-graph. For $e\in\{0,1\}$, the following are equivalent.

1. $\pi_e$ is an isomorphism.
2. $\pi_e$ has finite fibres.
3. $\phi_{1-e}$ is constant on every fibre of $\phi_e$.
4. There is a morphism $\psi:Y_e\to Y_{1-e}$ with $\phi_{1-e}=\psi\circ\phi_e$.

Nonfiniteness of $\pi_e$ is therefore equivalent to the existence of an integral projective curve $L\subset Y_a$ for which $\phi_e(L)$ is a point but $\phi_{1-e}(L)$ is a curve. A curve contracted by both reductions is inconclusive, because it disappears in $q$. In particular, the fibres of $\phi_0,\phi_1$ are **not** equivalent to the graph fibres $\pi_0,\pi_1$.
:::

::: {.proof}
Fix $e=0$; reversing the indices proves the other case. Surjectivity of $q$ gives $q(\phi_0^{-1}(y))=\pi_0^{-1}(y)$ for every $y\in Y_0$. Properness makes a quasi-finite $\pi_0$ finite, and normality of $Y_0$ then makes a finite birational map an isomorphism. If it is an isomorphism, $\psi=\pi_1\circ\pi_0^{-1}$ supplies the last property, which plainly makes $\phi_1$ constant on every fibre of $\phi_0$.

Conversely suppose $\phi_1$ is constant on every such fibre. Zariski's main theorem makes the fibre $F=\phi_0^{-1}(y)$ connected. It therefore maps to one point of $G$, and finiteness of $\nu$ makes $q(F)$ a point because $q(F)$ is also connected. If constancy fails on some fibre, choose a curve $L$ there on which $\phi_1$ is nonconstant; then $q(L)$ is a curve over $y$. This proves the displayed equivalences and the curve criterion. It does not identify a fibre of $\phi_0$ with a fibre of $\pi_0$: curves killed by $\phi_1$ as well can remain visible in the former and disappear in $q$.
:::

::: {.proposition #prop:cusp2-two-a7-cover-model title="Conditional two-$A_7$ normal form at the primed cusp-two wall"}
On a trait whose primed central model has the cusp-two Type III $A_{15}$ configuration, suppose that the two normalized stable cover components have a common minimal resolution $\pi_i:\widetilde V\to V_i$ on which the prescribed roots are represented by effective irreducible $(-2)$-curves **disjoint from the conductor**. Write $L_0,L_1$ for the ample stable log polarizations divided by the common positive coefficient $\eps$, and suppose that $A=\pi_1^*L_1$ is orthogonal to the whole chain, which $\pi_1$ contracts. Also assume that the exceptional correction for the $c_0$ coefficient is supported in that chain. Then the contraction on this fixed common resolution is forced as follows: two outer $A_7$ chains contract, and the middle curve survives with square $-1/4$. Its contraction recovers the $c_1$ component. The conductor boundary and its gluing are unchanged by these contractions.

Explicitly, let $\psi:X\to S$ be the generic K3 double cover, $E$ the reduced inverse image of $C$, and $R_0=\psi^*W$. Put $A=R_0+E$. Then the two cover divisors are $K_X+\eps(A-E)$ at $c_0$ and $K_X+\eps A$ at $c_1$. On the ordered chain $E_1,\ldots,E_{15}$ with $E=E_8$,
$$
(A-E)\cdot E_i=(0,0,0,0,0,0,-1,2,-1,0,0,0,0,0,0),
$$
so $A-E$ is **not** nef on the unchanged smooth chain: in particular, the outer neighbouring curves have negative degree, although their sum with the middle curve and the affine null vector have degree zero. Thus $A-E$ cannot be used with the big-and-nef section-ring argument of the unmodified cusp-$245$ half-divisor model. Two outer contractions are mandatory, not merely one.

Write $\pi_0^*L_0=A-E-F$ for the polarization of the normalized $c_0$ candidate, with $F\ge0$ chain-supported. Contracted chain curves have intersection zero, while every uncontracted chain curve has positive intersection. There is exactly one such effective $F$, namely
$F_8=0,\qquad F_i=\frac{\min(i,16-i)}8\qquad(i\ne8).$
Consequently, with $\widetilde E=E+F=\pi_0^*\bar E$ and $P=A-\widetilde E$, one has
$\bar E^2=\widetilde E^2=-\frac14,\qquad
P\cdot\widetilde E=\frac14,\qquad P^2=A^2-\frac14,\qquad A\cdot\widetilde E=0.$
These are intersection numbers on $\widetilde V$, equivalently the rational intersection numbers on $V_0$ computed by pullback.
This fixes the normalized component and the special curve, but not a direct involution, a quotient involution, or section-ring base change over a trait. Existence of the assumed minimal resolution with the prescribed effective root curves is not asserted here.
:::

::: {.proof}
The pullback identities on the double cover follow from $K_X=\psi^*K_S+E$ and $\psi^*C=2E$. By hypothesis, $A$ is the pullback of the rescaled stable ample class $L_1$ after the $c_1$ contraction, so it is orthogonal to every chain curve, while $E_i^2=-2$. Crepancy gives $K_{\widetilde V}\cdot E_i=0$, and $K_{\widetilde V}+\widetilde D\sim0$ on the anticanonical pair gives $\widetilde D\cdot E_i=0$. The omitted interior hypothesis is essential here: it says that **no chain curve is a component of $\widetilde D$**, not merely that their intersections vanish. Effective-curve intersections can cancel even when a curve belongs to the support of $\widetilde D$. Only under that explicit disjointness premise are the displayed intersections and conductor-gluing invariance assertions valid.

Let $Q$ be the negative Cartan matrix of the $A_{15}$ chain, put $M=-Q$, and let $e_8$ denote its eighth coordinate vector. Thus $M$ is positive definite. Write $f=(F_i)$ and $r=-Qe_8$. The intersections of $P=A-E-F$ with the chain form the vector
$
p=r-Qf=r+Mf.
$
Effectivity of the exceptional correction, nefness of the pullback, and its vanishing on the support of that correction give
$
f\ge0,\qquad p\ge0,\qquad f^Tp=0.
$
Every chain curve that is not contracted has strictly positive degree, because $L_0$ is ample.

The coefficients displayed in the statement satisfy these conditions: taking $F_0=F_{16}=0$, the consecutive second-difference equations give $p_i=0$ for $i\ne8$ and $p_8=1/4$. They are the unique solution. Indeed, if $g\ge0$ and $q=r+Mg\ge0$ are another solution with $g^Tq=0$, then
$
(f-g)^TM(f-g)
 =(f-g)^T(p-q)
 =-f^Tq-g^Tp\le0.
$
Positive definiteness forces $f=g$. Since $p$ vanishes exactly on the two outer chains and is positive at the middle curve, ampleness identifies exactly those outer chains as the exceptional set of $\pi_0$.

The divisor $E+F$ has degree zero on both contracted chains and pushes forward to the middle curve $\bar E$, so it is its rational pullback. Directly,
$
E\cdot F=\frac74,\qquad F^2=-\frac74,\qquad
(E+F)^2=-2+2\frac74-\frac74=-\frac14.
$
Orthogonality of $A$ gives all the remaining displayed intersection identities. Contracting $\bar E$ then contracts the entire $A_{15}$ chain and recovers the prescribed $c_1$ contraction. Because the chain is disjoint from the conductor, both contractions are isomorphisms near the conductor and preserve its marked gluing. This proves the conditional normal form without relying on an enumeration; the exhaustive calculation in `computations/reports/coble_650-cusp2-two-a7.py` records the same solution.

The separate cusp-$245$ Type II component at the null point is not supplied by this primed $A_{15}$ Type III model. Any coarse-closure fibre comparison still needs the actual traits, regular direct action and its quotients, the conductor pushout, and traitwise base change of section rings. The whole $A_7$ chain's zero numerical degree does not supply that input.
:::


::: {.remark #rmk:cusp2-two-a7-action-obstruction title="The root action does not preserve the two-$A_7$ contraction"}
Even under the common-resolution and effective-root hypotheses of @prop:cusp2-two-a7-cover-model, that numerical candidate is not a component-preserving equivariant model for the prescribed root action. Reflection in the middle root sends the outer class $E_7$ to $E_7+E_8$. Its image modulo the span of the discarded side chains is the nonzero class of $\bar E$. The standard prescribed composite sends the same outer class to $-(E_8+E_9)$, whose image is likewise nonzero. Under the alternative sign convention it would negate the retained effective $\bar E$, impossible against its positive polarization degree. Thus the contraction kernel is not preserved.

Consequently any actual model with a regular prescribed involution must either permute components or contain additional effective components receiving those classes, followed by its direct quotient and conductor pushout. This is an obstruction to reusing the numerical two-$A_7$ formula as a direct group-action theorem, not an assertion that no other modified central model exists and not a global graph-fibre conclusion. The exact check is `computations/reports/coble_650-root-mmp.py`, whose output is byte-identical to `coble_650-root-mmp-run.txt`.
:::

::: {.proposition #prop:coble-reduced-curve-gluing-rigidity title="Finite reduced-curve gluing over fixed normalized components"}
Fix the normalized polarized components of an slc stable surface pair, including their ample boundaries, differents, marked conductor curves and incidence graph. Assume that all identification gluings take place on reduced conductor curves with marked point data, not on arbitrary nonreduced gluing schemes. Then there are only finitely many stable pairs obtainable from these data. There are also only finitely many prescribed boundary-preserving involutions on each fixed normalized component. In particular, a positive-dimensional normalized-graph fibre on this locus cannot come solely from continuous conductor self-gluing or from varying a prescribed involution; it must come from genuinely varying normalized polarized component data.
:::

::: {.proof}
Start with one marked normal conductor curve $(\Gamma,D)$. Ampleness and adjunction give positive degree of $K_\Gamma+D$, with coefficients at most one. If $\Gamma$ has genus at least two, its automorphisms are finite. If $\Gamma$ is elliptic, positivity makes the marking support a nonempty finite set. After choosing an origin and a point of that support, a translation preserving the support is determined by the image of the chosen point, so there are only finitely many such translations. The origin-preserving automorphism group of an elliptic curve is finite, and the full marked automorphism group is therefore finite as well; nonzero torsion translations are allowed by this argument. If $\Gamma\cong\PP^1$, positivity and coefficients at most one force at least three marked points, and an automorphism in the identity component fixes each of them. The marked automorphism group is therefore finite; the same holds on all components of a reducible marked conductor and on their finite incidence graph.

Each gluing isomorphism between two marked components is a torsor under one of these finite groups, so all individual gluing-isomorphism schemes are finite. Taking the product over the finite graph, and then taking the conductor pushout, leaves finitely many isomorphism classes of full stable pairs: the specified conductor identifications determine at most one such pushout. Separately, a normalized polarized component has ample log-canonical divisor and therefore finite automorphism group, so it admits only finitely many prescribed involutions. No claim about continuous automorphisms of an unpolarized surface or about a nonreduced gluing scheme is being made here. See the independent check `computations/reports/coble_650-gluing-rigidity.py` for the small cusp-41 self-gluing example: a Type II flip has precisely three fixed-point-free two-torsion translations.
:::


::: {.proposition #prop:coble-typeii-stable-four-point-conductor title="Stable positive-degree single-rectangle conductors"}
Let $V$ be a smooth anticanonical surface with an integral smooth elliptic curve $E\in|-K_V|$, a big nef $\QQ$-Cartier divisor $H$, and an involution preserving both with finite fixed locus and four fixed points on $E$. Contract the $H$-null curves, and then form the Enriques quotient, or perform these operations in the opposite order. If $H\cdot E>0$, the contraction is an isomorphism around each of the four points: their $A_1$ singularities on the normalized stable quotient, the rational conductor, its four branch points, and its elliptic double-cover modulus survive unchanged. In a two-end single rectangle the two $H\!\mid_E$ degrees have the same sign, so exactly one end cannot collapse while the other survives.
:::

::: {.proof}
For an integral $H$-null curve $\Gamma\ne E$, adjunction gives $\Gamma^2-E\cdot\Gamma=2p_a(\Gamma)-2$, while effectivity and Hodge index leave only $(\Gamma^2,E\cdot\Gamma)=(-1,1)$ or $(-2,0)$. A $(-1,1)$ null curve through a fixed point is preserved by the involution: otherwise, at that common point its intersection with its image is $a\ge1$ and their Gram determinant $1-a^2$ is nonpositive, whereas a negative-definite two-curve Gram matrix has positive determinant. Contracting that $(-1)$-curve descends the involution. At the smooth isolated fixed image point its tangent action must then be $-\id$, whose exceptional lift fixes every point of the exceptional curve, contrary to the finite fixed locus. Thus none of the four points meets a null curve. When $E$ is not null, contraction restricts to an isomorphism around each of them, in either order of contraction and quotient, by the equivariant stable construction.

The rest is a direct quotient calculation. Riemann--Hurwitz for $E\to E/\sigma$ gives a projective line with four distinguished branch points. At each, local linearization gives the invariants $(x^2,xy,y^2)$ with $x^2y^2-(xy)^2=0$, an ordinary $A_1$ germ, and conductor $(x^2,xy)$; blowing up no branch point is therefore hidden by the stable contraction. Normalizing three branch points to $0,1,\infty$ and writing the fourth as $\lambda$ gives the double cover
$$y^2=x(x-1)(x-\lambda),\qquad
j(\lambda)=256\frac{(\lambda^2-\lambda+1)^3}{\lambda^2(\lambda-1)^2}.$$
The exact symbolic checks are in `computations/reports/coble_650-four-point-transfer.py`.

Under a single global $H$, identify the two copies of the elliptic double curve with $E$ and put $H_i=H|_{V_i}$. The two restrictions agree on $E$, so
$
H_1\cdot E=\deg(H|_E)=H_2\cdot E.
$
For a $\QQ$-Cartier divisor this identity is computed after taking a common Cartier multiple and dividing its degree by that multiple. The two degrees therefore have the same sign. At positive degree the above argument applies on both ends, matching their marked normalized gluing. At zero degree both original conductors collapse and a total pushout must instead be computed. Entire component collapse still requires its own nonnormal pushout and is not concealed by the present local formula.
:::

::: {.lemma #lem:coble-finite-admissible-stable-covers title="Finitely many admissible double covers of a fixed stable pair"}
Fix a projective slc stable surface pair $F=(S,\tfrac12 C+\eps W)$ over $\CC$, including its marked branch divisor $C$. Let $\nu:S^\nu\to S$ be the normalization, let $D_S$ be its reduced conductor, and let $C^\nu$ be the strict transform of $C$. Set
$$
U=S^\nu\setminus
 \bigl(\operatorname{Supp}(C^\nu+D_S)\cup\operatorname{Sing}(S^\nu)\bigr).
$$
Identify $U$ with its image in $S$. There are only finitely many isomorphism classes over $S$ of finite covers $f:X\to S$ such that $X$ is demi-normal, the generic degree over each component of $S$ is at most two, every component of $X$ dominates a component of $S$, and $f^{-1}(U)\to U$ is étale. The conclusion includes slc cover pairs with boundary prescribed by pullback of the fixed marked divisor $W$. No flatness of $f$ along the excluded locus is assumed.
:::

::: {.proof}
On each connected component of $U$, an étale cover of degree one is unique, and an étale double cover is a $\ZZ/2$-torsor, including the split torsor. Such torsors are classified by
$$
H^1_{\mathrm{\acute et}}(U,\ZZ/2).
$$
This group is finite by [Milne, *Lectures on Étale Cohomology*, v2.21, Theorem 19.1(b), printed p. 123](https://www.jmilne.org/math/CourseNotes/LEC.pdf): $U$ is a variety over the separably closed field $\CC$, and $\ZZ/2$ is a constructible torsion sheaf of invertible order. There are finitely many connected components, so finitely many possible restrictions of the cover to $U$.

For each restriction, its finite function algebra determines the normalization $X^\nu$ uniquely: on each component it is the integral closure of $S^\nu$ in that function algebra. These normalizations are finite because schemes of finite type over $\CC$ are excellent. Thus there are finitely many possible finite maps $X^\nu\to S^\nu\to S$.

The conductor $D_X\subset X^\nu$ of a demi-normal $X$ is a reduced divisor. It is disjoint from the inverse image of $U$, since that part of $X$ is étale over a smooth surface and hence normal. A finite map cannot send a divisor to an isolated point. Consequently $D_X$ is a union of components of the fixed reduced inverse image of $C^\nu+D_S$. This gives only finitely many possibilities for $D_X$. Its normalization $D_X^n$ is finite over $S$. An automorphism of $D_X^n$ over $S$ is determined on its generic points: it permutes finitely many components and gives embeddings between finite separable extensions of the function fields of their image curves. There are finitely many such embeddings, and a morphism between reduced curves and a separated target is determined by its restriction to a dense open subset. Hence there are finitely many possible conductor involutions over $S$.

Finally, a demi-normal surface is uniquely determined by its normalization, conductor and normalized-conductor involution [@Kol23a, §11.36, printed p. 423 in the author-final version]. In the stable-pair case this is the uniqueness direction of the gluing correspondence [@Kol23a, Theorem 11.38, printed p. 424 in the author-final version]. Only involutions for which the gluing exists and has the required slc pair structure are retained; this can only decrease the finite set. The map to $S$ descends uniquely when the involution is over $S$, and the prescribed pulled-back markings introduce no continuous choices. This proves the lemma.
:::

::: {.remark #rmk:coble-finite-cover-lemma-applies title="The branch condition in the stable-cover application"}
The admissible covers used in the following proposition are the actual stable K3 double covers of the branch-marked resolved limit, not arbitrary degree-two maps to its underlying surface. Their quotient structure retains the Hurwitz equality. On normalizations, with $D_X,D_S$ the conductors and $R^\nu=(f^\nu)^*W^\nu$, it is
$$
K_{X^\nu}+D_X+\eps R^\nu
 =(f^\nu)^*
   \bigl(K_{S^\nu}+D_S+\tfrac12 C^\nu+\eps W^\nu\bigr).
$$
Here compatible canonical divisors are chosen; this is a divisor identity from the finite quotient construction, not merely a numerical equivalence. Indeed, the involution extends to the actual stable cover by uniqueness of stable reduction. Its quotient with the ramification boundary is the stable reduction of the generic resolved pair, and thus is the fixed resolved limit by separatedness. The coefficient $1/2$ is the ramification coefficient in this quotient, with the branch marking retained.

Over the smooth open $U$ in @lem:coble-finite-admissible-stable-covers, the ordinary Hurwitz formula is
$K_{X^\nu}=(f^\nu)^*K_U+\operatorname{Ram}(f^\nu)$.
Subtracting it from the preceding equality gives
$\operatorname{Ram}(f^\nu)+D_X=0$ there. Both divisors are effective, so neither a ramification divisor nor a conductor component occurs above $U$. Purity of the branch locus ([Stacks Project, Lemma 58.21.4, Tag 0BMB](https://stacks.math.columbia.edu/tag/0BMB)) then makes the finite normal cover étale over $U$: the target is regular and the map is unramified in codimension one. The source is already normal over $U$, since the reduced conductor is absent. This checks the lemma's étaleness hypothesis without assuming a finite-flat cover algebra or a fixed reflexive square-root module at the excluded singularities.
:::


::: {.proposition #prop:coble-fixed-j-resolved-constant-family title="The elliptic modulus is constant on a resolved-constant Type II family"}
Use the common weighted model of @thm:coble-weighted-model-over-graph. Let $B$ be an irreducible graph family whose contracted special fibres lie in the Type II retained-conductor stratum, and suppose that the resolved reduction $\phi_0$ is constant on $B$, with normalized central resolved pair $F_0$. Then:
1. the contracted Baily--Borel elliptic modulus is constant;
2. on every generic-$U$ Type II trait, the endpoint Coble VHS has the same elliptic modulus on its anti-invariant part as its resolved cover;
3. after further shrinking $B$, its Baily--Borel image lies in one Type II boundary component, represented by a fixed rational isotropic plane $J$, and the normalized component/conductor combinatorics are fixed. This fixes the cusp class; it does not assert a global marking of the local system on $B$.
In particular, a positive-dimensional fibre of this orientation cannot be found merely by varying $j$, changing the cusp Type II plane, or contrasting $\widetilde C_6+\widetilde C_2$ with $\widetilde C_4+\widetilde C_4$. Its remaining computation must use the actual normalized relative Proj models inside one fixed $(J,j)$ Type II stratum. This says nothing about wholly Type III fibres, nonreduced gluing, or the opposite orientation with cover-unrelated special pairs.
:::

::: {.proof}
Consider one generic-$U$ trait through the common weighted model, taking a finite extension carrying the stable families when necessary. Its punctured contracted singular arc lies in the singular one-node boundary of @thm:coble-equivariant-one-node-boundary, since its $A_1$ fixed node is a section. By @thm:coble-boundary-integral-vhs, the integral Coble local system and Hodge filtration are the anti-invariant subsystem of the resolved cover's local system and filtration. The simultaneous resolution extends that filtration on the exceptional-root orthogonal complement. Thus these endpoint constructions have the same monodromy logarithm and limiting mixed Hodge structure on that subsystem.

We also need its relation to the full K3 degeneration. Write $L=H^2(X_t,\ZZ)$, $S_\Co=L^{\iota_\Co}$ and $T_\Co=S_\Co^\perp$. The generic resolved cover has the invariant divisor $R_0=\psi^*W$ with $R_0^2=14$ by @prop:coble-two-pair-log-volumes. Monodromy fixes this class and preserves $S_\Co$. Its action on $S_\Co$ therefore lies in the stabilizer of a positive vector. The perpendicular lattice $R_0^\perp\cap S_\Co$ is negative definite, so its integral isometry group is finite; restriction to that lattice is injective on this stabilizer, since $R_0$ and its perpendicular span $S_\Co\otimes\QQ$. After a finite base change the monodromy logarithm $N$ vanishes on $S_\Co$. Since $N$ is skew-adjoint, $\operatorname{im}N_\QQ\subset T_\Co\otimes\QQ$. In Type II the saturated monodromy plane is therefore
$$
J=L\cap\operatorname{im}N_\QQ
 =T_\Co\cap\operatorname{im}N_\QQ.
$$
The induced limiting Hodge filtration agrees integrally. Consequently the elliptic modulus of the full cover and of the Coble anti-invariant subsystem agrees, by [@AEH24, Proposition 3.16, printed p. 11 in the author manuscript]. On the contracted retained-conductor locus the published proof of [@AEGS25, Theorem 5.9] recovers this same modulus from the elliptic double curve or the four marked points of its rational quotient.

On the fixed branch-marked resolved pair $F_0$, @lem:coble-finite-admissible-stable-covers and @rmk:coble-finite-cover-lemma-applies give finitely many admissible stable cover pairs, including reflexive or nonflat covers along the excluded locus. A further argument is required to bound the limiting moduli of smoothings of each fixed cover pair; finiteness of covers alone does not do so.

Here $R_0$ is the genus-eight fixed curve of the resolved del Pezzo involution: the one-nodal $(4,4)$ cover has type $(3,3,1)$ [@AE22, Lemma 4.10, arXiv v2 p. 19]. It is the fixed curve of genus at least two required by [@AEH24, Theorem 3.26, printed p. 15]. That theorem makes $R_0$ recognizable and its normalized stable-pair compactification semitoroidal, with a morphism to Baily--Borel. This compactification is the normalization of the reduced stable-pair closure [@AEH24, Definition 3.7, printed p. 9]. Normalization is finite, so each fixed stable cover pair has finitely many lifts to it and hence finitely many Baily--Borel images. This uses finiteness, not uniqueness of the limiting mixed Hodge structure. The full-cover and anti-invariant comparison above makes the resulting elliptic $j$-values exactly the possible contracted moduli.

For each $b\in B$, a local branch of a hyperplane section through a point above $b$ on the common weighted model supplies a generic-$U$ trait. Its resolved central pair is $F_0$, so the contracted Baily--Borel modulus belongs to the finite set just obtained. The Baily--Borel map followed by the elliptic $j$-map is algebraic on the Type II boundary; its image on irreducible $B$ is irreducible and finite, hence one point. This proves constancy. Constructibility of the Type II and component/conductor strata allows a further shrink to one cusp class and fixed combinatorics. Choose a representative rational isotropic plane $J$ for that class; no global marking of the local system is asserted. This proves neither finiteness of the normalized graph fibres nor either global comparison map.
:::


::: {.theorem #thm:coble-extra-node-normalized-limits title="Actual extra-node normalized stable limits"}
For the explicit fixed-node pencil defined below, the resolved and contracted normalized central stable pairs are $F_{\mathrm{res}}$ and $F_{\mathrm{con}}$, with component counts, singularities, conductors and log divisors computed exactly. Both are single-component normal pairs with empty conductor. The two coefficient families of relative log canonical section rings commute with arbitrary base change. The normalized graph fibres over the points of $Y_{\mathrm{res}}$ and $Y_{\mathrm{con}}$ they determine are both finite at these endpoints; the reverse family is constructed in @prop:extra-node-reverse-fibre. This is an actual stable-family result on the extra-node Horikawa stratum, not a global classification, a unibranching assertion, an isomorphism assertion or a proof of full A7.
:::

::: {.proof}

**1. The marked input**

Work over $\mathbb C$ and put $Y=\mathbb P^1\times\mathbb P^1$, with affine coordinates $(x,y)$ and
$\tau(x,y)=(-x,-y)$. Let $p=(0,0)$ and choose
$$
F=x^2+xy+y^2+x^2y^2,\qquad
G=1+x^2+2xy+3y^2+x^2y^2,
$$
$$
H=x^4+y^4+x^3y+xy^3+x^2y^2+x^2+xy+2y^2+x^2y^4+3x^4y^2.
$$
Take the proper algebraic pencil over the trait $B=\Spec\mathbb C[[t]]$ given by
$$
f_t=FG+tH.
$$
The exact four-chart computation in `computations/reports/coble_650-fixed-pencil-first-run.txt` and
`computations/reports/coble_650-fixed-pencil-charts-run.txt` verifies that $F$ has only an ordinary node at $p$, $G$ is smooth,
and their intersection is eight transverse nodes in four free $\tau$-orbits. For generic $t\ne0$ the
branch has only the ordinary node at $p$; at $t=0$ it has precisely these nine nodes. The quadratic part at
$p$ is
$$(1+t)x^2+(1+t)xy+(1+2t)y^2,$$ whose discriminant is $(1+t)(3+7t)$, so it is an ordinary node away from the
finitely many excluded members. This is the marked algebraic input, not an identification inferred from a
fan or a local singularity label.

Let
$$
\mathcal X^\sharp=\{z^2=f_t\},\qquad
\delta(x,y,z,t)=(x,y,-z,t),\qquad
\iota(x,y,z,t)=(-x,-y,-z,t).
$$
These commuting involutions preserve the branch divisor. The del Pezzo ramification divisor is
$\widehat R=(z=0)$, and the $\iota$-ramification on the fixed-node resolution is the exceptional curve
over $p$. The factor $\iota$ is the Coble involution.

**2. Actual resolution of just the fixed node**

On generic fibres, $\mathcal X^\sharp_t$ has only the $A_1$ node at $p$, fixed by $\iota$. On the closed
fibre there are the eight additional $A_1$ points, exchanged in four free pairs. Resolve only that fixed
point, keeping the other fibre-nodal positions in place.

The global construction is to blow up $p\times B$ in the smooth family $Y\times B$, not to blow up a
smoothing $A_1$ threefold (a different degeneration from this pencil). Write $\pi:\Bl_pY\to Y$. Its two
usual charts are $(x,y)=(u,uv)$ and $(x,y)=(sr,r)$, with $(s,r)=(u/v,v)$. By the usual transverse
$A_1$ double cover, the base change of $\mathcal X^\sharp$ and its normalization give a proper
projective partial resolution. Unlike an ordinary blowup at a fixed total-space ideal, this
normalization step does not create a central exceptional surface component.

To see that explicitly, present the branch germ as $xy$ and compute in the first chart:
$$z^2=xy=u^2v.$$
Normalized cover coordinates are
$$w=z/u,\qquad w^2=v,\qquad (x,y,z)=(u,uw^2,uw).$$
Likewise, the second chart has coordinates $(r,\xi)$ with
$$\xi=z/r,\qquad \xi^2=s,\qquad (x,y,z)=(\xi^2r,r,r\xi).$$
The charts are planes, and on the overlap $r=uw^2$, $\xi=1/w$, $u=\xi^2r$.
Consequently the exceptional curve is $E_p=\{u=r=0\}$, a $\mathbb P^1$ with coordinate $w/\xi$.
Its normal bundle is $\mathcal O(-2)$: on that curve the normal-coordinate transition is $\xi^2$,
and the A1 canonical class makes its self-intersection $-2$. The pulled-back branch has multiplicity
$2E_{\rm bl}$, whereas its strict transform is what defines the double-cover branches; the normalized
cover has no extra central surface component.

On both charts the lifted involution is
$$\iota(u,w)=(-u,w),\qquad \iota(r,\xi)=(-r,\xi).$$
It fixes $E_p$ pointwise and acts by $-1$ on its normal direction. In particular the fixed-locus body on
the partial resolution is a relative curve, not an exceptional surface contained in the special fibre.
The other eight nodes are non-base-points of the pencil, where the map to the trait is a submersion;
they are ordinary double points **only of the closed
fibre**, not singularities of the total threefold. Thus the projective partial resolution $\mathcal X$ is
smooth and locally trivial as a family outside the genuine degeneration locus, not merely normal.

Finite invariants commute with base change and preserve normality. Hence $\mathcal S=\mathcal X/\iota$
is flat, projective and normal over the trait. In fact the local quotients are invariants under charts
of pseudo-reflection type, so it is smooth along the branch at $p$ as well as at the other eight
submersion nodes. Its closed fibre $F_0=\mathcal S_0$ is one normal surface with four $A_1$ points,
coming from four $\iota$-orbits on which $\iota$ is etale. The separately contracted model
$X_0^\sharp/\iota$ has the fixed $1/4(1,1)$ singularity, because on the standard smooth A1 cover the
involution is $i$. It therefore has four $A_1$ points and one $1/4(1,1)$ point. No two-component
$F_0\cup C$ central fibre occurs here.

Write
$$E=\psi^{-1}(E_p),\qquad C=\psi(E),\qquad \psi:\mathcal X\to\mathcal S.$$
The central surface is $F_0$, and $\widetilde S\to F_0$ is the further resolution of its four $A_1$ points
with exceptional curves $D_1,\ldots,D_4$. Since $\psi^*C=2E$, Hurwitz gives
$\psi^*K_{\mathcal S/B}=-E$. Hence on the central model
$$C^2=-4,\qquad K=-C/2,\qquad K+C/2=0.$$
The covering exceptional curves give $D_i^2=-2$, pairwise disjoint from one another and from $C$.

**3. Marking, log divisors, and essential stability on the central fibres**

Use $\widetilde S\to F_0$ as in Section 2. The direct $(1,1)$ class satisfies
$$\psi^*h=q^*\mathcal O_Y(1,1),$$
where $q$ is the composite double cover and resolution. Thus $h^2=2$, and precisely $E_p$ and the eight
other resolution curves have zero $h$-degree upstairs. Their quotients give
$$\operatorname{Null}(h)=\{C,D_1,\ldots,D_4\}.$$
Every other curve has positive integral $h$-degree: its image curve on $Y$ has positive bidegree against
the ample class $(1,1)$.

Let $\delta$ be the deck transformation of the degree-two map, and let $W_D$ be the specialization
on $F_0$ of its ramification marking $W$. It is not the ramification of an arbitrary subsidiary double cover.
In the actual K3-over-Coble square, $\delta$ acts by $z\mapsto-z$, while the fixed Coble involution is
$\iota(x,y,z)=(-x,-y,-z)$. Hence $\psi^*W_D$ is the specialization of the $\delta$-fixed ramification
curve $\widehat R=(z=0)$. On the closed fibre its form is the resolved ramification marked cycle
$$\sum_{i=1}^{4}D_i+\psi(\widetilde B_F)+\psi(B_G),$$
comprising the additional exceptional branches and the images of the normalized strict branches of $F$
and $G$. This is the divisor whose pullback is used below; generic reducedness and nodality alone would
not specify it. At each extra $A_1$ point it is the reduced node of the marking, Cartier in degree two,
and each strict node branch meets its $(-2)$-curve at two distinct transverse points. Consequently,
the complete pullback of $W_D$ contains each $D_i$ exactly once. Denote this pullback by $\widehat W$. The strict branch classes give
$$\widehat W=K+2h,\qquad \widehat W+C/2=2h,\qquad
\widehat W^2=7,\qquad (2h)^2=8,\qquad \widehat W.C=2.$$
This is the complete flat ramification specialization, not its strict transform alone. At the four $A_1$
points, quotienting a nodal divisor by a free action gives local quotient coordinate axes with weight one;
at the fixed $1/4(1,1)$ point the branch is $\{s=0,t=0\}$. The log-canonical boundary conditions therefore
hold for my fixed rational $0<\varepsilon<\varepsilon'\le1/2$.

For an integral curve $N$ on the smooth $\widetilde S$ with $(K+2h).N=0$, the positive square of the class
forces $N^2<0$, and adjunction reads
$$2h.N=2+N^2-2p_a(N).$$
For $N^2=-1$, the positive integral degree of every non-$h$-null curve makes this impossible. For
$N^2\le-3$, it is negative, impossible. Before applying Nakai--Moishezon, we must check that $W_D$ really is nef, not merely that some
curves have zero degree. The central rational surface makes that a direct calculation fixed to the actual
class $h$. Put $W=K+2h$, and write an irreducible curve with $N^2<0$ as $N=x+mK$, where $m=-K.N$.
Then $x.h=N.h$, $x.K=0$, adjunction gives $1+(N^2-m)/2=p_a(N)\ge0$ (hence $m\le1$), and
$$W.N=2(h.x)-m.$$
If $m\le-1$ this is at least one, from $-m\ge1$ and $h$ nef. If $m=0$ then $N^2=-2$ and $W.N$ is
nonnegative. If $m=1$, then $N^2=-1$, $p_a(N)=0$ and $W.N$ is at least one: the construction gives
$x^2=0$, and if $x\ne0$ the ample-side class $h$ must meet it positively, since $K^\perp$ is
hyperbolic. An $N$ with nonnegative square lies in the same positive-cone component as $W$; if it is not
proportional to $W$, write $N=aW+N'$ with $N'.W=0$. Negative definiteness on $W^\perp$ and $N^2\ge0$
force $a>0$, hence $W.N>0$. This proves nefness, not only a numerical list of null curves.

For $N^2=-2$ it forces $p_a(N)=0$ and $h.N=0$. Hence
$$\operatorname{Null}(K+2h)=\{D_1,\ldots,D_4\},\qquad
\operatorname{Null}(2h)=\{C,D_1,\ldots,D_4\}.$$
After contracting the $D_i$, every curve of $F_0$ has positive degree against $W_D$, whose square is $7$;
thus $W_D$ is ample by Nakai--Moishezon (Cartierness at the four nodal $A_1$ points has been checked). The
two log classes are exactly
$$K+C/2+\varepsilon\widehat W=\varepsilon(K+2h),$$
$$K+\frac{1+\varepsilon}{2}C+\varepsilon\widehat W=2\varepsilon h.$$
Their corresponding log volumes are $7\varepsilon^2$ and $8\varepsilon^2$.

On the contracted model $Z_c=X_0^\sharp/\iota$, write $\widehat P=\widehat W+C/2=2h$, whose null set is
exactly the full exceptional configuration. The pullback formulas at the Wahl resolution are
$$\mu_C^*K_{Z_c}=K+C/2,\qquad \mu_C^*\bar W=W_D+C/2.$$
Consequently
$$\mu_C^*(K_{Z_c}+\varepsilon\bar W)
=K+\frac{1+\varepsilon}{2}C+\varepsilon W_D.$$
The contracted log class is ample on $Z_c$ because all five $h$-null curves have been contracted.
Log canonicity follows from the local quotient models and their reduced branch divisors. Therefore the two
closed-fibre pairs
$$F_{\mathrm{res}}=(F_0,C/2+\varepsilon W_D),\qquad
F_{\mathrm{con}}=(Z_c,\varepsilon\bar W)$$
are actually KSBA-stable. These are statements about explicit surfaces and divisors, not about a fan class.

**4. Arbitrary base change for the two genuine relative Projs**

Apply the finite-generation/relative-generation theorem proved in
`research/669-relative-section-rings/checks/claim.md`. Its exact hypotheses are verified here, not merely
asserted on a generic trait.

For the resolved family take $V=\mathcal S$. For the contracted family take $\mathcal Z=\mathcal X^\sharp/\iota$,
with the same $\iota$. The projective double-cover families are flat and Cohen--Macaulay. Their finite
$\mathbf Z/2$-quotients are flat in characteristic zero: invariants are a direct summand of the flat
coordinate algebra, and taking invariants commutes with all base change. Both total spaces are normal, since
finite invariants preserve normality (the resolved case uses the normal partial resolution of Section 2).
All closed fibres are reduced: their branch sections are reduced $q$-divisible
hypersurfaces, and the fixed $A_1$ construction and the other ordinary nodes preserve this reducedness.
They are geometrically connected: the strict branch has precisely the stated nodal intersections, no
projective component of the double cover is discarded on normalization, and a finite quotient of these
connected projective models is itself connected. The invariant projector also gives
$f_*\mathcal O_V=\mathcal O_B$; this is a concrete fibre-cohomology check, not an inference from
normality of the total space.

The marked divisors are effective flat relative $\mathbb Q$-Cartier divisors; sufficiently divisible
Veronese multiples are Cartier. I restrict to $0<\varepsilon<1/2$, which is permitted by
$0<\varepsilon<\varepsilon'\le1/2$. At the fixed $1/4(1,1)$ point, the bare canonical-cover computation
has discrepancy $-1/2$, and the reduced branch gives the ordinary two-coordinate log-terminal threshold:
log canonicity pulls back to a pair of coordinate axes, with $2\varepsilon<1$ for klt. At the other $A_1$
points the Kollár--Mori finite-cover criterion applies to the reduced nodal marking, with the same threshold.
Thus the actual $(V,\Delta)$ boundary is klt. The coefficient of the special fibre in $(V,\Delta)$ is
zero; no additional vertical divisor is silently added to it.

The prescribed $D=K_{V/B}+\Delta$ is $\mathbb Q$-Cartier, relatively big and relatively nef. Every nearby
non-excluded member has the stated stable-pair data: I use the exclusion finiteness of the nonzero degenerate
values, not merely the numerical stability of the smooth generic case. On the central fibre the direct
curve-cone argument of Section 3 proves the required positivity. It is not a closedness assumption about an
arbitrary modification.

For every sufficiently divisible $r$, put $\mathcal L=\mathcal O_V(2rD)$. Finite surjective pullback
along the stated double cover detects nefness and bigness, and the quotient log-class formulas are exactly
$$\psi^*(K_V+\Delta)=K_{\mathcal X/B}+\varepsilon P,$$
with $\widehat W$ on $\widetilde S$ used for the resolved comparison. On the K3 model, define explicitly
$$P_{\mathrm{res}}=2q^*\mathcal O_Y(1,1)-E,\qquad
P_{\mathrm{con}}=2q^*\mathcal O_Y(1,1).$$
Then $P_{\mathrm{res}}^2=14$, it is $\psi^*W_D$ and has the null curves corresponding to the $D_i$;
$P_{\mathrm{con}}^2=16$ and its null curves are precisely $E$ and the eight other resolution curves.
The corresponding contractions recover $F_0$ and $Z_c$, respectively. No different ramification divisor
is substituted. In particular independence of Veronese indexing preserves the prescribed log canonical rings.

For every $m>0$, by Fujino Theorems 1.10 and 1.16 in the form used in that cited note,
$$R^i f_*(\mathcal L^{\otimes m})=0\qquad(i>0),$$
$h^0$ commutes with arbitrary base change, the relative Veronese is finitely generated and generated
relative-restriction-free after a further Veronese, and its relative Proj is flat and commutes with all base
changes. Perfectness and cohomology-and-base-change on the Dedekind base give
$$f'_*(\mathcal L')\cong f_*\mathcal L\otimes_B\mathcal O_{B'}.$$
The central normal forms therefore really are the closed fibres of the stable relative Projs,
$$\Proj_B\bigoplus_m f_*\mathcal O_V(mD),$$
and separatedness identifies them with the actual coarse KSBA stable limits of this trait. No $F_0\cup C$
conductor is produced by these models; their normalized components and conductors are the original one
component with empty conductor, not a proposed extra component left uncomputed.

**5. Intrinsic comparison of the two normalized coarse classes**

On $F_{\mathrm{res}}$, $C$ is the unique marked component with coefficient $1/2$, because
$\varepsilon\ne1/2$. It has square $-4$, and $K_{F_0}=-C/2$ and $W_D=K_{F_0}+2h$ determine $h$ from the marked
pair (rationality and Picard torsion-freeness on this explicit model). The intrinsic relative Proj of
$$K_{F_0}+\frac{1+\varepsilon}{2}C+\varepsilon W_D$$
is $\mu_C:F_0\to Z_c$ from Sections 3--4. It leaves the other four $A_1$ points unchanged and creates exactly
the stated $1/4(1,1)$ point. Conversely the unique $1/4(1,1)$ singularity recovers $F_0$ by resolving it, with
$W_D=\mu_C^*\bar W-C/2$. Thus these two normalized coarse-pair classes determine one another.

**6. Family-level contraction and the normalized-point fibre**

The normalized coarse limits must be distinguished in their actual stable families. Let $\mathcal Y_a$ be the proper Deligne--Mumford stack of the normalized high-weight model, with the universal normalized marked family supplied by Ascher--Bejleri--Inchiostro--Patakfalvi, Definitions 1.3 and 1.6 and Remark 1.7, and let $\Phi_i$ be its two reductions to the endpoint moduli stacks, with coarse maps $\phi_i$. For a $\mathbb C$-point $\xi$ of $\mathcal Y_a$, an étale atlas supplies a smooth curve through a lift, with generic point over $U$. Localizing gives a trait $T$ and a morphism $\tau:T\to\mathcal Y_a$ with $\tau(0)=\xi$. Pulling back the universal family gives an actual stable family over $T$; separatedness identifies its reductions with $\phi_i(\xi)$. This is the family-level input missing from normalization of an arbitrary curve of coarse points.

Start with the resolved stable family $f:\mathcal S\to T$ through the endpoint $F_{\rm res}$, with horizontal markings $\mathcal C,\mathcal W$. Put $c_1=(1+\varepsilon)/2$ and
$$D=K_{\mathcal S/T}+c_1\mathcal C+\varepsilon\mathcal W.$$
This differs from the original stable log class by $\varepsilon\mathcal C/2$, so it is $\mathbb Q$-Cartier. The generic and special increased-weight pairs are klt. On the special fibre the checks occur at the four $A_1$ points and along $C$, including its two intersections with $W_D$; the $1/4(1,1)$ point belongs to $Z_c$, not to $F_0$. After shrinking the fixed $\varepsilon$ if necessary, $c_1+\varepsilon<1$ at these intersection points. The special class $D_0$ is the pullback of the ample contracted log class, and its null locus is exactly $C$. Hence $D$ is relatively nef and big. Inversion of adjunction gives log canonicity after adding the reduced special fibre.

For $m$ sufficiently divisible, on each fibre $\mathcal S_t$ the Cartier divisor $mD_t$ has
$$mD_t-(K_{\mathcal S_t}+c_1\mathcal C_t+\varepsilon\mathcal W_t)=(m-1)D_t,$$
nef and big. Fujino, *Fundamental theorems for semi log canonical pairs*, Theorem 1.10 gives higher vanishing, and Theorem 1.16 gives relative generation after a further Veronese. Stacks Project, Lemma 36.30.4 [@stacks-0B91], and cohomology and base change identify the direct images after arbitrary base change; degree zero uses reduced geometrically connected fibres and $f_*\mathcal O_{\mathcal S}=\mathcal O_T$. Thus the Veronese rings have flat graded pieces and their relative Proj commutes with arbitrary base change. Its special fibre is precisely the contraction of $C$, giving $F_{\rm con}$; no exceptional surface component is inserted. In particular this construction does **not** use $\Proj_T\bigoplus_mf_*\mathcal O_{\mathcal S}(-m\mathcal C)$, whose positive-degree pieces vanish on a proper generic fibre.

Identify this Proj with the already existing contracted stable reduction by the common log resolution of @thm:coble-two-pair-arcwise-models. Include coefficient one on the reduced vertical support and on every horizontal prime exceptional over the generic resolved surface, and coefficient $c_1$ on the strict transform of $C$. On the contracted side the discrepancy difference at that horizontal prime is zero by the generic crepant identity. Both pullbacks differ from the common log divisor by effective exceptional divisors. Normality and the projection formula identify their sufficiently divisible section rings after discarding the common twist by the special fibre. The boundary is the strict horizontal pushforward. Hence the model is the actual contracted reduction, with coefficient $c_1$ replaced by the empty label on its own moduli side, and its section ring specializes correctly on every such trait.

Finally let $y\in Y_{\rm res}$ be the normalized point determined by the actual closed model. Every closed normalized graph point above $y$ comes from a stack point as above, so a genuine generic-$U$ trait exists with resolved coarse class $F_{\rm res}$. The relative log canonical contraction identifies the opposite unnormalized coarse class with $F_{\rm con}$. Thus $\pi_1(\pi_0^{-1}(y))$ lies in the finite normalization preimage of that coarse class. Since graph normalization and normalizations of the finite-type closures are finite, $\pi_0^{-1}(y)$ is finite. The argument neither identifies the opposite normalized coordinate nor assumes unibranching. The opposite projection is treated in @prop:extra-node-reverse-fibre.


The exact scripts and output are `computations/reports/coble_650-fixed-pencil-first.py`, `coble_650-fixed-pencil-charts.py`, and their `-run.txt` transcripts, including the corrected chart-harness substitution.
:::


::: {.proposition #prop:extra-node-reverse-fibre title="The reverse normalized fibre at the extra-node endpoint"}
Use $F_{\rm con}=(Z_c,\varepsilon\bar W)$ from @thm:coble-extra-node-normalized-limits and its normalized coarse class $z\in Y_{\rm con}$. Then $\pi_1^{-1}(z)$ is finite. In fact, every generic-$U$ contracted stable trait whose closed pair is $F_{\rm con}$ has a simultaneous Wahl extraction whose resolved stable closed pair is exactly $F_{\rm res}$, including its marking. The reverse argument does not assume unibranching of either unnormalized closure.
:::

::: {.proof}
Take any such contracted stable family $f:\mathcal Z\to T$. Its generic and special surfaces are geometrically integral normal surfaces, so the total space is normal by flatness, $S_2$, and the usual uniformizer argument at the generic point of the special fibre.

**The underlying family is $\mathbb Q$-Gorenstein.** On the generic contracted Coble surface @thm:coble-log-enriques-resolution gives $2K\sim0$: on its minimal resolution $2K_S+C\sim0$ and $\mu^*(2K_Z)=2K_S+C$. After finite base extension a rational function witnessing this relation descends to the generic function field. Extend it to the function field of $\mathcal Z$. Its divisor differs from the integral Weil divisor $2K_{\mathcal Z/T}$ only vertically. Since $\mathcal Z_0$ is integral and reduced, there is one vertical prime, with integral coefficient, and it is principal over the trait. Hence $2K_{\mathcal Z/T}$ is principal and in particular Cartier. The fibres are Cohen--Macaulay, so the relative dualizing module is flat and commutes with base change [@stacks-0C0Z, Lemma 48.23.3]. Its invertible locus is open. All other points of the two fibres are Gorenstein, including the four special $A_1$ points; therefore the non-Gorenstein locus has one generic and one special point and, after finite base extension, extends to a section $\sigma:T\to\mathcal Z$.

**The completed local family is a product.** Locally trivialize $2K_{\mathcal Z/T}$ along $\sigma$. The cyclic algebra $\mathcal O_{\mathcal Z}\oplus\omega_{\mathcal Z/T}$, with multiplication chosen by the trivialization, is a finite cover of generic degree two whose total family is Cohen--Macaulay and flat **over the trait**, not asserted to be flat of rank two over the singular surface $\mathcal Z$. Its dualizing module commutes with base change. Its special multiplication agrees with the canonical index-one cover away from the isolated non-Gorenstein point; the $S_2$ property extends that equality everywhere. Thus the completed family along $\sigma$ is a $\mathbb Q$-Gorenstein deformation of the $A_1$ index-one cover of the $1/4(1,1)$ singularity.

Hacking, *Exceptional bundles associated to degenerations of surfaces*, equation (2.1) and the paragraph following Remark 2.1, gives the versal $\mathbb Q$-Gorenstein deformation. At $n=2,a=1$ it is
$$\{xy=z^2+s(t)\}/\mu_2,\qquad
(x,y,z)\mapsto(-x,-y,-z),\qquad s(0)=0.$$
The fixed locus of the action is $(x=y=z=0)$, which lies over $s(t)=0$. A nonzero $s$ would make every generic quotient fibre Gorenstein, contrary to the persistent non-Gorenstein section $\sigma$. Hence $s\equiv0$, and the completed germ of $(\mathcal Z,\sigma)$ over $T$ is the product of the $1/4(1,1)$ germ with $T$.

**Extract the Wahl curve simultaneously.** Blow up the ideal of $\sigma(T)$ and write $\mu:\widehat{\mathcal S}\to\mathcal Z$ for this projective morphism, with exceptional relative curve $\mathcal E$. Locally the quarter surface is the cone on the fourth Veronese of $\mathbb P^1$; its vertex blowup is the total space of $\mathcal O_{\mathbb P^1}(-4)$, as the two charts with ratios $v/u$ and $u/v$ show. The completed product germ proves this over the trait. Faithfully flat descent therefore gives flatness of the algebraic blowup near $\mathcal E$ and identifies both fibres with the minimal resolution of the quarter point, with one $(-4)$-curve and no exceptional vertical surface. Away from $\sigma$ the blowup is an isomorphism. So $\widehat{\mathcal S}$ has reduced geometrically connected normal projective fibres, with generic resolved Coble surface and special surface $F_0$.

The original marking is $\mathbb Q$-Cartier because the original stable log class and $2K_{\mathcal Z/T}$ are $\mathbb Q$-Cartier. Define
$$\mathcal W'=\mu^*\bar{\mathcal W}-\tfrac12\mathcal E.$$
To check the coefficient, write the complete pullback on either fibre as $\mu^*\bar{\mathcal W}_t=W_t+a_t\mathcal E_t$, with $W_t$ its horizontal strict transform. The projection formula gives
$$0=\mu^*\bar{\mathcal W}_t\cdot\mathcal E_t=W_t\cdot\mathcal E_t-4a_t.$$
On the special fibre $W_D\cdot C=2$, so $a_0=1/2$; the completed product germ makes $a_t$ constant, giving the generic coefficient as well. There is no exceptional vertical surface, so $\mathcal W'$ is exactly the horizontal strict transform. Restricting a sufficiently divisible Cartier multiple and using the same charts gives special marking $W_D$ and generic marking $W$. Moreover
$$K_{\widehat{\mathcal S}/T}=\mu^*K_{\mathcal Z/T}-\tfrac12\mathcal E.$$
Thus $\mathcal E/2+\varepsilon\mathcal W'$ has $\mathbb Q$-Cartier log class, relatively ample because its generic and special restrictions are ample, and its two fibres are the already proved stable resolved pairs. Inversion of adjunction gives log canonicity after adding the special fibre.

Finally compare this extracted family with the actual resolved stable reduction exactly as in the common-resolution argument of @thm:coble-two-pair-arcwise-models and the preceding theorem. Their generic pairs agree, and the effective exceptional discrepancy differences identify their sufficiently divisible log section rings after removing the common vertical twist. Consequently the closed pair is precisely $F_{\rm res}$, including the coefficient-$1/2$ marking. This proves stability and coefficient-changing specialization for the constructed family; it does not infer an arbitrary family from its special surface.

Now let $(y,z)$ be any closed point of the normalized graph over $z$. As in the proof of @thm:coble-extra-node-normalized-limits, a lift to the high-weight stack gives a generic-$U$ trait through it. The extraction just made identifies its opposite *unnormalized* resolved class with $[F_{\rm res}]$. Writing $\nu_{\rm res}:Y_{\rm res}\to\bar Y_{\rm res}$ and $\nu_{\rm con}:Y_{\rm con}\to\bar Y_{\rm con}$ for the normalization maps to the reduced closures, the possible graph points over $z$ consequently lie, through the finite graph normalization, in $\nu_{\rm res}^{-1}([F_{\rm res}])\times\{z\}$. This is finite. The dual conclusion for points over $y$ is $\{y\}\times\nu_{\rm con}^{-1}([F_{\rm con}])$. A positive-dimensional finite-type $\mathbb C$-fibre would contain infinitely many closed $\mathbb C$-points, contradicting these containments. Hence both graph fibres are finite schemes, without any assertion that the opposite normalized coordinate is unique or that $\nu_{\rm res},\nu_{\rm con}$ are injective there.
:::

This specimen gives a genuine normalized stable-limit input, explicit component/log-dualizing calculations,
and finite normalized graph fibres over both of its endpoints. The proposed unavoidable $F_0\cup C$ decomposition is false for the actual
fixed-node pencil used here: Section 2 constructs a different, explicit normal central quotient, Section 3
proves stability, and Section 4 proves its relative-Proj base change. It is therefore withdrawn as a model of
this specimen. The alternative smoothing of a single ordinary node, which can introduce a further exceptional
component, is a different family and cannot be substituted for the fixed-node pencil without a separate
flat-family computation.

No full #650 comparison, Type II/III period realization, unibranching claim, or isomorphism of normalized graph projections is
claimed. The proved input is an actual extra-node stratum and its two finite endpoint fibres, not completion of A7.


::: {.proposition #prop:coble-quarter-ade-normalized-fibres title="Finite normalized fibres on the normal quarter-point plus ADE locus"}
Let $z$ be a closed point of $Y_{\rm con}$ whose underlying stable pair $(Z_0,\varepsilon\bar W_0)$ has a geometrically integral normal surface, exactly one $1/4(1,1)$ singularity and only Du Val singularities elsewhere. Then $\pi_1^{-1}(z)$ is finite. Likewise, let $\mu_0:X_0\to Z_0$ be the minimal extraction of the quarter point alone, with exceptional curve $C$, put $W_0'=\mu_0^*\bar W_0-C/2$, and let $y$ be the corresponding normalized resolved endpoint. Then $\pi_0^{-1}(y)$ is finite. Moreover, all such matched endpoints lie in one common open subset of $G^\nu$ on which both projections are isomorphisms onto their open images in the normal closures; each fibre over these endpoints is one reduced point. Here $W_0'$ is the divisorial specialization, not necessarily the strict transform under increased branch contact. No conclusion is asserted for other singularities, reducible or nonnormal endpoints, unnormalized closure branches, or globally undecided graph projections.
:::

::: {.proof}
**Simultaneous extraction and integral class specialization.** For any generic-$U$ contracted stable trait $\mathcal Z\to T$, the construction in @prop:extra-node-reverse-fibre gives a section blowup $\mu:\widehat{\mathcal S}\to\mathcal Z$ with no exceptional vertical surface. In more detail, $2K_{\mathcal Z/T}$ is principal by the relation $2K\sim0$ on the generic contracted Coble surface and the single principal vertical fibre; Hacking's equation (2.1) and the paragraph following Remark 2.1 force the completed germ to be the product of the Wahl germ with the trait. Its section blowup yields the minimal quarter extraction on each fibre, with horizontal exceptional $(-4)$-curve $\mathcal C$, and any further special Du Val points remain ordinary Du Val points. As usual
$$K_{\widehat{\mathcal S}/T}=\mu^*K_{\mathcal Z/T}-\tfrac12\mathcal C,
\qquad \mathcal W'=\mu^*\bar{\mathcal W}-\tfrac12\mathcal C.$$

After a further finite extension, Artin's *Algebraic construction of Brieskorn's resolutions*, Theorem 2, applies to the remaining rational double points, in the exact application recorded in Liedtke--Matsumoto, Proposition 3.1. Its simultaneous resolution may be a regular proper algebraic space; no projectivity or minimality of its total space is required. Let $S_0$ be its special fibre, an ordinary projective but not necessarily minimal resolution of $X_0$, with map $S:S_0\to Z_0$ induced by the family. The generic integral class $h$ from $W\sim K_S+2h$ extends to a Cartier divisor $\mathcal H$ on the regular total space. On the generic fibre $S^*\bar{\mathcal W}\sim2\mathcal H$. Extending an integral multiple of this relation to the total function field and removing the vertical contribution, which is a multiple of the principal pulled-back point on $T$, yields
$$2H_S\sim_{\mathbf Q}S^*\bar W_0.$$
The intersection numbers are constant in the family, so $H_S^2=2$.

For the amplification calculation below, choose independently the ordinary minimal projective resolution $P_0$ of $X_0$. There is a natural blow-down $r:S_0\to P_0$, not a pullback in the other direction. Define $H_0:=r_*H_S$ as an **integral Weil divisor** on the smooth surface $P_0$; it is therefore an integral Cartier divisor, with no assertion that a chosen line bundle on $S_0$ descends. Birational pushforward takes principal divisors to principal divisors, and $r_*r^*B=B$ for a rational Cartier divisor $B$. Under $\lambda_S=\lambda_0\circ r$, where $\lambda_0:P_0\to Z_0$ is the canonical map, the relation on $S_0$ consequently gives
$$2H_0\sim_{\mathbf Q}r_*S^*\bar W_0=r_*r^*(\lambda_0^*\bar W_0)=\lambda_0^*\bar W_0.$$
Thus $2H_0$ is rationally equivalent to $\lambda_0^*\bar W_0$, in particular numerically equivalent, without division in $\operatorname{Pic}(P_0)$. Integrality of intersections is asserted for integral Cartier divisors and integral curves, not for every rational Cartier class. The degree $2$ and nefness are inherited through the proper map, and the null curves of $H_0$ are precisely $C$ and every remaining ADE exceptional curve: every other integral curve has positive integral degree. The global second-canonical relation gives $K_{Z_0}\sim_{\mathbf Q}0$, hence on this minimal resolution $K_{P_0}=-C/2$ by the Wahl discrepancy and crepancy along the ADE curves. This last relation is not transferred from Artin's special surface.

**Nefness, ADE-nullity, and descent.** Put $D=2H_0-C/2$, so $D^2=7$, $D.C=2$, $D.H_0=4$. Here $C$ is not a null curve of $D$, while every remaining ADE curve $E$ is null: $D.E=0$. Directly, $D$ is not claimed to be ample or positive on all curves of $P_0$. Therefore treat $C$ and every such ADE curve separately: $D.C=2$ and $D.E=0$.

For any other irreducible curve $N$, $H_0.N\ge1$ is integral and $C.N\ge0$. If $N^2<0$, adjunction gives
$$N^2-\tfrac12C.N=2p_a(N)-2\ge-2,$$
so $C.N/2\le1$, and hence
$$D.N=2H_0.N-C.N/2\ge1.$$
If $N^2\ge0$, put $p=H_0.N\ge1$ and $q=C.N\ge0$. The intersection projection of $N$ onto the span of $H_0$ and $C$ is
$$N_{\rm sp}=\frac{p}{2}H_0-\frac{q}{4}C,\qquad
N^2\le N_{\rm sp}^2=\frac{p^2}{2}-\frac{q^2}{4},$$
where the inequality comes from negative definiteness of the complementary numerical subspace. If $D.N=2p-q/2\le0$ then $q\ge4p$ and so
$$N^2\le N_{\rm sp}^2\le\frac{p^2}{2}-4p^2=-\frac{7p^2}{2}<0,$$
a contradiction. Hence $D.N>0$. This handles the negative-intersection case as well as the zero case without switching to a different polarization.

Thus $D$ is big and nef on $P_0$, with null locus exactly the remaining ADE curves. It descends numerically to a $\mathbf Q$-Cartier class on $X_0$ of square $7>0$ and positive degree on every curve there. Nakai--Moishezon on the Du Val surface therefore makes $W_0'$ ample. Arithmetic in the ordinary minimal resolution was used for the sign checks; no claim of ampleness on $P_0$ itself is being made.

**Actual stable families and section-ring base change.** We first prove the required semiampleness statement without assuming a relative contraction in advance. Let $T=\operatorname{Spec}A$ be a trait, and let $f:\mathcal X\to T$ be projective and flat with geometrically integral normal fibres. Let $\mathcal L$ be invertible on $\mathcal X$. Suppose that on each fibre $t$ there is a projective birational contraction $g_t:X_t\to Z_t$ onto a normal projective surface and an ample invertible $M_t$ such that
$$L_t\simeq g_t^*M_t,\qquad Rg_{t*}\mathcal O_{X_t}\simeq\mathcal O_{Z_t}.$$
Then, after a sufficiently high Veronese, the positive graded pieces of $R=\bigoplus_{j\ge0}f_*\mathcal L^{Nj}$ are finite free and commute with every base change, $R$ is finitely generated, and $\operatorname{Proj}_TR$ is flat and projective over $T$, commutes with arbitrary base change, and its morphism from $\mathcal X$ restricts on each fibre to the stated contraction $g_t$.

Indeed, the projection formula and Leray spectral sequence give
$$H^i(X_t,L_t^m)=H^i(Z_t,M_t^m).$$
By Serre vanishing on the **ample target** $Z_t$ [@stacks-0B5U], choose $N$ so that these groups vanish for $i>0$ and $m\ge N$ on both fibres and $M_t^N$ is generated on both fibres. For $j>0$, Stacks Project Lemma 36.30.4 [@stacks-0B91] makes $Rf_*\mathcal L^{Nj}$ perfect with arbitrary derived base change. Its fibre complexes are concentrated in degree zero, hence the perfect complex over the local DVR is represented by a finite free module in degree zero. Thus the positive graded pieces have every ordinary base-change compatibility. Degree zero is $\mathcal O_T$ by reduced geometrically connected proper fibres. More explicitly, the uniformizer sequence shows no uniformizer torsion in $H^1(\mathcal X,\mathcal O)$, and the perfect complex for $Rf_*\mathcal O$ with its Tor spectral sequence gives arbitrary base change in degree zero as well.

The special-fibre graded ring is the ample section ring on $Z_0$, hence finitely generated. Lift a finite set of homogeneous algebra generators to $R$ using the proved special base change. Nakayama in each degree proves that their span is all of $R$. Joint generation on both fibres gives generation on $\mathcal X$ by Nakayama, so evaluation defines the section-ring morphism from $\mathcal X$. Formation of Proj commutes with arbitrary base change, and its degree-zero homogeneous charts are direct summands of localizations of a base-flat graded algebra, hence flat. On each fibre this Proj is $\operatorname{Proj}\bigoplus_jH^0(Z_t,M_t^{Nj})$, so its morphism is exactly $g_t$. This proves the claimed trait lemma.

**Higher direct images at the quarter germ.** Apply the lemma first to the actual quarter extraction $g_t$ on either fibre. Its entire exceptional curve is $C\simeq\mathbb P^1$, with $\mathcal O_C(C)=\mathcal O_{\mathbb P^1}(-4)$; away from that point $g_t$ is an isomorphism onto the normal target $Z_t$. The completed vertex germ is the cone on the fourth Veronese of $\mathbb P^1$, resolved by its vertex blowup. On the two standard charts, the maximal ideal of the vertex pulls back to $\mathcal O(-C)$: the five degree-four generators have a common factor defining the zero section, and one is a generator of that ideal on each chart. For every $n\ge1$ there is an exact sequence
$$0\longrightarrow\mathcal O_C(4n)\longrightarrow\mathcal O_{(n+1)C}
 \longrightarrow\mathcal O_{nC}\longrightarrow0.$$
All higher cohomology of $\mathcal O_C(4n)$ and of $\mathcal O_C$ vanishes, so induction gives
$$H^i(\mathcal O_{nC})=0\qquad(n\ge1,\ i>0).$$
The theorem on formal functions [@stacks-02OC], applied over the local ring of the vertex, and faithful flatness of completion therefore give $R^ig_{t*}\mathcal O=0$ there for $i>0$. It vanishes away from the vertex as well, and proper birationality with normal target gives $g_{t*}\mathcal O=\mathcal O_{Z_t}$. Hence $Rg_{t*}\mathcal O\simeq\mathcal O_{Z_t}$ without assuming a relative contraction before the section ring is constructed.

**Reverse identification.** The stability input is the crepant identity: on each fibre the increased-coefficient log class is $\mu^*(K_Z+\varepsilon\bar W)$, relatively nef and big with special null locus exactly $C$. Extracting and subtracting the effective part gives log canonicity by decreasing an effective boundary, and the actual normal projective flat family has reduced geometrically connected fibres. Inversion of adjunction gives log canonicity after adding the special fibre.
On each fibre of the already constructed extraction $\widehat{\mathcal S}$, the low-weight log class
$$K+\tfrac12C+\varepsilon W'=\varepsilon W'$$
is ample by the numerical descent above. Apply the trait lemma with the identity contractions to a divisible Cartier multiple of this class. Its positive Veronese therefore has finite-free graded pieces with arbitrary base change, degree zero $\mathcal O_T$, and flat relative Proj. The common-regular-log-resolution comparison of @thm:coble-two-pair-arcwise-models identifies this section ring with the actual resolved stable reduction, including its boundary, rather than inferring a family from its special surface: coefficient one is included on the reduced vertical and generic-exceptional support, discrepancy differences are effective, and normality pushes their positive multiples back to the structure sheaf. Its special pair is precisely $(X_0,C/2+\varepsilon W_0')$.

**Forward comparison from the high-weight ring.** Start instead with a resolved stable family over generic $U$ having closed pair $(X_0,C/2+\varepsilon W_0')$. Put
$$D_{\rm inc}=K_{\mathcal X/T}+\tfrac{1+\varepsilon}{2}\mathcal C+\varepsilon\mathcal W'.$$
After passing to a sufficiently divisible Cartier multiple $\mathcal L$, the preceding calculation shows that on each fibre $L_t=g_t^*M_t$, where $g_t$ is the quarter contraction and $M_t$ is the ample invertible multiple of $K_{Z_t}+\varepsilon\bar W_t$. Apply the trait lemma to construct the high-weight relative Proj. The common-resolution calculation of @thm:coble-two-pair-arcwise-models, with coefficient one on the reduced vertical and generic-exceptional support and the generic crepant identity on $C$, identifies that Proj with the **actual contracted stable reduction**, including its boundary, and identifies its special pair with $(Z_0,\varepsilon\bar W_0)$. Arbitrary base change is part of the lemma, not an invocation of ample Serre vanishing on $\mathcal X_t$ or on the null curve $C$. No assertion about all reflexive pluricanonical powers is made.

Every closed normalized graph point above $z$ or $y$ is realized by such an actual generic-$U$ trait after finite base change. The reverse and forward high-Veronese comparisons force its opposite unnormalized class to be respectively $(X_0,C/2+\varepsilon W_0')$ or $(Z_0,\varepsilon\bar W_0)$, in each case a single class. The possible normalized coordinates then lie in a finite normalization fibre, so both $\pi_1^{-1}(z)$ and $\pi_0^{-1}(y)$ are finite schemes. Unibranching and injectivity of normalization are not used.

**The common open comparison.** Let $U_i\subset Y_i$ be the maximal open over which the proper birational projection $\pi_i:G^\nu\to Y_i$ is an isomorphism. Since each $Y_i$ is normal, Stacks Project Lemma 33.17.3(3) [@stacks-0BFP] puts every finite-fibre point proved above in the corresponding $U_i$. In particular, $\pi_1$ is an isomorphism near $z$, so its scheme fibre there is one reduced point $g$. That point lies over $y$, and the forward finite-fibre conclusion puts $g$ over $y$ in $\pi_0^{-1}(U_0)$ as well. Hence
$$V=\pi_0^{-1}(U_0)\cap\pi_1^{-1}(U_1)$$
is an open subset of $G^\nu$ containing every matched graph point above the quarter--ADE endpoints. Its two projections are isomorphisms onto their open images in $Y_{\rm res}$ and $Y_{\rm con}$, so the dense-locus correspondence is an isomorphism on those common open images. All previous Type II/III, other-singularity, reducible/nonnormal, unnormalized-branch, and global limitations remain unchanged.
:::


::: {.proposition #prop:coble-normal-klt-contracted-typei title="Normal klt contracted limits have Type I period monodromy"}
Let $z\in Y_{\rm con}$ be the endpoint of an actual generic-$U$ degree-two trait, with all coefficient traits and finite coefficient extensions allowed by the established complex framework. Write $(Z_0,\varepsilon\bar W_0)$ for its contracted stable pair. If $Z_0$ is geometrically integral, normal and klt **as an underlying surface**, not merely as a weighted pair, then after finite extension the generic canonical K3 cover has potential good reduction. In particular its actual integral K3 VHS has Type I limiting monodromy, so the endpoint cannot be Type II or III.

Consequently, if such an endpoint is genuinely Type II or III and $Z_0$ is geometrically integral and normal, it is strictly log canonical somewhere. Moreover, every strictly log canonical germ lies off $\operatorname{Supp}\bar W_0$. These are necessary restrictions on the remaining geometric search, not constructions of endpoints or assertions that normal Type II/III endpoints exist.
:::

::: {.proof}
Take the actual contracted stable family $\mathcal Z\to T$, with generic point in $U$, and make the finite extensions needed to define its generic cover and trivialization. The generic pair remains in $U$. As in the simultaneous Wahl-extraction argument in the immediately preceding quarter--ADE proof, geometric integrality and normality of both fibres imply normality of the flat total space. The generic relation $2K\sim0$ extends to $2K_{\mathcal Z/T}\sim0$ as an integral Weil divisor: extend a rational function witnessing the generic relation, and use that the sole integral reduced vertical prime is a multiple of the principal special fibre pulled back from the trait. Hence $2K_{\mathcal Z/T}$ is Cartier. All discrete valuations and principal divisors used below are legitimate after these finite extensions.

The generic canonical non-Gorenstein point extends, by properness after finite extension, to a section. Its specialization lies in the closed complement of the relatively Gorenstein locus, which is open for this flat Cohen--Macaulay family. Therefore $Z_0$ also has an index-two point, and every index divides two. Form $\mathcal O_{\mathcal Z}\oplus\omega_{\mathcal Z/T}$, using a trivialization of the second reflexive power. The summands are flat over $T$, and the relative dualizing sheaf commutes with base change by Stacks Lemma 48.23.3 [@stacks-0C0Z]. Multiplication on the special fibre agrees with the canonical index-one-cover multiplication on the normal locus of that fibre, and reflexivity extends this identity over its non-Gorenstein locus, which may consist of several points. The resulting finite cover $\mathcal V\to\mathcal Z$ has generic degree two and is flat **over the trait**, not asserted to be flat of rank two over the singular surface $\mathcal Z$.

Both fibre covers are normal: at an index-two point, the cover is the local index-one cover of CKM Definition 6.8; at an index-one point it is étale. The special cover is connected by the same index-two argument: if it split into two normal degree-one components, each would map birationally to the normal $Z_0$ and hence be isomorphic to it, contradicting a local index-two point. Its dualizing sheaf is trivial by extending the tautological trivialization on the étale locus reflexively.

CKM Propositions 6.8–6.11 determine the local singularities. Definition 6.8 gives the index-one cover, étale in codimension one and with integer discrepancies; Proposition 6.7 supplies the finite-cover discrepancy inequality. Proposition 6.9 identifies log terminal germs with free-in-codimension-one quotients of canonical germs, and Proposition 6.10 says that on surfaces canonical is exactly Du Val. The proof of Proposition 6.11 applies the index-one cover: a log terminal base makes the cover log terminal, whose integral discrepancies are therefore nonnegative and canonical, hence Du Val. At Gorenstein points the same conclusion follows directly because discrepancies are integers. Thus $\mathcal V_\eta$ and $\mathcal V_0$ have only Du Val singularities, with no restriction to the $A_1$ case and no classification imposed on arbitrary klt quotient singularities downstairs.

Flat proper invariance of Euler characteristic gives $\chi(\mathcal O_{\mathcal V_0})=\chi(\mathcal O_{\mathcal V_\eta})=2$, since the generic cover is the canonical K3 surface of the contracted Coble construction, possibly after an $A_1$ contraction. Connectedness and trivial dualizing give $h^0=h^2=1$, so $h^1=0$ on each fibre. An ordinary minimal resolution is crepant at Du Val points and preserves Euler characteristic because these singularities are rational, so its generic and special resolutions are both smooth K3 surfaces. This proves potential good reduction, not merely a central surface invariant.

For the simultaneous step use Wahl, *Simultaneous resolution of rational singularities*. Its introduction defines a simultaneous resolution by requiring each fibre's induced map to be a **minimal** resolution, and states Brieskorn's theorem that the versal deformation of a rational double point resolves simultaneously after a Galois base change, with the Weyl action. This minimality matters: an arbitrary simultaneous RDP resolution of the kind used in @prop:coble-quarter-ade-normalized-fibres need not be minimal, so its fibres need not be K3 surfaces. Pull back the finitely many relevant local versal RDP deformations after one common finite extension and glue the resulting resolutions to the unchanged family away from the Du Val points, as in Wahl's construction. The resulting simultaneous proper smooth resolution, allowed to be an algebraic space, therefore has the ordinary minimal Du Val resolution on each fibre. The preceding computation applies fibre by fibre: each fibre is a smooth K3 surface, with no equivariant resolution required. Consequently the integral $H^2$ local system of the generic family extends with trivial monodromy over the trait. The punctured contracted one-node arc belongs to @thm:coble-equivariant-one-node-boundary, so @thm:coble-boundary-integral-vhs identifies the actual Coble local system and Hodge filtration with the anti-invariant subsystem of this resolved generic K3 family's local system and filtration, rather than with an unrelated birational model. Thus both the full K3 monodromy logarithm and its Coble restriction vanish. AE, *Compact moduli of K3 surfaces*, Theorem 3.13, then distinguishes this from Type II ($N^2=0$ but $N\ne0$) and Type III ($N^3=0$ but $N^2\ne0$), proving Type I after unipotent base change.

Finally, suppose the endpoint is genuinely Type II or III with $Z_0$ geometrically integral and normal. It cannot be klt by the preceding conclusion, although the stable pair is log canonical. Hence some germ of $Z_0$ is strictly log canonical. CKM Proposition 6.12 places such germs exactly among simple elliptic, cusp, or finite quotients of those types. To locate them, note again that $2K_{Z_0}$ is Cartier, while $K_{Z_0}+\varepsilon\bar W_0$ is $\mathbf Q$-Cartier; therefore $\bar W_0$ is $\mathbf Q$-Cartier. If an exceptional divisor $E$ with discrepancy $-1$ has centre a point of $\operatorname{Supp}\bar W_0$, a positive Cartier multiple of $\bar W_0$ vanishes at that centre, so it has strictly positive valuation along $E$. Adding $\varepsilon\bar W_0$ would consequently give discrepancy strictly below $-1$, contrary to log canonicity. The strictly lc germs therefore occur off the effective branch support. This proves only the singularity/branch-support restriction, nothing about existence or classification of nonnormal or reducible endpoints and nothing about the separate zero-degree Type II pushout or the original A7/unpolarized comparison.
:::


::: {.question #qst:coble-resolved-contracted-ksba-comparison title="Boundary comparison of the resolved and contracted KSBA compactifications"}


Research: [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671).

The conditional two-$A_7$ contraction and its root-action obstruction are established in @prop:cusp2-two-a7-cover-model and @rmk:cusp2-two-a7-action-obstruction. The finite reduced-conductor gluing result @prop:coble-reduced-curve-gluing-rigidity, positive-degree four-point transfer @prop:coble-typeii-stable-four-point-conductor, and resolved-constant Type II modulus result @prop:coble-fixed-j-resolved-constant-family further constrain possible fibres. Use these as proved inputs with their stated hypotheses. They do not supply the prescribed effective-root realization and regular action, the normalized component variation inside a fixed Type II $(J,j)$ stratum, the zero-degree or wholly Type III pushouts, or either global graph projection. Those constructions remain part of this full boundary comparison.

@thm:coble-extra-node-normalized-limits and @prop:extra-node-reverse-fibre give actual normalized stable families on every relevant generic-$U$ trait through their extra-node endpoints, with relative-Proj base change and the recovered markings. Both normalized graph fibres over these endpoints are therefore finite. @prop:coble-quarter-ade-normalized-fibres enlarges this conclusion to the entire normal irreducible locus with exactly one $1/4(1,1)$ singularity and otherwise only Du Val singularities, using simultaneous Du Val resolution and specialization of the integral degree-two divisor class through its integral Weil pushforward on the smooth resolution. Its two finite-fibre conclusions also give a common open subset of $G^\nu$ on which both projections are isomorphisms onto their open images. Separately, @prop:coble-normal-klt-contracted-typei proves that an underlying geometrically integral normal klt contracted surface has Type I limiting K3-monodromy: a genuine Type II/III endpoint of that normal irreducible form is strictly lc somewhere off $\operatorname{Supp}\bar W_0$, within CKM Proposition 6.12's simple-elliptic/cusp/quotient classes. This is a necessary search restriction, not an existence assertion. These results identify opposite unnormalized coarse classes, but assert no injectivity of normalization, no unibranching of the unnormalized closures, no construction of Type II/III endpoints, and no globally decided graph projections. The normalized model and relative contractions are supplied by explicit equations, not by a fan label.

Determine the fibres and exceptional loci of both reductions $\phi_i$ and of both normalized-graph projections $\pi_i$. By @prop:coble-normalized-graph-fibre-criterion, determine whether one of $\phi_0,\phi_1$ factors through the other, or construct an integral curve in a fibre of one reduction which the other reduction does not contract. At the trait level this asks for actual traits with equal normalized resolved limits and unequal normalized contracted limits, or vice versa. Construct the relevant components, conductors and gluing involutions using the integral-affine, Kulikov and dlt models, and identify their two stable contractions with the relative log canonical models of @thm:coble-two-pair-arcwise-models. The traitwise section-ring identity compares these constructed models; arithmetic cone labels alone do not determine their fibres. Equalities of normalized coarse-closure points are required; normalization of a special fibre alone does not determine these maps.

The normalized Heegner closure in @cor:coble-polarized-semitoroidal-closures concerns only $Y_{\mathrm{con}}$. Neither the common weighted model nor the section-ring comparison identifies $Y_{\mathrm{res}}$, gives either original compactification as an isomorphism, or proves a semitoroidal comparison for $Y_{\mathrm{res}}$. The normalized arithmetic gluing of @prob:A7 is proved by @thm:coble-semitoroidal-normalized-closure. The remaining direct geometric comparison in @prob:comparison-theorem includes the root-marked ADE/dlt realization with its prescribed regular actions and normal forms; @qst:coble-unpolarized-compactification retains the original unpolarized objective of research#671. In particular this construction does not replace the missing higher-stratum direct modification or prove a morphism between the original two closures.
:::

::: {.corollary #cor:coble-degree-two-ksba-normalization title="Normalization of the degree-two Coble stable-pair closure"}

The finite morphism in @thm:coble-degree-two-compactification(3) is birational, so the normalization of $W_\Delta$ is the normalization of $\bar\Delta$.

:::

::: {.proof}

On the dense locus of @prop:coble-nodal-ksba-specialization, the pair $(Z,\eps\bar W)$ determines the minimal resolution $S$, the exceptional curve $C$, and the strict transform $W$. The equality $W\sim K_S+2h$ of @prop:coble-pair-class(1) recovers $h$ uniquely in the torsion-free group $\Pic(S)$ (the smooth Coble surface is a rational surface). The polarized pair determines its period by @prop:coble-polarized-moduli(2) and @prop:coble-degree-two-space(2). Hence the finite map is generically injective, and in characteristic zero a generically injective finite dominant morphism of integral varieties is birational. The source is normal, which gives the claimed normalization by the universal property of normalization.

:::


::: {.theorem #thm:coble-semitoroidal-normalized-closure title="Normalization of a type IV subdomain closure"}

Let $V\subset V'$ be a rational nondegenerate quadratic subspace of signature $(2,n)$ in signature $(2,n')$, with $n\ge3$. Let $G'$ be an integral congruence arithmetic group on $V'$, and $H$ the image on $V$ of its setwise subdomain stabilizer. Use connected domains and component-preserving actions. Suppose $X=\bD(V)/H\to Y=\bD(V')/G'$ is generically injective. For a semitoroidal compactification $\overline Y^{\mathcal F}$, the normalization $Z$ of the reduced closure of $X$ in it is the semitoroidal compactification of $X$ whose maximal cones are the full-dimensional intersections of the ambient semifan with the cusp subspaces of $V$. The faces and rank-two compatibility data are those of this resulting semifan.

:::

::: {.proof}

Choose an ambient toroidal fan $\mathcal G$ refining $\mathcal F$ by [@AE23, Thm. 5.14]. For each primitive isotropic line $I$ in $V$ the inclusion of cusp spaces is $I^{\perp V}/I\hookrightarrow I^{\perp V'}/I$. Intersect the ambient fan with these subspaces to obtain $\mathcal G_X$. The finite toroidal and minimal maps with these induced cones are supplied by K.-W. Lan, [@Lan22], Proposition 3.4(1)--(5), in Case (1), with the weaker level-inclusion hypothesis of Proposition 3.4. In particular part (4) specifies the induced cones, and part (5) gives finiteness, not just properness, for that choice.

For application to these arithmetic quotients, take a normal neat principal congruence subgroup of the ambient group, preserving the component and with determinant one. Take it sufficiently deep that its subdomain stabilizer acts trivially on the negative definite orthogonal complement of $V$: the integral isometry group of the complementary lattice is finite. The source group on this level is the induced congruence group for the inclusion $\mathrm{SO}(V)\hookrightarrow\mathrm{SO}(V')$ acting identically on the orthogonal complement. This inclusion respects the type IV Shimura data. The rational cusp-space maps are precisely the above inclusions and their rank-two analogues. The rational cones are unchanged on passing to the neat level. Every element of $H$ lifts to the original ambient stabilizer, so the intersection fan is $H$-invariant. The maps descend after composition with the maps to the original targets: invariance under the finite level quotient holds on the dense domain and hence everywhere by separatedness. The descended maps are proper with finite fibres, hence finite. This argument requires neither that the original group be neat nor that the subdomain image be embedded without self-intersections.

The toroidal map $X^{\mathcal G_X}\to\overline Y^{\mathcal F}$ factors through $Z$, by dominance onto the reduced closure and normality of the source. The minimal map $X^{\mathrm{BB}}\to Y^{\mathrm{BB}}$ is finite and generically injective, so $X^{\mathrm{BB}}$ is the normalization of its reduced image. Thus the map from $Z$ to that image factors through $X^{\mathrm{BB}}$. Over the open period locus the same normalization identifies the interior with $X$, and boundary maps to minimal boundary by Lan, Proposition 3.4(1) and the compatibility of the minimal and toroidal maps. We have the sandwich
$
X^{\mathcal G_X}\longrightarrow Z\longrightarrow X^{\mathrm{BB}}
$
extending the identity on $X$. Theorem 5.14 of [@AE23] applies, proving that $Z$ is semitoroidal.

To determine its semifan, use the contracted-curve construction in the proof of that theorem. Let $\tau$ be the codimension-one face between adjacent full-dimensional cones of $\mathcal G_X$. Its relative interior meets the positive cone because $n\ge3$. Denote the real source and ambient cusp spaces by $B\subset B'$, and let $\kappa$ be the ambient semifan cone whose relative interior contains the relative interior of $\tau$. This is well defined by the induced fan and the ambient refinement. On the dense one-dimensional torus of the boundary curve of $\tau$, the cocharacter map to the ambient semitoroidal stratum is
$
B/\operatorname{span}\tau\ \longrightarrow\ B'/\operatorname{span}\kappa.
$
This is the composite of the torus map of Lan, Proposition 3.4(2)--(3), and the torus quotient in [@AE23, Thm. 5.13]. Finite arithmetic quotients and the finite normalization map do not change whether the curve is contracted. The displayed map is zero exactly when $B\subset\operatorname{span}\kappa$. At a relative interior point of $\tau$ the cone $\kappa$ contains a neighborhood in its span; thus this zero condition holds exactly when the two adjacent source cones lie in the same full-dimensional intersection $\kappa\cap B$. The converse follows by taking a neighborhood across their common face. The chambers in each such intersection are connected by these adjacencies: join interior points by a path in the convex intersection inside the positive cone, avoiding codimension-two faces. Local finiteness gives finitely many crossings. Hence the maximal merged cones in the proof of Theorem 5.14 are exactly the full-dimensional intersections. The same theorem supplies the faces, admissibility and rank-two compatibility. This proves the assertion on the normalization without assuming that distinct branches are disjoint in the unnormalized closure.

:::

::: {.corollary #cor:coble-polarized-semitoroidal-closures title="Normalized Coble stable-pair closures"}

The normalization of $\bar Z_P$ in @thm:coble-plane-model-compactification is the semitoroidal compactification for the restricted degree-two K3 ramification semifan. The normalization of $\bar\Delta$ in @thm:coble-degree-two-compactification is the semitoroidal compactification for the restrictions $\mathcal F^k\cap\delta^\perp$, $k=2,3,4,5$, of @thm:coble-pair-semifan.

:::

::: {.proof}

For the plane model take $V=T_\Co\otimes\QQ\subset V'=e_0^\perp\otimes\QQ$. The ambient group contains the discriminant kernel by unimodular gluing, and so is congruence. The stabilizer image and generically injective map are those of @prop:coble-plane-model-space. Algebraicity and the finite minimal extension follow from the neat-level construction in @thm:coble-semitoroidal-normalized-closure. Apply that theorem to the ambient semitoroidal normalization of [@AET23, Thm. 1.2]. The resulting normalized closure maps finitely onto the closure of the stable pairs. On the general double-plane locus the pair determines the minimal resolution and the pullback of the ramification divisor, of class $3e_0$; the Picard group of a smooth K3 is torsion-free, so the polarization $e_0$ is recovered. The polarized period therefore is recovered, by Torelli. The finite map is birational, so it is the normalization of the stable-pair closure.

For the numerical degree-two model use $V=T_\Co\otimes\QQ=\delta^\perp\subset T_\En\otimes\QQ$ and the ambient group $\Gamma_{\En,2}$, which contains the discriminant kernel by unimodular gluing with the identity on $S_\En$ fixing the polarization. The setwise stabilizer of the rational line $\QQ\delta$ sends its primitive vector to $\pm\delta$; the reflection in $\delta$ belongs to $\Gamma_{\En,2}$ and is trivial on its perpendicular, so its stabilizer image is exactly $R_{\gent}$. The interior map is generically injective by @prop:coble-degree-two-space(2) and its referenced normalization. Apply @thm:coble-semitoroidal-normalized-closure with [@AEGS25, Thm. 5.9]. The normalization of $W_\Delta$ is the asserted restricted compactification, and @cor:coble-degree-two-ksba-normalization identifies it with the normalization of $\bar\Delta$. Both assertions concern arithmetic compactifications; neither asserts that the actual geometric family monodromy equals a stabilizer image.

:::


The published theorem for a fixed curve of genus at least $2$ does apply to the K3 cover of a surface with a degree-$2$ polarization, for a second involution.
The K3 cover of a surface of @prop:coble-quarter-singularity is the minimal resolution of a double cover of $\PP^1\times\PP^1$ branched along a curve of bidegree $(4,4)$ with one node. Such resolutions, with the covering involution, form the family of type $(3,3,1)$: it is the $(+1,+1)$-move from $(2,2,0)$, on which the fixed curve of genus $9$ acquires a node and the fixed curve of the limit has genus $8$ [@AE22, Lemma 4.10, arXiv v2 p. 19].
So [@AEH24, Thm. 3.24, arXiv v2 p. 14] holds for that family, of dimension $17$. Its hypothesis fails for $\sigma$ itself, whose fixed curve $\bar C$ is rational.

::: {.proposition #prop:coble-polarized-actual-period-loci title="The two arithmetic covers and their actual smooth loci"}

Fix a connected period domain $D=D^+(T_\Co)$, set $G=\Orth^+(T_\Co)$, $H_A=R_{\gent}\cap G$ and $H_P=\Gamma_P\cap G$. Use the compatible markings of @thm:gamma-co-is-the-stack-monodromy. Then the unmarked and degree-two universal monodromy images are $G$ and $H_A$, respectively. The two arithmetic forgetful maps
$$
D/H_P\longrightarrow D/G,\qquad D/H_A\longrightarrow D/G
$$
are finite of degrees $12\,951\,552$ and $67\,456$, respectively. On the degree-two side their restriction over the classical Coble period locus is the exact degree-two period space, including the special Picard loci at which the actual nef polarization is defined; for the wider smooth moduli problem the corresponding restriction is over the complement of the anti-invariant root arrangement. On the plane side the actual ten-nodal presentation has period space the quotient of the nodal-sextic arrangement complement by $H_P$. Its map is the restriction of the indicated arithmetic map, not in general the whole preimage of the classical locus. On a nonempty Zariski open of the unpolarized period quotient, the plane map is finite of the full stated degree.

The normalized closures in @cor:coble-polarized-semitoroidal-closures are compactifications of these actual period spaces as dense open loci, in the sense that they contain these loci via their period maps and have the indicated full arithmetic quotients as open subvarieties. Their extra interior arithmetic points need not correspond to smooth Coble surfaces with the specified structures. They are normalizations of closures of KSBA stable-pair loci, not assertions of an equivalence of the actual unpolarized stack with a moduli stack of stable pairs.

:::

::: {.proof}

The actual group identifications are @thm:gamma-co-is-the-stack-monodromy. The two full arithmetic groups contain the discriminant kernel by @prop:coble-polarized-moduli(1). That kernel contains a component-reversing isometry, the reflection in the positive norm-two generator of $T_\Co=\langle2\rangle\oplus E_{10}(2)$: it is minus the identity on the first factor, acts trivially on its order-two discriminant group and on the second factor, and reverses the orientation of a positive two-plane containing the generator. Thus restricting both ambient and covering groups to the stabilizer of $D$ leaves their indices unchanged. Since both covering groups contain the projectively trivial subgroup $\{\pm\id\}$, these indices are their generic covering degrees. Arithmetic finiteness is the finite-index quotient construction; the indices were computed in @prop:coble-plane-model-space(1) and @prop:coble-degree-two-space(2).

The exact degree-two loci, their saturation as preimages under $D/H_A\to D/G$, and Torelli on the actual isomorphism classes are @lem:d2-degree-two-base and @thm:coble-degree-two-torelli. In particular this uses the actual nef class, not a condition merely on a discriminant-group element. For the plane model, the group of the effective unlabelled presentation in [@YZZ25, Theorem 3.4 and Propositions 6.5--6.6] is precisely $H_P$: the gluing computation of @prop:coble-plane-model-space(1) fixes $e_0$ and permutes the ten perpendicular root classes up to signs, and the plane-period computation in @thm:gamma-co-is-stable identifies its positive restriction. The actual cover presentation has the same period space by @lem:d2-unpolarised-family and the projective monodromy computation there. The nodal locus is a nonempty algebraic open in this arithmetic quotient, by the arrangement-complement description in Yu--Zheng--Zhong, arXiv:2505.16727, Theorem 3.4 (p. 8), its proof and Remark 3.10 (p. 11), where the quotient of the excluded arrangement is a divisor. This uses the primitive closure of the invariant lattice for the irreducible ten-nodal type, not a claim that the number of nodes alone determines that lattice for reducible sextics. Its complement has closed image under the finite arithmetic forgetful map, of smaller dimension. Removing this image gives a nonempty open over which all sheets are actual ten-nodal presentations. No assertion of finiteness over every classical special point follows from this argument.

The actual period spaces contain the Picard-general points of their respective arithmetic quotients, by the marked-family construction and the two polarization computations. Hence the actual plane and degree-two loci have the same reduced closures as the arithmetic Noether--Lefschetz and Heegner loci used in the two compactification constructions. The plane stable pair at a nodal point recovers its degree-two quasipolarized K3 resolution and the ten exceptional curves: in the double plane their singularities are exactly ten $A_1$ points. The invariant sublattice is the primitive closure of the span of the hyperplane class and these ten roots, so any other preimage branch of the same ten-nodal period has the same invariant sublattice. The plane normalization is thus injective on that locus. The actual degree-two stable-pair closure is compared on its dense open by @prop:coble-nodal-ksba-specialization and @cor:coble-degree-two-ksba-normalization. Normalization of a reduced irreducible closure depends only on the closure, not on the choice of its dense open. The normalized closures are those of @cor:coble-polarized-semitoroidal-closures, which include the full arithmetic interior by @thm:coble-semitoroidal-normalized-closure. This proves the assertion about compactifications of the actual loci; the counterexample in @lem:d2-degree-two-base(4) prevents interpreting every point of the full Heegner locus as a smooth degree-two Coble pair.

:::

## What the covers give for the unpolarized space

::: {.proposition #prop:coble-bb-finite title="The Baily--Borel compactifications"}

Let $\Gamma'\iscontainedin\Orth(T_\Co)$ be a subgroup that contains $\ker\rho$. Then the covering $\bD(T_\Co)/\Gamma'\to F^{\mathrm{un}}_\Co$ extends to a finite morphism of the Baily--Borel compactifications.
:::

::: {.proof}

Put $\Gamma=\Orth(T_\Co)$ and $N=\ker\rho$, a normal subgroup of finite index (@def:index), and for a group (@def:group) $G$ between $N$ and $\Gamma$ let $A(G)$ be the graded ring of $G$-automorphic forms on $\bD(T_\Co)$.
The Baily--Borel compactification of $\bD(T_\Co)/G$ is the projective spectrum of $A(G)$, the forms of degree (@def:graded-object) $k$ being the sections of the $k$-th power of an ample line bundle on it [@Loo02, Thm. 2.4], as in the proof of @cor:looijenga-empty-arrangement. So $A(G)$ is a finitely generated (@def:module-subcategories) algebra.
The finite group $\Gamma/N$ acts on $A(N)$ with ring of invariants $A(\Gamma)$, so $A(N)$ is a finite module over $A(\Gamma)$, and so is its subring $A(\Gamma')$.
A finite extension of graded rings induces a finite morphism of projective spectra, and on $\bD(T_\Co)/\Gamma'$ it is the covering.
:::

A semitoroidal compactification of $\bD(T_\Co)/\Gamma'$ maps to its Baily--Borel compactification (@cor:toroidal-to-baily-borel), and so to that of $F^{\mathrm{un}}_\Co$.
A $\Gamma'$-admissible semifan $\mcf'$ is the restriction of an $\Orth(T_\Co)$-admissible semifan exactly when $g(\mcf'_I)=\mcf'_{gI}$ for every $g\in\Orth(T_\Co)$ and every primitive isotropic line $I$; then it defines a semitoroidal compactification of $F^{\mathrm{un}}_\Co$ (@def:semitoroidal-compactification), and the compactification of the cover maps finitely onto it. Call $\mcf'$ *$\Orth(T_\Co)$-invariant* in that case.

::: {.theorem #thm:coble-symmetrized-compactification title="Semitoroidal descent using all conjugate polarizations"}

Use one connected component $D$ of the Coble period domain and let $\Gamma$ be the component-preserving subgroup of $\Orth(T_\Co)$. Write $X_G=D/G$ for a finite-index subgroup $G$ of $\Gamma$. Take either normalized polarized compactification $Y_H$ from @cor:coble-polarized-semitoroidal-closures, at $H=\Gamma_P$ or $R_{\gent}$ intersected with $\Gamma$, with semifan $\mathcal F_H$. Then there is a normal projective semitoroidal compactification of $X_G$ whose maximal cones are the full-dimensional intersections of cones of the finite collection of translated semifans
$
\{g\mathcal F_H:g\in G/(G\cap H)\}.
$
The faces and rank-two compatibility data are those of this common refinement. This applies in particular to $D/\Gamma_\Co$ with $\Gamma_\Co=\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy, the universal monodromy of the unpolarized cover stack $\mathcal K^{\mathrm{an}}$ (@def:gamma-co-groups(1)), which is the full unpolarized arithmetic quotient on one component. It does not require that either original polarized semifan be invariant under $G$.

:::

::: {.proof}

Put $N=\bigcap_{g\in G}g(G\cap H)g^{-1}$, the finite-index normal core. For each left coset $g(G\cap H)$ define $p_g:X_N\to X_H$ by $[x]\mapsto[g^{-1}x]_H$. The map is independent of the coset representative, and normality of $N$ makes it well defined. Let $Z_N$ be the normalization of the reduced graph closure
$
X_N\longrightarrow X_N^{\mathrm{BB}}\times\prod_{g(G\cap H)}Y_H,\qquad
[x]\longmapsto\bigl([x],(p_g([x]))_g\bigr).
$
Over the open $X_N$ the graph is closed because the factors are separated, and is isomorphic to the normal variety $X_N$. Hence $Z_N$ contains $X_N$ as an open dense subset and maps to $X_N^{\mathrm{BB}}$. It is projective since the product is projective and normalization is finite.

Choose a toroidal fan refining $\mathcal F_H$ [@AE23, Thm. 5.14]. Take the common intersection refinement $\mathcal T$ of its finitely many $G$-translates on the common level $N$. This rational polyhedral fan has full support, is locally finite and $G$-invariant. For admissibility, one may first choose a common admissible refinement of the finite collection at a neat finite-index level, using the standard common refinement of toroidal fans (Lan, [@Lan22], Proposition 4.10 in the same-domain case). Every cone of the intersection fan contains a cone of that finer fan of the same dimension with relative interior in its own relative interior. Finiteness of the finer fan's orbits therefore gives finiteness of the intersection fan's orbits. For a noncongruence finite-index $G$ the same argument can be made in the congruence ambient group: include all translates by $\Gamma$ of a toroidal refinement for $H$, then use its $\Gamma$-invariant common refinement on every subgroup of finite index. The level changes do not change the rational cones.

The toroidal compactification $X_N^{\mathcal T}$ maps to all factors $Y_H$ by the toroidal refinement, translation, the finite-level quotient with unchanged fan (Lan, Proposition 3.4(5) in the same-domain case, or the arithmetic toroidal charts), and semitoroidal contraction [@AE23, Thm. 5.13]. These maps together with the minimal map dominate the graph closure and factor through $Z_N$ by normality. The group $G/N$ acts on the product by its action on the minimal factor and permutation of the other factors, since $p_g(kx)=p_{k^{-1}g}(x)$. The closure and its normalization are invariant. The quotient $Z_G=Z_N/(G/N)$ is normal and projective, with open $X_G$; projectivity follows by tensoring the translates of an ample line bundle and descending a sufficiently divisible power. All maps are equivariant by separatedness, since they are equivariant on $X_N$. The finite-level toroidal quotient with the same $G$-invariant fan is $X_G^{\mathcal T}$, by the local arithmetic quotient construction. Thus
$
X_G^{\mathcal T}\longrightarrow Z_G\longrightarrow X_G^{\mathrm{BB}}
$
extends the identity, and [@AE23, Thm. 5.14] proves that $Z_G$ is semitoroidal.

To determine the cones, use the proof of Theorem 5.14 on $X_N^{\mathcal T}\to Z_N$. A Type III boundary curve from a codimension-one face is contracted if and only if every graph coordinate is constant on it, since the minimal coordinate is constant and normalization is finite. In a given coordinate $g$ this is exactly the condition that the adjacent chambers lie in the same cone of $g\mathcal F_H$: it is the one-dimensional torus calculation of @thm:coble-semitoroidal-normalized-closure with equal source and target cusp spaces. The simultaneous condition merges exactly the chambers in the full-dimensional intersections in the statement. Each such intersection is convex, so the same path-through-adjacent-chambers argument proves that it is a single merged cone. Finite quotient by $G/N$ does not change contraction of curves and identifies precisely the $G$-orbits of boundary strata. Theorem 5.14 supplies the compatible rank-two data. This proves the claimed refinement.

When $H\subseteq G$ and the original semifan already is $G$-invariant, the result is the compactified finite forgetful map for that same semifan. Otherwise the construction is a common refinement, not a quotient of the original polarized compactification by a group acting on that compactification. It yields a finite cover $Z_N\to Z_G$ and maps $Z_N\to Y_H$ recording the individual polarized limits.

The resulting compactification is a coarse construction recording all these polarized limits. It is not a KSBA moduli space of pairs with a single functorially chosen polarizing divisor on the unpolarized surface: even a finite orbit of big classes under its automorphism group is excluded by @thm:coble-invariant-classes. Neither the normalization nor the finite quotient proves existence of a descended universal stable pair. This is the distinction between a compactification constructed from polarized KSBA spaces and a KSBA compactification of the unpolarized moduli stack itself.

:::

::: {.proposition #prop:coble-degree-two-semifan-not-invariant title="The semifans of the degree-$2$ structure are not invariant"}

Let $\mcf_A$ be the collection of the semifans $\mcf^{k}\intersect\delta^{\perp}$, $k=2,3,4,5$, of @thm:coble-pair-semifan at the four $0$-cusps of $\bD(T_\Co)/R_{\gent}$.
Then $\mcf_A$ is not $\Orth(T_\Co)$-invariant.
:::

::: {.proof}

The primitive (@def:primitive-embedding) isotropic vectors (@def:isotropic-subspace) of $T_\Co$ form one orbit (@def:group-orbit) of $\Orth(T_\Co)$ (@thm:unpolarized-cusps), so an element $g$ carries the cusp over $k=2$ to the cusp over $k=5$, and it induces an isometry of their boundary lattices.
If $\mcf_A$ were invariant, this isometry would carry $\mcf^2\intersect\delta^{\perp}$ to $\mcf^5\intersect\delta^{\perp}$.
By @thm:coble-pair-semifan(3) the first is a fan and the second is not, and the image of a fan under an isometry is a fan.
:::

::: {.remark #rmk:coble-plane-model-invariance-open title="The plane model: invariance is not decided"}

The five $0$-cusps of $\bD(T_\Co)/\Gamma_P$ (@prop:coble-plane-model-space(3)) lie over the one $0$-cusp of $F^{\mathrm{un}}_\Co$ (@thm:unpolarized-cusps) and over the one $0$-cusp of $F_2$ [@AE23, Ex. 9.20, arXiv v3 p. 33].
The semifan that the restriction statement of @rmk:coble-plane-model-semitoroidal assigns to each of them is the intersection of the semifan of [@AET23, §4D, arXiv v3 p. 26], a decomposition of the positive cone of $U\oplus E_8^2\oplus A_1$, with the subspace spanned by the boundary lattice of $T_\Co$ at that cusp.
These five intersections have not been computed, and whether they are carried to one another by $\Orth(T_\Co)$ is not known.
The comparison that @prop:coble-degree-two-semifan-not-invariant makes for the degree-$2$ structure is the one to make.
:::

::: {.remark #rmk:coble-unpolarized-what-remains title="What is defined on the unpolarized space"}

On $F^{\mathrm{un}}_\Co$ the following are defined without a polarization: the Baily--Borel compactification, and the toroidal compactification for the Coxeter fan at its one $0$-cusp (@thm:coble-coxeter-semifan), which is invariant under the full isometry group of the boundary lattice.
No interpretation of that toroidal compactification by stable pairs is known; the marking that a generalized Coxeter semifan needs is the missing datum of @warn:coble-marking, and by @prop:coble-degree-two-semifan-not-invariant the degree-$2$ structure supplies a nonconstant collection of restricted semifans over the one cusp. At the cusp over $k=2$ the semifan of the degree-$2$ structure is the coarsening of this Coxeter fan by one irrelevant wall (@thm:coble-pair-semifan(1) and (2)).

For the actual cover-retaining unpolarized stack, @thm:gamma-co-is-the-stack-monodromy gives $\Gamma_\Co=G=\Orth^+(T_\Co)$. Its arithmetic quotient $\fco=D/G$ is the same arithmetic variety as $F^{\mathrm{un}}_\Co$ (the other component is exchanged by the reflection described in @prop:coble-polarized-actual-period-loci). Its arithmetic Baily--Borel boundary is the one line and one plane orbit of @thm:o2-positive-parabolic-families, with one flag orbit, not the boundary of the stable discriminant-kernel quotient. The actual degree-two arithmetic quotient has four line, seven plane and thirteen flag orbits by the same theorem. The period loci need not be the full arithmetic quotients.

The maps of arithmetic quotients go **from** the two polarized quotients to $\fco$, of degrees $12\,951\,552$ and $67\,456$ by @prop:coble-polarized-actual-period-loci. Their Baily--Borel extensions are finite. The normalized polarized stable-pair closures do not supply finite representable covers of the actual unmarked moduli stack, by @thm:coble-finite-stack-cover-obstruction. In particular neither a finite arithmetic cover nor a finite set of conjugate limits provides a canonical big and nef divisor on each unmarked object. For the effective plane presentation the chosen integral lift of projective monodromy can affect the central sign, but not its arithmetic period quotient or unoriented cusp orbits; for the universal unmarked stack the group itself is computed independently of this choice.

Applying @thm:coble-symmetrized-compactification with this $G$ to either normalized polarized stable-pair closure constructs a projective semitoroidal compactification of $\fco$ recording the conjugate polarized limits on a common normal level. The noninvariance result for degree two precludes simply descending its original semifan unchanged. In the plane case the invariance of the five restricted cusp semifans remains undecided; the common-refinement construction does not require it. This answers what the normalized polarized closures supply at the level of coarse period varieties. It is not an assertion of the existence of a descended unpolarized universal stable pair, nor a classification of the stable limits or an identification of the two polarized refinements.

The question of @qst:coble-n-polarizing-divisor has, for $n=1$, the following answer: a divisor $R+a\,f^*H$ with $H$ ample depends on the class $H$, no class $H$ is invariant (@thm:coble-invariant-classes), and for the hyperplane class of a plane model the divisor $\bar C+\sum_if^*E_i$ is the ramification divisor of the double plane (@thm:coble-plane-model-compactification(1)).
:::
