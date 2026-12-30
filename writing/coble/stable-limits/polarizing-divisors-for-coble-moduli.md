# Polarizing divisors for the moduli of Coble surfaces {#sec-coble-polarizing-divisors}

A @{term:def:ksba-compactification/ksba-compactification} of a moduli space of K-trivial surfaces is the closure of a space of pairs $(X,\eps R)$, so it needs a @{term:def:numerical-polarization/polarizing} divisor $R$ on each surface (@def:ksba-compactification).
In the [sources]{.other-sense} the divisor is a *[canonical]{.other-sense} choice*: a rational section of the [projective]{.other-sense} bundle of a relatively big and @{term:def:nef-cone/nef} line bundle over the moduli stack, equivalently an @{term:def:ample-line-bundle} divisor on the generic surface [@AE23, Def. 6.1, arXiv v3 p. 16], or an algebraically varying big and @{term:def:nef-cone/nef} divisor defined over a Zariski dense subset of the moduli space [@AEH24, Def. 3.3, arXiv v2 p. 8].
A polarized object retains a chosen @{term:def:ample-line-bundle/ample-line-bundle} or class, and its automorphisms preserve that choice. A divisor assigned canonically to an unpolarized object is preserved by every automorphism of that object.

## The surface and its automorphisms

::: {.notation #not:coble-polarizing-setting title="The surface, its K3 cover and the level-two group" defines="$\bar C$; s-co|$S_\Co$; e-0|$e_0$; lambda|$\Lambda$; x-a|$x_A$; c-lambda|$\mathcal C_\Lambda$; level-two group; gamma-2|$\Gamma_2$"}

On this page $S = \Bl_{p_1,\dots,p_{10}}\PP^2$, the classes $H, E_1,\dots,E_{10}$ and the @{term:not:coble-ten-point-blowup/k3-double-cover} $f\colon X\to S$ are as in @not:coble-ten-point-blowup, where $p_1,\dots,p_{10}$ are the nodes of an @{term:def:irreducible-closed-subset/irreducible} rational plane sextic $B$ [@DK13, §3, arXiv v1 p. 5].
The curve $C\iscontainedin S$ is the @{term:def:strict-transform/proper-transform} of $B$. It is the only member of $\abs{-2K_S}$, it is a smooth rational curve, and $C = -2K_S$ in $\Pic(S)$, so $C^2 = -4$ (@lem:coble-boundary-self-intersection, @prop:canonical-perp-is-e10).
The @{term:def:endomorphism-monoid/involution} $\sigma$ is the covering @{term:def:endomorphism-monoid/involution} of $f$, and $\bar C\definedas f^{-1}(C)$ is its fixed curve, a $(-2)$-curve with $f^*C = 2\bar C$ (@prop:coble-k3-cover).
The @{term:def:lattice/lattice} $S_\Co\definedas f^*\Pic(S)$ is the @{term:def:invariant_coinvariant_lattices/invariant-lattice} $H^2(X,\ZZ)^{\sigma}$, it is isometric to $\latI_{1,10}(2)$, and $T_\Co$ is its @{term:def:orthogonal-complement/orthogonal-complement} in $H^2(X,\ZZ)$ (@prop:coble-invariant-lattice; [@DK13, (3.7), arXiv v1 p. 5]).
Put $e_0\definedas f^*H$.

Put $\Lambda\definedas K_S^{\perp}\iscontainedin\Pic(S)$.
Then $\Pic(S) = \ZZ K_S\perp\Lambda$ and $\Lambda\cong E_{10}$ (@prop:canonical-perp-is-e10 and its proof).
For an @{term:def:ample-line-bundle/ample-class} $A$ on $S$ put $x_A\definedas A+(A\cdot K_S)K_S$. Then $x_A\cdot K_S = 0$ and $x_A^2 = A^2+(A\cdot K_S)^2>0$, because $K_S^2=-1$.
Let $\mathcal C_\Lambda$ be the connected component of $\theset{x\in\Lambda\tensor\RR\st x^2>0}$ that contains the classes $x_A$. The @{term:def:ample-cone} of $S$ is connected, so there is one such component.
The @{term:not:coble-polarizing-setting/level-two-group} of $\Lambda$ is
$$
\Gamma_2\definedas\theset{g\in\Orth(\Lambda)\st g(\mathcal C_\Lambda)=\mathcal C_\Lambda,\ g(x)-x\in 2\Lambda\ \text{for all } x\in\Lambda}.
$$
:::

::: {.definition #def:picard-general-coble title="Picard-general Coble surface" defines="Picard-general"}

The surface $S$ of @not:coble-polarizing-setting is @{term:def:picard-general-coble} if $\Pic(X) = f^*\Pic(S)$.
:::

@{term:def:picard-general-coble} surfaces exist, and their @{term:def:period-map/periods} are dense.
The @{term:def:period-map/periods} of the surfaces $X$ fill an open subset of $\bD(T_\Co)/\Orth(T_\Co)$ [@DK13, Prop. 3.2, arXiv v1 p. 5].
The @{term:def:lattice/lattice} $S_\Co$ is @{term:def:saturation/primitive}, so $\Pic(X)\neq S_\Co$ exactly when the @{term:def:period-map/period} of $X$ is @{term:def:orthogonal-complement/orthogonal} to a nonzero vector of $T_\Co$, and the @{term:def:period-map/periods} with that property form a countable union of proper @{term:def:closed-analytic-subset/closed-analytic-subsets} of $\bD(T_\Co)$.

::: {.lemma #lem:coble-k3-negative-curves title="Curves of negative square on the K3 cover, and the classes orthogonal to the canonical class"}

Let $S$ be @{term:def:picard-general-coble}.

1. An @{term:def:irreducible-closed-subset/irreducible} curve $D\iscontainedin X$ with $D^2<0$ is $\bar C$ or $f^*E$ for a $(-1)$-curve $E\iscontainedin S$.
2. For every $(-1)$-curve $E\iscontainedin S$ and every $x\in\mathcal C_\Lambda$ one has $x\cdot E>0$.
3. For every $x\in\mathcal C_\Lambda$ the class $f^*x$ is @{term:def:nef-cone/nef} with $(f^*x)^2>0$, and $\bar C$ is the only @{term:def:irreducible-closed-subset/irreducible} curve $D$ with $f^*x\cdot D = 0$.
4. $S$ has no $(-2)$-curve.
:::

::: {.proof}

(1) By @{term:not:divisor-adjunction/adjunction} on the @{term:def:k3-surface/k3-surface} $X$, $D^2 = 2p_a(D)-2\ge-2$, so $D$ is a $(-2)$-curve.
Its class lies in $\Pic(X) = f^*\Pic(S)$, on which $\sigma$ acts trivially, so $\sigma(D)$ and $D$ have the same class, $D\cdot\sigma(D) = D^2<0$, and $\sigma(D) = D$.
If $\sigma$ is the identity on $D$ then $D$ lies in the fixed locus of $\sigma$, and $D=\bar C$.
Otherwise put $E\definedas f(D)$. Then $f^{-1}(E) = D\cup\sigma(D) = D$, and $f$ is unramified at the generic point of $D$, so $f^*E = D$ and $2E^2 = (f^*E)^2 = -2$, that is $E^2=-1$.
The curve $E$ is @{term:def:irreducible-closed-subset/irreducible} and is not $C$, so $K_S\cdot E = -\tfrac12 C\cdot E\le0$. @{term:not:divisor-adjunction/initial-adjunction} on $S$ gives $2p_a(E)-2 = -1+K_S\cdot E$, so $K_S\cdot E$ is [odd]{.other-sense} and at least $-1$; hence $K_S\cdot E=-1$ and $p_a(E)=0$. So $E$ is a $(-1)$-curve.

(2) Put $E'\definedas E-K_S$. Then $E'\cdot K_S = -1+1 = 0$, so $E'\in\Lambda$, and $E'^2 = -1+2-1 = 0$. The class $E'$ is not zero, because $E$ is effective and $K_S$ is not.
For $x\in\Lambda\tensor\RR$ one has $x\cdot E = x\cdot E'$.
The @{term:def:lattice/lattice} $\Lambda$ has @{term:def:signature} $(1,9)$, so no vector of positive square is @{term:def:orthogonal-complement/orthogonal} to a nonzero @{term:def:isotropic-subspace/isotropic-vector}: the form would be @{term:def:calculus-real-positivity} on their span, of dimension $2$, and that span would meet a @{term:def:definiteness/negative-definite} subspace of dimension $9$.
So $x\mapsto x\cdot E'$ has no zero on the connected set $\mathcal C_\Lambda$.
At $x_A$ its value is $A\cdot E+(A\cdot K_S)(K_S\cdot E) = A\cdot E+\tfrac12A\cdot C>0$.

(3) One has $f^*x\cdot\bar C = x\cdot C = -2x\cdot K_S = 0$ and $f^*x\cdot f^*E = 2x\cdot E>0$ by (2), and $(f^*x)^2 = 2x^2>0$.
The class $f^*A$ is @{term:def:ample-line-bundle} and $f^*x_A\cdot f^*A = 2(A^2+(A\cdot K_S)^2)>0$, so $f^*x_A$ lies in the component $\mathcal C_S$ of the @{term:not:reflection-groups-sign-convention/positive-cone} of $\Pic(X)\tensor\RR$ that contains the @{term:def:ample-cone} (@lem:k3-positive-cone-component); $f^*\mathcal C_\Lambda$ is connected, so it lies in $\mathcal C_S$.
A class of $\mathcal C_S$ that is nonnegative on every $(-2)$-curve is @{term:def:nef-cone/nef} (see [@AE22, §4D, arXiv v2 p. 17]), and by (1) the $(-2)$-curves are $\bar C$ and the curves $f^*E$. So $f^*x$ is @{term:def:nef-cone/nef}.
If $D$ is @{term:def:irreducible-closed-subset/irreducible} with $f^*x\cdot D=0$, then $D^2<0$ by the Hodge [index]{.other-sense} theorem, and by (1) and the two @{term:def:intersection-number-divisor-curve/intersection-numbers} $D=\bar C$.

(4) Let $G\iscontainedin S$ be a $(-2)$-curve. Then $G\neq C$ and $K_S\cdot G = 0$, so $G\cdot C = 0$ and $f$ is unramified over $G\cong\PP^1$. So $f^{-1}(G)$ is a disjoint union of two curves that $\sigma$ exchanges, each of square $-2$. By the proof of (1) every @{term:def:irreducible-closed-subset/irreducible} curve of negative square on $X$ is preserved by $\sigma$, which is a contradiction.
:::

::: {.lemma #lem:coble-hodge-isometries title="The Hodge isometries of the transcendental lattice"}

Let $S$ be @{term:def:picard-general-coble}. Then the @{term:def:group/group} $G_X$ of Hodge isometries of $T_X = T_\Co$ (@not:k3-automorphism-data) is $\theset{\pm\id}$, and $\sigma_*$ acts on $T_X$ as $-\id$.
:::

::: {.proof}

Let $g\in G_X$ and let $\omega$ span $H^{2,0}(X)$.
The isometry $g$ @{term:def:group-orbit/preserves} the real plane $(H^{2,0}\oplus H^{0,2})\intersect(T_X\tensor\RR)$, on which the form is @{term:def:definiteness/positive-definite}, and its @{term:def:orthogonal-complement/orthogonal-complement} in $T_X\tensor\RR$, on which the form is @{term:def:definiteness/negative-definite}. So $g$ lies in a compact @{term:def:group/group} and in the discrete @{term:def:group/group} $\Orth(T_X)$, and has finite order.
Let $g\omega = \zeta\omega$, with $\zeta$ a @{term:def:primitive-root-of-unity/primitive} $m$-th root of unity, and let $K\iscontainedin T_X\tensor\QQ$ be the @{term:def:kernel-cokernel} of $\Phi_m(g)$, for $\Phi_m$ the $m$-th cyclotomic polynomial.
Eigenvectors of an isometry for the eigenvalues $\mu,\mu'$ are @{term:def:orthogonal-complement/orthogonal} unless $\mu\mu'=1$, so the sum $K'$ of the @{term:def:kernel-cokernel/kernels} of the other cyclotomic factors is @{term:def:orthogonal-complement/orthogonal} to $K$ and to $\omega$.
The integral classes of $K'$ are then of type $(1,1)$, so they lie in $\Pic(X)\intersect T_X = 0$.
Hence $K = T_X\tensor\QQ$, the [characteristic]{.other-sense} polynomial of $g$ is a power of $\Phi_m$, and $\varphi(m)$ divides $\rank T_X = 11$.
Since $\varphi(m)$ is [even]{.other-sense} for $m>2$, this gives $m\in\theset{1,2}$ and $g=\pm\id$.

The @{term:def:endomorphism-monoid/involution} $\sigma_*$ has @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S_\Co$ (@prop:coble-invariant-lattice), which meets $T_X$ in $0$. So $\sigma_*$ has no nonzero fixed vector in $T_X$, and it is $-\id$ there.
:::

::: {.proposition #prop:coble-automorphisms title="The automorphism groups of a Picard-general Coble surface and of its K3 cover"}

Let $S$ be @{term:def:picard-general-coble}, and identify $\Pic(X)$ with $\Pic(S)(2) = (\ZZ K_S\perp\Lambda)(2)$ through $f^*$.

1. The map $\varphi\mapsto\varphi_*|_{\Pic(X)}$ has @{term:def:kernel-cokernel} $\theset{\id,\sigma}$, and its @{term:def:codomain-of-a-map/image} is the @{term:def:group/group} $A_1 = P_S\intersect\widetilde\Orth(\Pic(X))$ of @cor:k3-aut-projection-kernels. So $\Aut(X)\cong A_1\times\generators{\sigma}$.
2. $A_1 = \theset{\id_{\ZZ K_S}\perp g\st g\in\Gamma_2}$.
3. Every automorphism of $X$ @{term:def:commutative-diagram/commutes} with $\sigma$, and $\Aut(S)\cong\Aut(X)/\generators{\sigma}\cong\Gamma_2$. The @{term:def:group/group} $\Aut(S)$ fixes $K_S$ and acts on $\Lambda$ through $\Gamma_2$.
4. $\Gamma_2$ has finite @{term:def:index} in $\Orth(\Lambda)$.
:::

::: {.proof}

For the @{term:def:unnodal-coble-point-set/unnodal-coble-surfaces} the inclusion $\Aut(S)\supseteq W_{10}(2)$, with $W_{10}(2)$ the subgroup of the @{term:def:weyl-group} of $E_{10}$ that acts trivially on $E_{10}/2E_{10}$, is [@CD12, Thm. 3.5, arXiv v2 p. 20], and the equality for a general surface is stated in [@CD12, Remark after the proof of Thm. 3.5, arXiv v2 p. 24].


(1) By @thm:k3-aut-fibre-product, $\varphi\mapsto(\varphi_*|_{\Pic(X)},\varphi_*|_{T_X})$ is an @{term:def:isomorphism-of-objects/isomorphism} from $\Aut(X)$ onto the @{term:def:base-scheme/fibre-product} $P_S\times_QG_X$.
By @lem:coble-hodge-isometries, $G_X=\theset{\pm\id}$. The @{term:def:group/group} $A_{T_X}$ is $2$-elementary, so $-\id$ acts trivially on it and $b(\pm\id)=1$.
The @{term:def:base-scheme/fibre-product} is therefore $\ker a\times\theset{\pm\id} = A_1\times\theset{\pm\id}$, and $\sigma$ is the element $(\id,-\id)$ by @lem:coble-hodge-isometries.

(2) *The inclusion $\supseteq$.* Let $g'\in\Gamma_2$ and $g\definedas\id_{\ZZ K_S}\perp g'$.
The @{term:def:metric-dual/dual-lattice} of $\Pic(X) = \Pic(S)(2)$ is $\tfrac12\Pic(X)$, so $A_{\Pic(X)}\cong\Pic(S)/2\Pic(S)$, and $g$ acts trivially on it. So $g\in\widetilde\Orth(\Pic(X))$.
It remains to show that $g$ @{term:def:group-orbit/preserves} $\Amp(X)$.
Let $\Delta$ be the set of classes of square $-2$ in $\Pic(X)$. A *chamber* is a connected component of the complement in $\mathcal C_S$ of the hyperplanes $\delta^{\perp}$, $\delta\in\Delta$, and $\Amp(X)$ is a chamber (@cons:chamber-cone).
For $\delta\in\Delta$, Riemann--Roch on the @{term:def:k3-surface/k3-surface} gives $\chi(\OO_X(\delta))=2+\delta^2/2=1$; Serre duality implies $h^0(\delta)+h^0(-\delta)\ge1$. Both signs cannot be effective because an @{term:def:ample-line-bundle/ample-class} pairs strictly positively with any nonzero effective divisor. Thus exactly one sign is effective.

Let $x\in\mathcal C_\Lambda$ and $p\definedas f^*x$.
By @lem:coble-k3-negative-curves(3), $p$ is @{term:def:nef-cone/nef} of positive square and $\bar C$ is the only @{term:def:irreducible-closed-subset/irreducible} curve @{term:def:orthogonal-complement/orthogonal} to $p$. If an @{term:def:effective-irreducible-root/effective-root} $\delta\in\Delta$ satisfies $\delta\cdot p=0$, take any effective representative $D=\sum_i m_iD_i$, with distinct @{term:def:irreducible-closed-subset/irreducible} curves $D_i$ and positive integer multiplicities $m_i$. Nefness gives $p\cdot D_i\ge0$ for all $i$, and $\sum_i m_i(p\cdot D_i)=0$ forces each summand to vanish. The Hodge [index]{.other-sense} theorem gives $D_i^2<0$ because $p^2>0$ and the class of each $D_i$ is nonzero (it pairs positively with an @{term:def:ample-line-bundle/ample-class}). @lem:coble-k3-negative-curves(3) then forces every $D_i$ to be $\bar C$. Thus $D=m\bar C$, and $-2=D^2=-2m^2$ gives $m=1$. Thus $\bar C$ is the only @{term:def:effective-irreducible-root/effective-root} @{term:def:orthogonal-complement/orthogonal} to $p$.
Only finitely many classes of $\Delta$ are @{term:def:orthogonal-complement/orthogonal} to a point of a compact neighbourhood $V$ of $p$ in $\mathcal C_S$: for $y\in V$ the form $N_y(v)\definedas 2(v\cdot y)^2/y^2-v^2$ is @{term:def:definiteness/positive-definite} and depends continuously on $y$, and a class $\delta\in\Delta$ with $\delta\cdot y=0$ has $N_y(\delta)=2$, so these classes lie in a bounded subset of the @{term:def:lattice/lattice}.
So $p$ has a convex open neighbourhood $U_p\iscontainedin\mathcal C_S$ that meets no hyperplane $\delta^{\perp}$, $\delta\in\Delta$, other than $\bar C^{\perp}$.
The half $U_p^+\definedas\theset{y\in U_p\st y\cdot\bar C>0}$ is convex and meets no hyperplane, so it lies in one chamber. For an @{term:def:ample-line-bundle/ample-class} $A'$ and small $t>0$ the class $p+tA'$ is @{term:def:ample-line-bundle} and lies in $U_p^+$. So $U_p^+\iscontainedin\Amp(X)$.

The class $p'\definedas g(p) = f^*(g'x)$ is of the same kind, because $g'x\in\mathcal C_\Lambda$. So $g$ @{term:def:group-orbit/preserves} $\mathcal C_S$, it permutes the classes of $\Delta$, and it permutes the chambers.
Since $g$ fixes the class $\bar C = -f^*K_S$, the set $g(U_p^+)$ consists of classes that are positive on $\bar C$, and it contains points of $U_{p'}$; so it meets $U_{p'}^+\iscontainedin\Amp(X)$.
The chamber $g(\Amp(X))$ contains $g(U_p^+)$, so it meets $\Amp(X)$, and $g(\Amp(X))=\Amp(X)$, that is $g\in P_S$.

*The inclusion $\iscontainedin$.* Let $s\in A_1$, and let $\varphi\in\Aut(X)$ be the automorphism with $\varphi_* = s\perp\id_{T_X}$.
Then $\varphi_*$ @{term:def:commutative-diagram/commutes} with $\sigma_*$, so $\varphi$ @{term:def:commutative-diagram/commutes} with $\sigma$ by (1), and $\varphi$ @{term:def:group-orbit/preserves} the fixed curve $\bar C$.
So $s$ fixes $f^*K_S = -\bar C$, and $s = \id_{\ZZ K_S}\perp s'$ with $s'\in\Orth(\Lambda)$.
The @{term:def:group/group} $P_S$ @{term:def:group-orbit/preserves} $\mathcal C_S$ (@lem:k3-positive-cone-component), and $f^*\mathcal C_\Lambda$ is the set of classes of $\mathcal C_S$ @{term:def:orthogonal-complement/orthogonal} to $\bar C$; so $s'(\mathcal C_\Lambda)=\mathcal C_\Lambda$.
Since $s$ acts trivially on $\Pic(S)/2\Pic(S)$ and $\Lambda$ is a direct summand of $\Pic(S)$, $s'$ acts trivially on $\Lambda/2\Lambda$. So $s'\in\Gamma_2$.

(3) By (1) the element $\sigma_*$ is central, and $\varphi\mapsto\varphi_*$ is @{term:def:injective-map/injective}, so every $\varphi\in\Aut(X)$ @{term:def:commutative-diagram/commutes} with $\sigma$ and descends to $S = X/\sigma$. An automorphism of $X$ over $S$ is $\id$ or $\sigma$.
An automorphism $\psi$ of $S$ @{term:def:group-orbit/preserves} $C$, the only member of $\abs{-2K_S}$. The cover $f$ is defined by the line bundle $\OO_S(-K_S)$ and a section of its square with zero locus $C$ (@prop:coble-k3-cover), and $\psi$ carries these data to themselves up to a scalar on the section; so $\psi$ lifts to $X$.
Hence $\Aut(S)\cong\Aut(X)/\generators{\sigma}\cong A_1$, and the action on $\Pic(S)$ is the one in (2), because $f^*\psi_* = \varphi_*f^*$ for a lift $\varphi$ of $\psi$.

(4) The @{term:def:kernel-cokernel} of $\Orth(\Lambda)\to\mathrm{GL}(\Lambda/2\Lambda)$ has finite @{term:def:index}, and the subgroup of $\Orth(\Lambda)$ that @{term:def:group-orbit/preserves} $\mathcal C_\Lambda$ has @{term:def:index} $2$. $\Gamma_2$ is their intersection.
:::

::: {.lemma #lem:finite-index-no-finite-orbit title="A subgroup of finite index has no nonzero vector with a finite orbit"}

Let $G\iscontainedin\Orth(\Lambda)$ be a subgroup of finite @{term:def:index}, and let $v\in\Lambda\tensor\QQ$ have a finite $G$-orbit. Then $v=0$.
:::

::: {.proof}

The @{term:def:group-orbit/stabilizer} of $v$ in $G$ has finite @{term:def:index} in $\Orth(\Lambda)$, so it is enough to treat a vector $v$ that $G$ fixes.
Let $e\in\Lambda$ be @{term:def:orthogonal-complement/isotropic} and $a\in\Lambda$ with $a\cdot e=0$. The @{term:def:eichler-siegel} $E_{e,a}$ of @def:eichler-siegel maps $\Lambda$ to itself, because $\Lambda$ is @{term:def:even-bilinear-form/even} and hence $a^2$ is [even]{.other-sense} for $a\in\Lambda$ (@prop:eichler-integrality-criterion), and a substitution in its formula gives $E_{e,a}E_{e,b} = E_{e,a+b}$ for $a,b$ @{term:def:orthogonal-complement/orthogonal} to $e$.
So the elements $E_{e,ka}$, $k\in\ZZ$, form a @{term:def:group/cyclic} subgroup, and $E_{e,Na}\in G$ for some $N\ge1$.
Then
$$
0 = E_{e,Na}(v)-v = N(e\cdot v)\,a-\qty{N(a\cdot v)+\tfrac12N^2a^2(e\cdot v)}e.
$$
For $a$ not proportional to $e$ this gives $e\cdot v=0$ and then $a\cdot v=0$.
The vectors $a\in e^{\perp}$ not proportional to $e$ span $e^{\perp}$, so $v$ is @{term:def:orthogonal-complement/orthogonal} to $e^{\perp}$, that is $v\in\QQ e$.
The @{term:def:lattice/lattice} $\Lambda\cong U\oplus E_8$ has two @{term:def:isotropic-subspace/isotropic-vectors} that are not proportional. So $v=0$.
:::

## Canonical polarizing divisors on unpolarized surfaces

::: {.theorem #thm:coble-invariant-classes title="The classes with a finite orbit are the multiples of the canonical class"}

Let $S$ be @{term:def:picard-general-coble}.

1. If the $\Aut(S)$-orbit of $L\in\Pic(S)\tensor\QQ$ is finite, then $L\in\QQ K_S$.
2. If the $\Aut(X)$-orbit of $L\in\Pic(X)\tensor\QQ$ is finite, then $L\in\QQ\bar C$.

In particular $(\Pic(S)\tensor\QQ)^{\Aut(S)} = \QQ K_S$ and $(\Pic(X)\tensor\QQ)^{\Aut(X)} = \QQ\bar C$.
:::

::: {.proof}

Write $L = aK_S+L'$ with $L'\in\Lambda\tensor\QQ$.
By @prop:coble-automorphisms(3), $\Aut(S)$ fixes $K_S$ and acts on $\Lambda$ through $\Gamma_2$, so the $\Gamma_2$-orbit of $L'$ is finite.
By @prop:coble-automorphisms(4) and @lem:finite-index-no-finite-orbit, $L'=0$.
For (2), $\Pic(X)\tensor\QQ = f^*\Pic(S)\tensor\QQ$, the @{term:def:group/group} $\Aut(X)$ acts on it through $A_1$ (@prop:coble-automorphisms(1) and (2)), and $f^*K_S = -\bar C$.
:::

::: {.corollary #cor:coble-no-canonical-polarization title="No invariant big class, and the invariant effective divisors"}

Let $S$ be @{term:def:picard-general-coble}.

1. A line bundle on $S$ whose class is $\Aut(S)$-invariant is $\OO_S(aK_S)$, and $h^0(S,\OO_S(aK_S))\le1$ for every $a\in\ZZ$. So no such line bundle is big.
2. An effective divisor on $S$ that $\Aut(S)$ @{term:def:group-orbit/preserves} is $mC$ with $m\ge0$.
3. A line bundle on $X$ whose class is $\Aut(X)$-invariant is $\OO_X(a\bar C)$. It is not big, and it is @{term:def:nef-cone/nef} only for $a=0$. An effective divisor on $X$ that $\Aut(X)$ @{term:def:group-orbit/preserves} is $m\bar C$ with $m\ge0$.
:::

::: {.proof}

(1) The class is $aK_S$ by @thm:coble-invariant-classes, and $K_S$ is @{term:def:primitive-embedding/primitive} in $\Pic(S)$.
For $a>0$, $h^0(aK_S)=0$ on the rational surface $S$.
Let $a=-m<0$ and $D\in\abs{-mK_S}$. Then $D\cdot C = 2mK_S^2 = -2m<0$, so $C$ is a component of $D$ and $D-C\in\abs{-(m-2)K_S}$.
By induction, $\abs{-mK_S}=\theset{\tfrac m2C}$ for [even]{.other-sense} $m$, and $\abs{-mK_S}$ is empty for [odd]{.other-sense} $m$ because $\abs{-K_S}$ is empty.

(2) The class of the divisor is $-mK_S$ with $m\ge0$ by @thm:coble-invariant-classes, and (1) gives the divisor.

(3) The class is $a\bar C$ by @thm:coble-invariant-classes. The curve $\bar C$ is a $(-2)$-curve, so $h^0(a\bar C)\le1$ for all $a$, $\abs{m\bar C}=\theset{m\bar C}$ for $m\ge0$, and $a\bar C\cdot\bar C=-2a$, which is negative for $a>0$; for $a<0$ the class $a\bar C$ is negative on an @{term:def:ample-line-bundle/ample-class}.
:::

::: {.remark #rmk:coble-canonical-means-invariant title="A canonical choice is invariant under automorphisms"}

A [canonical]{.other-sense} choice of @{term:def:numerical-polarization/polarizing} divisor is a section of a bundle over the moduli stack [@AE23, Def. 6.1, arXiv v3 p. 16], and where the stack has generic inertia the divisor "must be preserved" by it [@AE23, Rem. 6.10, arXiv v3 p. 17]; in [@AEH24, Def. 3.3 and Def. 3.4, arXiv v2 p. 8] it is a divisor in every @{term:def:flat-morphism/flat} family of @{term:def:k3-surface/k3-surfaces} with automorphism.
For the @{term:def:k3-surface/k3-surfaces} with an @{term:def:endomorphism-monoid/involution} of type $(11,11,1)$ the coarse space of that stack is an open subset of $\bD(T_\Co)/\Orth(T_\Co)$ [@AE22, §2C, arXiv v2 p. 7], and the inertia @{term:def:group/group} of the surface $(X,\sigma)$ is $\Aut(X,\sigma)$, which is $\Aut(X)$ for a @{term:def:picard-general-coble} surface (@prop:coble-automorphisms(3)).
So a [canonical]{.other-sense} choice on an open subset of that moduli space gives, on every @{term:def:picard-general-coble} surface in it, an $\Aut(X)$-invariant big and @{term:def:nef-cone/nef} divisor. By @cor:coble-no-canonical-polarization(3) there is none.
The fixed curve $\bar C$ is the specified functorially chosen effective divisor, and it fails the ampleness condition, which is @thm:coble-n-recognizable-verdict.

A functorially chosen @{term:def:numerical-polarization/polarizing} divisor is invariant under $\Aut(X,\sigma)$.
The automorphisms of a @{term:def:k3-surface/k3-surface} that preserve a big and @{term:def:nef-cone/nef} line bundle form a finite @{term:def:group/group}; this is the step used in [@AEH24, Prop. 2.12 and its proof, arXiv v2 p. 6].
The general @{term:def:k3-surface/k3-surface} of type $(11,11,1)$ has an infinite @{term:def:endomorphism-monoid/automorphism-group}: of the $75$ families, $51$ satisfy the genus assumption, and the only other family with $\abs{\Aut(X)}<\infty$ is $(g,k,\delta)=(1,9,1)$ [@AEH24, §1, arXiv v2 p. 2], while $(11,11,1)$ has $g=k=0$ (@prop:nikulin-fixed-locus); here it is @prop:coble-automorphisms(4).
On a @{term:def:picard-general-coble} $X$, every finite $\Aut(X)$-orbit of divisor classes lies in $\mathbb Q\bar C$ by @thm:coble-invariant-classes.
The same finiteness holds for @{term:def:ksba-compactification/stable-pairs}, whose @{term:def:endomorphism-monoid/automorphism-groups} are finite [@AE23, §6B, arXiv v3 p. 17].
:::

::: {.theorem #thm:coble-finite-stack-cover-obstruction title="Finite covers of the unmarked stack do not supply a polarization"}

Work over $\CC$, and let $\mcM$ be the stack of unpolarized Coble covers of @def:coble-moduli-functor, with the local cover presentations and descent of @lem:coble-moduli-functor-stack. Let $a:\mcP\to\mcM$ be a @{term:def:cells/morphism} of stacks. Suppose its geometric $2$-fibre over a @{term:def:picard-general-coble} Coble cover $x=(X\to S,\sigma)$ is nonempty and has finitely many @{term:def:isomorphism-of-objects/isomorphism} classes. Then on $\mcP$ no assignment of a rational divisor class on the @{term:def:coble-surface} or on its K3 cover, compatible with @{term:def:isomorphism-of-objects/isomorphisms}, can be big and @{term:def:nef-cone/nef} over $x$. In particular a finite @{term:def:representable-morphism/representable} surjective @{term:def:cells/morphism} to a nonempty open substack of $\mcM$ cannot supply such a class on all its objects. This also holds for a finite collection of classes permuted by @{term:def:isomorphism-of-objects/isomorphisms} if each class is big and @{term:def:nef-cone/nef}.

For the actual degree-two forgetful @{term:def:cells/morphism} of @def:coble-family-degree-two, the geometric $2$-fibre over a @{term:def:picard-general-coble} point has infinitely many @{term:def:isomorphism-of-objects/isomorphism} classes. The forgetful map of @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients has @{term:def:degree-of-finite-morphism/degree} $67\,456$.

:::

::: {.proof}

An object of the $2$-fibre is a pair $(y,\theta:a(y)\simeq x)$; an @{term:def:isomorphism-of-objects/isomorphism} from $(y,\theta)$ to $(y',\theta')$ is an @{term:def:isomorphism-of-objects/isomorphism} $b:y\simeq y'$ such that $\theta' a(b)=\theta$. The @{term:def:group/group} $A=\Aut_{\mcM}(x)$ acts on its @{term:def:isomorphism-of-objects/isomorphism} classes by postcomposition of $\theta$. For any chosen $(y,\theta)$ the @{term:def:group-orbit/stabilizer} of its class is exactly the @{term:def:codomain-of-a-map/image} of $\Aut_{\mcP}(y)$ in $A$ under $b\mapsto\theta a(b)\theta^{-1}$: indeed, fixing the class is precisely the existence of such an @{term:def:isomorphism-of-objects/isomorphism} (inverting it if necessary). The @{term:def:group-orbit/orbit}–@{term:def:group-orbit/stabilizer} bijection identifies the @{term:def:index} of this @{term:def:codomain-of-a-map/image} with the @{term:def:group-orbit/orbit}'s cardinality, so the @{term:def:index} is finite.

An assigned divisor class at $y$, transported by $\theta$ to the underlying surface or K3 cover of $x$, is invariant under this finite-index @{term:def:codomain-of-a-map/image}. Consequently its $A$-orbit is finite. For a finite collection the @{term:def:group-orbit/stabilizer} of any member has finite @{term:def:index} in that @{term:def:codomain-of-a-map/image} as well. By @prop:coble-automorphisms(1)--(4), on the @{term:def:picard-general-coble} cover the @{term:def:codomain-of-a-map/images} of $A$ on the two Picard @{term:def:group/groups} are the automorphism actions used in @thm:coble-invariant-classes: automorphisms of the @{term:def:coble-surface} lift to the cover, and the cover automorphisms commute with $\sigma$. Thus the finite-orbit theorem forces the class to be a rational multiple of $K_S$ or $\bar C$. Such a class is either zero or of strictly negative square. A big and @{term:def:nef-cone/nef} rational class on a @{term:def:smooth-projective-surface} has positive square (its volume is its self-intersection), hence none of these classes is big and @{term:def:nef-cone/nef}. A finite @{term:def:representable-morphism/representable} @{term:def:cells/morphism} has a finite algebraic-space @{term:def:base-scheme/fibre}, which over an @{term:def:algebraically-closed-field} is a finite @{term:def:scheme-as-lrs/scheme} with finitely many geometric points; this gives the asserted special case. @{term:def:picard-general-coble} points meet every nonempty open of the @{term:def:hsd-period-domain/period} locus by the density argument preceding @lem:coble-k3-negative-curves and the local marked families of @thm:gamma-co-is-the-stack-monodromy.

For the degree-two forgetful @{term:def:cells/morphism}, a choice in the $2$-fibre over $x$ is exactly a @{term:def:nef-cone/nef} degree-two numerical class on the fixed surface $S$, since $\theta$ identifies the underlying object and its cover. Its @{term:def:isomorphism-of-objects/isomorphisms} must induce the identity on that object via $\theta$; distinct classes are therefore not isomorphic in the $2$-fibre. Such classes exist by @prop:coble-degree-two-space(1), and the @{term:def:group-orbit/orbit} of each under $A$ is infinite by the finite-orbit theorem just used. On passing instead to @{term:def:isomorphism-of-objects/isomorphism} classes of unmarked objects, classes on a fixed surface are taken modulo its @{term:def:endomorphism-monoid/automorphism-group}. Their number at the @{term:def:picard-general-coble} point is the finite @{term:def:index} computed in @prop:coble-degree-two-space(3).

:::

::: {.theorem #thm:coble-polarized-family title="A polarized family has a period map of degree divisible by $527$"}

Let $g\colon\mathcal X\to B$ be a smooth proper family of @{term:def:k3-surface/k3-surfaces} over a connected complex manifold, with an @{term:def:endomorphism-monoid/involution} $\sigma_B$ of $\mathcal X$ over $B$, such that every @{term:def:base-scheme/fibre} $(X_b,\sigma_b)$ is the K3 cover of a @{term:def:coble-surface} as in @not:coble-polarizing-setting.
Suppose that $\mathcal X$ has a line bundle that is big and @{term:def:nef-cone/nef} on every @{term:def:base-scheme/fibre}.
Then the @{term:def:period-map/period-map} $p\colon B\to\bD(T_\Co)/\Orth(T_\Co)$ factors through $\bD(T_\Co)/\Gamma'$ for a subgroup $\Gamma'\iscontainedin\Orth(T_\Co)$ that contains the @{term:def:mm-integral-spinor-data} and whose @{term:def:index} is divisible by $17\cdot31=527$.
If $p$ is a dominant generically finite algebraic map of integral varieties, its @{term:def:degree-of-finite-morphism/degree} is divisible by $527$. More generally the same conclusion holds when $p$ restricts to a finite surjective map over a nonempty Zariski open of the @{term:def:hsd-period-domain/period} quotient. In particular no such map is birational.
:::

::: {.proof}

Let $M$ be the line bundle. The class $\lambda\definedas c_1(M)+\sigma_B^*c_1(M)$ is a section of $R^2g_*\ZZ$ that is $\sigma_B$-invariant, and $\lambda_b^2>0$, because $\lambda_b$ is a sum of two big and @{term:def:nef-cone/nef-classes}.
Fix $b\in B$, put $S_b\definedas H^2(X_b,\ZZ)^{\sigma_b}\cong S_\Co$ and $T_b\definedas S_b^{\perp}\cong T_\Co$, and let $\mu$ be the @{term:def:transport-and-monodromy/monodromy-representation} of $\pi_1(B,b)$ on $H^2(X_b,\ZZ)$.
It @{term:def:commutative-diagram/commutes} with $\sigma_b^*$, so it @{term:def:group-orbit/preserves} $S_b$ and $T_b$; write $\mu_S$ and $\mu_T$ for the two restrictions.
By @cor:lifting-unimodular the discriminant actions of $\mu_S(c)$ and $\mu_T(c)$ correspond under the gluing isometry $\gamma_q$, for every $c$.

The @{term:def:group/group} $\mu_S(\pi_1(B,b))$ fixes $\lambda_b$, so it lies in $F\definedas\Stab_{\Orth(S_b)}(\lambda_b)$.
The @{term:def:lattice/lattice} $S_b$ has @{term:def:signature} $(1,10)$ and $\lambda_b^2>0$, so $F$ acts faithfully on the @{term:def:definiteness/negative-definite} @{term:def:lattice/lattice} $\lambda_b^{\perp}\intersect S_b$, and $F$ is finite.
An element of prime order $\ell$ of $\mathrm{GL}_{11}(\ZZ)$ has a @{term:def:primitive-root-of-unity/primitive} $\ell$-th root of unity among its eigenvalues, so $\ell-1\le11$. So $F$ has no element of order $17$ or $31$, and $\abs F$ is prime to $17\cdot31$.
Let $\bar F$ be the @{term:def:codomain-of-a-map/image} of $F$ in $\Orth(q_{S_b})$ and $\Gamma'\iscontainedin\Orth(T_b)$ the preimage of $\gamma_q\bar F\gamma_q^{-1}$ under $\rho\colon\Orth(T_b)\to\Orth(q_{T_b})$.
Then $\mu_T(\pi_1(B,b))\iscontainedin\Gamma'$ and $\ker\rho\iscontainedin\Gamma'$.
The map $\rho$ is surjective (@thm:two-elementary-surjectivity) and $\abs{\Orth(q_{T_\Co})} = 2^{21}\cdot3^5\cdot5^2\cdot7\cdot17\cdot31$ (@prop:coble-discriminant-group), so $[\Orth(T_b):\Gamma'] = \abs{\Orth(q_{T_b})}/\abs{\bar F}$ is divisible by $17\cdot31$.

On the universal cover of $B$ the local system $R^2g_*\ZZ$ is trivial, and the @{term:def:period-map/period-map} lifts to a map to $\bD(T_b)$ that is equivariant for $\mu_T$. So $p$ factors through $\bD(T_b)/\mu_T(\pi_1(B,b))$, and hence through $\bD(T_b)/\Gamma'$.
Both $\Gamma'$ and $\Orth(T_b)$ contain $-\id$, and $\Orth(T_b)/\theset{\pm\id}$ acts effectively on $\bD(T_b)$, so $\bD(T_b)/\Gamma'\to\bD(T_b)/\Orth(T_b)$ has @{term:def:degree-of-finite-morphism/degree} $[\Orth(T_b):\Gamma']$. In the algebraic case the intermediate lift can be taken algebraic: over the open on which the finite @{term:def:hsd-arithmetic-subgroup/arithmetic} cover is étale, its @{term:def:pullback-square} to the normal parameter space is finite étale, and the holomorphic lift selects a connected component of @{term:def:degree-of-finite-morphism/degree} one. Connected components of a finite étale cover of a complex algebraic variety agree with those of its analytification, by the Riemann existence theorem; the degree-one component is an algebraic section. Thus on this open the lift is algebraic. Dominance of the composite implies dominance of the lift, since the finite map between the integral @{term:def:period-map/period} varieties [preserves]{.other-sense} dimensions of @{term:def:closed-subset/closed} [images]{.other-sense}. Hence the extension of function fields factors through the field of the intermediate @{term:def:hsd-period-domain/period} variety and @{term:def:degree-of-finite-morphism/degrees} multiply.

In the other stated case, restrict the nonempty Zariski open further to the smooth locus of the @{term:def:codomain-of-a-map/target} away from the branch locus of the finite @{term:def:hsd-arithmetic-subgroup/arithmetic} cover and of the given finite surjective map. These branch loci are proper @{term:def:closed-analytic-subset/closed-analytic-subsets} on that open; they need not be algebraic for the latter map. The resulting restriction of the intermediate @{term:def:hsd-period-domain/period} variety is connected: first a nonempty Zariski open in an @{term:def:irreducible-closed-subset/irreducible} variety is connected, and deleting proper @{term:def:closed-analytic-subset/closed-analytic-subsets} from its connected smooth locus leaves it @{term:def:path-connectedness/path-connected}. The lift then gives a covering of that restriction: locally it is a map over the common @{term:def:base-scheme/base} between finite topological covering spaces, so its @{term:def:codomain-of-a-map/image} is a union of connected components. It is nonempty, hence surjective, and its @{term:def:degree-of-finite-morphism/degree} is constant. The covering @{term:def:degree-of-finite-morphism/degrees} again multiply. A holomorphic choice of a single local sheet over a small analytic open has no such consequence; it is not a birational map to the @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient.
:::

## Polarizations as added structures

Fix a @{term:def:primitive-embedding} $S_\Co\iscontainedin\lkt$ with @{term:def:orthogonal-complement/orthogonal-complement} $T_\Co$, let $\rho\colon\Orth(T_\Co)\to\Orth(q_{T_\Co})$ be the @{term:def:discriminant-rep/discriminant-representation}, and let $a$ and $b$ be the maps of @not:k3-automorphism-data for the pair $(S_\Co,T_\Co)$: $a(s)$ is the discriminant action of $s\in\Orth(S_\Co)$, and $b(t)$ is the discriminant action of $t\in\Orth(T_\Co)$ transported to $A_{S_\Co}$ by the gluing isometry.

::: {.proposition #prop:coble-polarized-moduli title="The moduli space of Coble surfaces with a polarization of a fixed type"}

Let $\lambda\in S_\Co$ with $\lambda^2>0$, and put
$$
\Gamma_\lambda\definedas\theset{\gamma|_{T_\Co}\st\gamma\in\Orth(\lkt),\ \gamma(S_\Co)=S_\Co,\ \gamma(\lambda)=\lambda}.
$$
A pair $(S,\ell)$ of a @{term:def:coble-surface} and a @{term:def:nef-cone/nef-class} $\ell\in\Pic(S)$ is *of type $\lambda$* if there is an isometry $\phi\colon H^2(X,\ZZ)\to\lkt$ with $\phi(f^*\Pic(S))=S_\Co$ and $\phi(f^*\ell)=\lambda$.

1. $\Gamma_\lambda = b^{-1}\qty{a(\Stab_{\Orth(S_\Co)}(\lambda))}$. It contains $\ker\rho$, the @{term:def:group/group} $\Stab_{\Orth(S_\Co)}(\lambda)$ is finite, and
$$
[\Orth(T_\Co):\Gamma_\lambda] = \frac{\abs{\Orth(q_{T_\Co})}}{\abs{a(\Stab_{\Orth(S_\Co)}(\lambda))}},
$$
which is divisible by $527$.
2. The @{term:def:period-map/period} $\phi_\CC(H^{2,0}(X))$ of a pair of type $\lambda$ is well defined in $\bD(T_\Co)/\Gamma_\lambda$, and two pairs of type $\lambda$ with @{term:def:picard-general-coble} surfaces are isomorphic if and only if their @{term:def:period-map/periods} in $\bD(T_\Co)/\Gamma_\lambda$ are equal.
3. On a @{term:def:picard-general-coble} surface $S$ whose K3 cover has a marking $\phi$ with $\phi(f^*\Pic(S))=S_\Co$, the @{term:def:nef-cone/nef-classes} $\ell$ with $(S,\ell)$ of type $\lambda$ form $[\Orth(T_\Co):\Gamma_\lambda]$ @{term:def:group-orbit/orbits} of $\Aut(S)$, each of them infinite.
:::

::: {.proof}

(1) By @cor:lifting-unimodular, $s\perp t$ extends to $\lkt$ exactly when $a(s)=b(t)$, which is the first formula; it gives $\ker\rho=\ker b\iscontainedin\Gamma_\lambda$.
The @{term:def:group-orbit/stabilizer} is finite, and the order of its @{term:def:codomain-of-a-map/image} is prime to $17\cdot31$, by the argument of the proof of @thm:coble-polarized-family.
The map $b$ is surjective by @thm:two-elementary-surjectivity, which gives the @{term:def:index}, and the order of $\Orth(q_{T_\Co})$ is in @prop:coble-discriminant-group.

(2) Two markings as in the definition differ by an isometry of $\lkt$ that @{term:def:group-orbit/preserves} $S_\Co$ and fixes $\lambda$, so the @{term:def:period-map/period} is well defined modulo $\Gamma_\lambda$, and isomorphic pairs have the same @{term:def:period-map/period}.
Conversely let $(S,\ell)$ and $(S',\ell')$ have markings $\phi,\phi'$ with the same @{term:def:period-map/period}. Then $\psi\definedas\phi'^{-1}\phi$ is a @{term:not:k3-automorphism-data/hodge-isometry} from $H^2(X,\ZZ)$ to $H^2(X',\ZZ)$ with $\psi(f^*\ell)=f'^*\ell'$ and $\psi(\Pic(X))=\Pic(X')$.
The classes $f^*\ell$ and $f'^*\ell'$ are @{term:def:nef-cone/nef} of positive square, so $\psi$ carries the @{term:not:reflection-groups-sign-convention/positive-cone} of $X$ to that of $X'$, and there is a unique $w$ in the @{term:def:group/group} generated by the @{term:def:reflection-in-a-vector/reflections} in the $(-2)$-classes of $\Pic(X')$ such that $w\psi$ carries the Kähler @{term:def:closed-cone/cone} of $X$ to that of $X'$ [@AE23, §2A, arXiv v3 p. 5].
Then $w\psi = \varphi_*$ for an @{term:def:isomorphism-of-objects/isomorphism} $\varphi\colon X\to X'$ [@AE23, Thm. 2.3, arXiv v3 p. 5].
The classes $f'^*\ell'$ and $w(f'^*\ell')=\varphi_*(f^*\ell)$ are both @{term:def:nef-cone/nef}, and the closure of $\Amp(X')$ is a @{term:def:fundamental-domain} for that @{term:def:reflection/reflection-group} (see [@PS24, Proposition 19.1.3(2)]), so they are equal.
The isometry $\varphi_*$ carries $\sigma_*$, which is $\id\perp-\id$ on $\Pic(X)\perp T_X$ (@lem:coble-hodge-isometries), to $\sigma'_*$; so $\varphi$ @{term:def:commutative-diagram/commutes} with the @{term:def:endomorphism-monoid/involutions}, it descends to an @{term:def:isomorphism-of-objects/isomorphism} $S\to S'$, and that @{term:def:isomorphism-of-objects/isomorphism} carries $\ell$ to $\ell'$.

(3) Let $x\in\bD(T_\Co)$ be the @{term:def:period-map/period} of $(X,\phi)$ and $t\in\Orth(T_\Co)$. The map $a$ is surjective (@thm:two-elementary-surjectivity), so $t$ extends to an isometry $\gamma$ of $\lkt$ that @{term:def:group-orbit/preserves} $S_\Co$, and $\gamma\phi$ is a marking with @{term:def:period-map/period} $tx$. The class $\phi^{-1}\gamma^{-1}(\lambda)$ lies in $\Pic(X)$ and has positive square; a product $w$ of @{term:def:reflection-in-a-vector/reflections} in $(-2)$-classes and of $\pm\id_{\Pic(X)}$ carries it to a @{term:def:nef-cone/nef-class} $f^*\ell$, and $\gamma\phi w^{-1}$ is a marking of $(S,\ell)$ with @{term:def:period-map/period} $tx$, because $w$ acts trivially on the @{term:def:metric-dual/discriminant-group} and extends by the identity of $T_X$ or by $-\id$.
So every point of the @{term:def:base-scheme/fibre} of $\bD(T_\Co)/\Gamma_\lambda\to\bD(T_\Co)/\Orth(T_\Co)$ over the class of $x$ is the @{term:def:period-map/period} of a pair $(S,\ell)$, and by (2) the @{term:def:injective-map/fibre} is the set of $\Aut(S)$-orbits of such classes. Its cardinality is the @{term:def:index}, the @{term:def:group-orbit/stabilizers} in $\Orth(T_\Co)/\theset{\pm\id}$ of a @{term:def:picard-general-coble} @{term:def:period-map/period} being trivial by @lem:coble-hodge-isometries.
An @{term:def:group-orbit/orbit} is infinite because the @{term:def:group-orbit/stabilizer} of $\ell$ in $\Aut(S)$ is finite, as in (1), and $\Aut(S)$ is infinite (@prop:coble-automorphisms).
:::

::: {.proposition #prop:coble-plane-model-space title="The plane model"}

Let $\lambda = e_0 = f^*H$, of square $2$, and write $\Gamma_P\definedas\Gamma_{e_0}$.

1. $\Stab_{\Orth(S_\Co)}(e_0)$ is the @{term:def:group/group} of signed permutations of $f^*E_1,\dots,f^*E_{10}$, its @{term:def:codomain-of-a-map/image} under $a$ is the [symmetric]{.other-sense} @{term:def:group/group} $S_{10}$, and
$$
[\Orth(T_\Co):\Gamma_P] = \frac{2^{21}\cdot3^5\cdot5^2\cdot7\cdot17\cdot31}{10!} = 2^{13}\cdot3\cdot17\cdot31 = 12\,951\,552 .
$$
2. Let $F_2 = \bD(e_0^{\perp})/\theset{\gamma\in\Orth(\lkt)\st\gamma(e_0)=e_0}$ be the moduli space of polarized @{term:def:k3-surface/k3-surfaces} of @{term:def:numerical-polarization/degree} $2$ [@AE23, Thm. 2.11, arXiv v3 p. 6]. The map $\bD(T_\Co)/\Gamma_P\to F_2$ is finite onto a @{term:def:closed-subset} $Z_P$ and @{term:def:injective-map/injective} on the @{term:def:picard-general-coble} @{term:def:period-map/periods}. The general point of $Z_P$ is the double plane branched along an @{term:def:irreducible-closed-subset/irreducible} rational sextic with ten nodes.
3. $\bD(T_\Co)/\Gamma_P$ has exactly five $0$-cusps. In the @{term:def:based-module} $[\tfrac12e_0],[\tfrac12f^*E_1],\dots,[\tfrac12f^*E_{10}]$ of $A_{S_\Co}$ they are the $S_{10}$-orbits of the nonzero @{term:def:descent-class/isotropic-classes} $\sum_ka_k[\,\cdot\,]$, $a_k\in\theset{0,1}$, namely those with $a_0=0$ and $4$ or $8$ further coordinates equal to $1$, and those with $a_0=1$ and $1$, $5$ or $9$ further coordinates equal to $1$; the @{term:def:group-orbit/orbits} have $210$, $45$, $10$, $252$ and $10$ elements.
:::

::: {.proof}

The map in (2) is algebraic and extends finitely to Baily--Borel by the neat-level construction in @thm:coble-semitoroidal-normalized-closure.


(1) An isometry of $S_\Co\cong\latI_{1,10}(2)$ that fixes $e_0$ is an isometry of $e_0^{\perp}\cong\generators{-2}^{10}$, and those are the signed permutations of the ten @{term:def:based-module} vectors; each of them extends by $e_0\mapsto e_0$.
A signed permutation acts on $A_{S_\Co}\cong\Pic(S)/2\Pic(S)$ by the underlying permutation of the classes of the $E_i$. So the @{term:def:codomain-of-a-map/image} has order $10!=2^8\cdot3^4\cdot5^2\cdot7$, and @prop:coble-polarized-moduli(1) gives the @{term:def:index}.

(2) An isometry of $\lkt$ @{term:def:group-orbit/preserves} $S_\Co$ exactly when it @{term:def:group-orbit/preserves} $T_\Co$, so $\Gamma_P$ is the @{term:def:codomain-of-a-map/image} of the @{term:def:group-orbit/stabilizer} of $T_\Co$ in the @{term:def:group/group} of $F_2$, and the map is defined.
Put $N\definedas S_\Co\intersect e_0^{\perp}\cong\generators{-2}^{10}$.
A translate of $\bD(T_\Co)$ by an element $\gamma$ of the @{term:def:group/group} of $F_2$ is $\bD(N'^{\perp})$ for $N'=\gamma(N)$, and $N'$ is spanned by ten vectors of square $-2$ that are @{term:def:orthogonal-complement/orthogonal} to every @{term:def:period-map/period} of the translate.
For a compact set $K$ of @{term:def:period-map/periods}, the vectors of square $-2$ of $e_0^{\perp}$ that are @{term:def:orthogonal-complement/orthogonal} to a point of $K$ are finitely many: such a vector $v$ is @{term:def:orthogonal-complement/orthogonal} to the @{term:def:definiteness/positive-definite} plane $P_x$ spanned by the real and imaginary parts of the @{term:def:period-map/period} $x$, the form $-v^2+2\abs{\operatorname{pr}_{P_x}v}^2$ is @{term:def:definiteness/positive-definite} and continuous in $x$, and it takes the value $2$ at $v$.
So only finitely many translates meet $K$, the union of the translates is a @{term:def:closed-analytic-subset}, and the map from $\bD(T_\Co)/\Gamma_P$ onto its @{term:def:codomain-of-a-map/image} $Z_P$ is proper with finite @{term:def:base-scheme/fibres}: the elements $\gamma$ with a given $\gamma(N)$ form one coset of the @{term:def:group-orbit/stabilizer} of $T_\Co$.
If $x$ and $\gamma x$ are @{term:def:picard-general-coble} @{term:def:period-map/periods} in $\bD(T_\Co)$, then $\gamma$ carries $x^{\perp}\intersect\lkt=S_\Co$ to $(\gamma x)^{\perp}\intersect\lkt=S_\Co$, so $\gamma|_{T_\Co}\in\Gamma_P$.
The general point is the pair $(X,e_0)$ of @not:coble-polarizing-setting: the @{term:def:linear-system-divisors/linear-system} $\abs{e_0}$ is the composite of $f$ with the blowdown $S\to\PP^2$, a double cover of $\PP^2$ branched along $B$ [@DK13, §3, arXiv v1 p. 5].

(3) $\Gamma_P$ contains $\ker\rho$, so by @thm:cusp-lifting(1) its @{term:def:group-orbit/orbits} of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} correspond to the @{term:def:group-orbit/orbits} of $\rho(\Gamma_P)$ on the nonzero @{term:def:descent-class/isotropic-classes} of $A_{T_\Co}$, and by @prop:coble-polarized-moduli(1) and (1) these are the @{term:def:group-orbit/orbits} of $S_{10}$ on the nonzero @{term:def:descent-class/isotropic-classes} of $A_{S_\Co}$, the gluing isometry preserving isotropy.
The class with coordinates $a_k$ has $q$-value $\tfrac12\qty{a_0-\sum_{i\ge1}a_i}$ modulo $2$, because $(\tfrac12e_0)^2=\tfrac12$ and $(\tfrac12f^*E_i)^2=-\tfrac12$. It is @{term:def:isotropic-subspace/isotropic} exactly when $a_0-\sum_{i\ge1}a_i$ is divisible by $4$, which gives the five @{term:def:group-orbit/orbits}, and $\binom{10}4+\binom{10}8+\binom{10}1+\binom{10}5+\binom{10}9 = 527$, the number of nonzero @{term:def:descent-class/isotropic-classes} (@thm:coble-zero-cusp-count(1)).
:::

::: {.proposition #prop:coble-degree-two-space title="The numerical polarization of degree $2$"}

Let $h = F_1+F_2\in\mathcal C_\Lambda$ with $F_1,F_2\in\Lambda$, $F_i^2=0$ and $F_1\cdot F_2=1$, a degree-$2$ numerical quasi-polarization (@def:coble-polarization-classes), and $\lambda=\tilde h=f^*h$, of square $4$.
Take the embedding $S_\Co\iscontainedin\lkt$ and the vector $\delta$ of @def:gamma-co-groups, so that $\delta$ is the class of $\bar C$, $S_\En = \delta^{\perp}\intersect S_\Co = f^*\Lambda$ and $T_\Co=\delta^{\perp}\intersect T_\En$, with $\tilde h$ the @{term:def:polarization-vector} of [@AEGS25, Def. 2.5, arXiv v2 p. 6].

1. On a @{term:def:picard-general-coble} surface $h$ is @{term:def:nef-cone/nef} and big, and $C$ is the only @{term:def:irreducible-closed-subset/irreducible} curve on which it is zero.
2. $\Gamma_{\tilde h} = R_{\gent}$, the restricted @{term:def:group-orbit/stabilizer} of @def:gamma-co-groups(4). Its @{term:def:index} in $\Orth(T_\Co)$ is $2^7\cdot17\cdot31 = 67\,456$, and $\bD(T_\Co)/R_{\gent}$ is the normalization of the Heegner divisor $\mch_{-2}/\gent$ of $\fentwo$ (@prop:gamma-co-images(3), @thm:normalization).
3. On a @{term:def:picard-general-coble} surface the degree-$2$ @{term:def:numerical-polarization/numerical-polarizations-2} form $67\,456$ @{term:def:group-orbit/orbits} of $\Aut(S)$.
:::

::: {.proof}

(1) is @lem:coble-k3-negative-curves(3), with the remark that an @{term:def:irreducible-closed-subset/irreducible} curve $G\iscontainedin S$ with $h\cdot G=0$ has $f^*h\cdot f^*G=0$.

(2) The @{term:def:group/group} $\gent$ is the @{term:def:codomain-of-a-map/image} in $\Orth(T_\En)$ of the isometries of $\lkt$ that commute with $I_\En$ and fix $\tilde h$, and $I_\En$ is $\id$ on $S_\En$ and $-\id$ on $T_\En$ [@AEGS25, Def. 2.3 and Def. 2.6, arXiv v2 pp. 5--6].
Let $\gamma\in\Orth(\lkt)$ preserve $S_\Co$ and fix $\tilde h$.
The @{term:def:orthogonal-complement/orthogonal-complement} of $\tilde h$ in $S_\Co\cong(\ZZ K_S\perp\Lambda)(2)$ is isometric to $(\generators{-1}\perp\generators{-2}\perp E_8)(2)$, whose only vectors of square $-2$ are $\pm\delta$; so $\gamma(\delta)=\pm\delta$.
The @{term:def:reflection-in-a-vector/reflection} $s_\delta$ @{term:def:group-orbit/preserves} $S_\Co$, fixes $\tilde h$ and acts trivially on $T_\Co$, so after composing with it $\gamma(\delta)=\delta$.
Then $\gamma$ @{term:def:group-orbit/preserves} $S_\En$ and $T_\En$, @{term:def:commutative-diagram/commutes} with $I_\En$, and its restriction to $T_\En$ is an element of $\gent$ that fixes $\delta$. So $\gamma|_{T_\Co}\in R_{\gent}$.
Conversely an element of $\Stab_{\gent}(\delta)$ is the restriction of an isometry $\gamma$ of $\lkt$ that @{term:def:commutative-diagram/commutes} with $I_\En$ and fixes $\tilde h$; it @{term:def:group-orbit/preserves} $T_\Co=\delta^{\perp}\intersect T_\En$, hence $S_\Co$, so its restriction to $T_\Co$ lies in $\Gamma_{\tilde h}$.
The @{term:def:index} and the normalization are the cited statements.

(3) is @prop:coble-polarized-moduli(3). Every degree-$2$ @{term:def:numerical-polarization} $h' = F_1'+F_2'\in\mathcal C_\Lambda$ is @{term:def:nef-cone/nef} by (1) and is of type $\tilde h$: the sublattice $\generators{F_1',F_2'}\cong U$ is unimodular, so $\Lambda$ is the @{term:def:orthogonal-sum} of it and of an @{term:def:even-lattice/even} unimodular @{term:def:definiteness/negative-definite} @{term:def:lattice/lattice} of @{term:def:rank-of-free-module/rank} $8$, which is $E_8$, as in the proof of [@AEGS25, Lemma 2.4, arXiv v2 p. 6]. So an isometry $u$ of $\Lambda$ carries $F_i'$ to $F_i$; it @{term:def:group-orbit/preserves} $\mathcal C_\Lambda$ because $h',h\in\mathcal C_\Lambda$, and $\id_{\ZZ K_S}\perp u$ extends to an isometry of $\lkt$ that @{term:def:group-orbit/preserves} $S_\Co$, because $b$ is surjective.
:::

::: {.remark #rmk:coble-half-pencil title="A half-pencil alone is not a polarization"}

A @{term:def:saturation/primitive} @{term:def:descent-class/isotropic-class} $F\in\Lambda$ in the closure of $\mathcal C_\Lambda$ has an infinite @{term:def:group-orbit/stabilizer} in $\Aut(S)$ for $S$ @{term:def:picard-general-coble}: the transvections $E_{F,2a}$ of @def:eichler-siegel, with $a\in\Lambda$ @{term:def:orthogonal-complement/orthogonal} to $F$, fix $F$, act trivially on $\Lambda/2\Lambda$, and preserve $\mathcal C_\Lambda$ because they fix the boundary class $F$; so they lie in $\Gamma_2$, and for $a$ not proportional to $F$ they have infinite order.
The @{term:def:group-orbit/stabilizer} of a class of positive square is finite (@prop:coble-polarized-moduli(1)). So no @{term:def:nef-cone/nef} and big class is determined by the pair $(S,F)$, and the [elliptic]{.other-sense} fibration $\abs{2F}$ needs a further choice before it gives a @{term:def:numerical-polarization/polarization}. A second half-pencil $F'$ with $F\cdot F'=1$ gives the degree-$2$ @{term:def:numerical-polarization/polarization} $F+F'$.
:::

## The two compactifications

::: {.lemma #lem:coble-hyperplane-class-nef title="The hyperplane class is nef on every $S_\Co$-quasipolarized surface"}

Let $\varepsilon_1,\dots,\varepsilon_{10}>0$ with $\sum_i\varepsilon_i^2<\tfrac15$, and $h_\varepsilon\definedas e_0-\sum_i\varepsilon_if^*E_i\in S_\Co\tensor\RR$.
Let $X'$ be a @{term:def:k3-surface/k3-surface} and $j\colon S_\Co\to\NS(X')$ a @{term:def:primitive-embedding/primitive-embedding} with $j(h_\varepsilon)$ big and @{term:def:nef-cone/nef}.
Then $j(e_0)$ is big and @{term:def:nef-cone/nef}.
:::

::: {.proof}

Suppose a $(-2)$-curve $D$ has $D\cdot j(e_0)<0$, and let $v=c_0e_0+\sum_ic_if^*E_i$ be the @{term:def:orthogonal-complement/orthogonal} projection of $D$ to $j(S_\Co)\tensor\QQ$, written without $j$. Then $D\cdot e_0=2c_0$ and $D\cdot f^*E_i=-2c_i$, so $c_0\le-\tfrac12$.
The @{term:def:orthogonal-complement/orthogonal-complement} of $j(S_\Co)$ in $\NS(X')$ is @{term:def:definiteness/negative-definite}, so $v^2\ge D^2=-2$, that is $\sum_ic_i^2\le c_0^2+1\le5c_0^2$.
Since $j(h_\varepsilon)$ is @{term:def:nef-cone/nef}, $0\le D\cdot h_\varepsilon = 2c_0+2\sum_i\varepsilon_ic_i$, so $\abs{c_0}\le\sum_i\varepsilon_ic_i\le\qty{\sum_i\varepsilon_i^2}^{1/2}\sqrt5\,\abs{c_0}<\abs{c_0}$, which is a contradiction.
So $j(e_0)$ is nonnegative on every $(-2)$-curve, it has square $2$ and $j(e_0)\cdot j(h_\varepsilon)=2>0$, and it is @{term:def:nef-cone/nef} and big.
:::

::: {.theorem #thm:coble-plane-model-compactification title="The compactification by the plane model"}

Let $\oF_2^R$ be the @{term:def:ksba-compactification/ksba-compactification} of $F_2$ for the ramification divisor (@thm:degree-two-k3-semifan), and let $Z_P\iscontainedin F_2$ be as in @prop:coble-plane-model-space.

1. For a @{term:def:picard-general-coble} surface, let $X\to\bar X$ be the contraction of the ten curves $f^*E_i$ and $\bar R\iscontainedin\bar X$ the @{term:def:codomain-of-a-map/image} of $\bar C$. Then $\bar X$ is the double plane branched along $B$, $\bar R$ is the ramification divisor of $\bar X\to\PP^2$, its @{term:def:pullback-of-divisor/pullback} to $X$ is $\bar C+\sum_if^*E_i\in\abs{3e_0}$, and $(\bar X,\eps\bar R)$ is the pair that $\oF_2^R$ assigns to $(X,e_0)$. It is @{term:def:ksba-compactification/ksba-stable}, and so is the pair $\qty{\PP^2,\tfrac{1+\eps}2B}$.
2. The closure $\bar Z_P$ of the @{term:def:hsd-arithmetic-subgroup/arithmetic} locus $Z_P$ in $\oF_2^R$ is a @{term:def:closed-subset} of a @{term:def:projective-variety} whose points are @{term:def:ksba-compactification/ksba-stable-pairs}. The actual @{term:def:irreducible-closed-subset/irreducible} ten-nodal stable-pair locus is a dense open of this closure; it is the plane-model moduli locus, not all of $Z_P$.
:::

::: {.proof}

(1) The @{term:def:linear-system-divisors/linear-system} $\abs{e_0}$ gives the double cover of $\PP^2$ branched along $B$, which factors through the contraction of the curves on which $e_0$ is zero. By @lem:coble-k3-negative-curves(1) such a curve is $\bar C$ or $f^*E$, and $e_0\cdot\bar C = H\cdot C = 6$, while $e_0\cdot f^*E = 2H\cdot E$ is zero exactly for the ten curves $E_i$ that $S\to\PP^2$ contracts. The covering @{term:def:endomorphism-monoid/involution} of the double plane lifts to $\sigma$, whose fixed curve is $\bar C$, so the ramification divisor is the @{term:def:codomain-of-a-map/image} of $\bar C$.
From $C = 6H-2\sum_iE_i$ one gets $3e_0 = f^*(\tfrac12C+\sum_iE_i) = \bar C+\sum_if^*E_i$.
The divisor on $(X,e_0)$ is the @{term:def:pullback-of-divisor/pullback} of the ramification locus [@AE23, Ex. 9.20, arXiv v3 p. 33; @AET23, Thm. 1.2 and the paragraph before it, arXiv v3 p. 3].
A @{term:def:k3-surface/k3-surface} with ADE singularities and an effective @{term:def:ample-line-bundle} divisor gives a @{term:def:ksba-compactification/stable-pair} (see [@AEH24, §3A, arXiv v2 p. 7]), and $(X,\eps R)$ is @{term:def:ksba-compactification/stable} exactly when the branch pair is (@ex:degree-two-k3-branch-pair).

(2) $\oF_2^R$ is @{term:def:projective-variety/projective} and its points are @{term:def:ksba-compactification/stable-pairs} (see [@AE23, Thm. 6.13, arXiv v3 p. 17]), and it contains $F_2$ as an open subset because the ramification divisor is @{term:def:recognizable-divisor/recognizable} (see [@AE23, Prop. 6.12 and Ex. 9.20, arXiv v3 pp. 17, 33]). So $Z_P=\bar Z_P\intersect F_2$ is open in $\bar Z_P$. The actual nodal-sextic locus in the normalization of $Z_P$ is the open of [@YZZ25, Theorem 3.4 and Remark 3.10]; it is dense. Over a point [represented]{.other-sense} by an @{term:def:irreducible-closed-subset/irreducible} ten-nodal double plane, the perpendicular root @{term:def:lattice/lattice} to its @{term:def:coble-polarization-classes} in its Picard @{term:def:lattice/lattice} is exactly the @{term:def:lattice/lattice} generated by the ten exceptional $A_1$-roots, by the same [source]{.other-sense} theorem. Thus any preimage in this normalization has the same @{term:def:invariant_coinvariant_lattices/invariant-lattice}, namely the @{term:def:saturation/primitive} closure of the @{term:def:coble-polarization-classes} and these ten roots; the finite map of @prop:coble-plane-model-space(2) has only one preimage there. The @{term:def:codomain-of-a-map/image} of the complement of the actual @{term:def:nodal-enriques-surface/nodal} locus is @{term:def:closed-subset/closed} by finiteness and disjoint from the @{term:def:nodal-enriques-surface/nodal} locus, so the @{term:def:nodal-enriques-surface/nodal} locus is open in $Z_P$ and hence in $\bar Z_P$. Its closure equals $\bar Z_P$ by density. This is the stable-pair closure of the actual @{term:def:nodal-enriques-surface/nodal} locus.
:::

::: {.remark #rmk:coble-plane-model-semitoroidal title="Restriction of the plane-model semifan"}

[@AE23, Prop. 9.4, arXiv v3 p. 30] reads: for @{term:def:saturation/primitive} @{term:not:reflection-groups-sign-convention/hyperbolic} sublattices $M\iscontainedin M'\iscontainedin\lkt$ and $L\in M$, if $R\in\abs L$ is @{term:def:recognizable-divisor/recognizable} for the stack of $M$-quasipolarized surfaces, then its restriction to the stack of $M'$-quasipolarized surfaces is @{term:def:recognizable-divisor/recognizable}, and the @{term:def:semitoroidal-compactification/semifan} for $M'$ is the restriction of the @{term:def:semitoroidal-compactification/semifan} for $M$ to the subspaces $\delta^{\perp}_{M'^{\perp}}/\delta$.
With [@AE23, Thm. 9.1, arXiv v3 p. 29] it gives a semitoroidal normalization.
For the plane model:

- $M=\ZZ e_0$ and $M'=S_\Co$ are @{term:def:saturation/primitive} @{term:not:reflection-groups-sign-convention/hyperbolic} sublattices of $\lkt$, of @{term:def:rank-of-free-module/ranks} $1$ and $11$, and $L=3e_0\in M$.
- $R\in\abs{3e_0}$ is @{term:def:recognizable-divisor/recognizable} for $M$ [@AE23, Ex. 9.20, arXiv v3 p. 33], with @{term:def:semitoroidal-compactification/semifan} the one of [@AET23, Thm. 1.2, arXiv v3 p. 3] (@thm:degree-two-k3-semifan).
- The stack of $M'$-quasipolarized surfaces depends on a very irrational vector of $M'\tensor\RR$ [@AE23, Def. 2.6, arXiv v3 p. 5], and the map to the stack for $M$ needs $j(e_0)$ to be big and @{term:def:nef-cone/nef}. For the vector $h_\varepsilon$ of @lem:coble-hyperplane-class-nef, with very irrational coordinates, it is.

The conclusion is a statement about $F_{S_\Co}=\bD(T_\Co)/\ker\rho$, the space of surfaces with the ten curves ordered, and not about $\bD(T_\Co)/\Gamma_P$: the map from $F_{S_\Co}$ to the pairs forgets the order, so it has @{term:def:degree-of-finite-morphism/degree} $10!$ onto $Z_P$ and is not the embedding that [@AE23, Rem. 6.10 and Prop. 6.12, arXiv v3 p. 17] suppose. So [@AE23, Thm. 9.1] is to be read for the @{term:def:group/group} $\Gamma_P$: the normalization of $\bar Z_P$ is the @{term:def:semitoroidal-compactification} of $\bD(T_\Co)/\Gamma_P$ for the restricted @{term:def:semitoroidal-compactification/semifan}, which is $\Gamma_P$-invariant because the @{term:def:semitoroidal-compactification/semifan} of $F_2$ is invariant under the @{term:def:group/group} of $F_2$.
The restriction statement in [@AE23] uses "the functoriality of the @{term:def:ksba-compactification/stable-pair} and semitoroidal constructions under restriction to Noether--Lefschetz subdomains"; the same step is used for the Enriques locus in the proof of [@AEGS25, Thm. 5.9, arXiv v2 p. 31], for a @{term:def:group/group} that is also a @{term:def:group-orbit/stabilizer} and not a @{term:def:pointwise-stabilizer-of-sublattice} of $M'$.
The normalized-closure assertion is proved below in @thm:coble-semitoroidal-normalized-closure and applied in @cor:coble-polarized-semitoroidal-closures.

A second published statement applies to the divisor of (1): for a @{term:def:k3-surface/k3-surface} with a nonsymplectic @{term:def:group-orbit}, a combination of fixed curves and of $(-2)$-curves of the generic Picard @{term:def:lattice/lattice} that is big and @{term:def:nef-cone/nef} is said to be @{term:def:recognizable-divisor/recognizable} "with the same proof" [@AEH24, §5B, arXiv v2 p. 17]. The divisor $\bar C+\sum_if^*E_i$ is such a combination. The ten curves are not preserved by the monodromy of $\bD(T_\Co)/\Orth(T_\Co)$, so the statement is again one about a cover.
:::

::: {.theorem #thm:coble-degree-two-compactification title="The compactification by the degree-$2$ polarization"}

Let $\overline{\fentwo}$ be the @{term:def:ksba-compactification/ksba-compactification} of [@AEGS25, Def. 2.10, arXiv v2 p. 8], let $\overline{\fentwo}^{\mcf}$ be the @{term:def:semitoroidal-compactification} that is its normalization [@AEGS25, Thm. 5.9, arXiv v2 p. 31], and let $\Delta_2\definedas\mch_{-2}/\gent\iscontainedin\fentwo$ be the Coble divisor.

1. For an @{term:def:nodal-enriques-surface/unnodal} surface $S$ with a degree-$2$ @{term:def:numerical-polarization/polarization} $h$, the pair $\qty{S,\tfrac12C+\eps W}$ of @thm:coble-pair-ksba is @{term:def:ksba-compactification/ksba-stable}, where $W$ is the fixed curve of the deck transformation of the map given by $\abs{2h}$. A @{term:def:picard-general-coble} surface is @{term:def:unnodal-coble-point-set/unnodal} (@lem:coble-k3-negative-curves(4)).
2. The @{term:def:codomain-of-a-map/image} $\bar\Delta$ of the closure $W_\Delta$ of $\Delta_2$ in $\overline{\fentwo}^{\mcf}$ is a @{term:def:closed-subset} of the @{term:def:projective-variety} $\overline{\fentwo}$, whose points are @{term:def:ksba-compactification/ksba-stable-pairs}.
3. The normalization of $W_\Delta$ is a normal compactification of $\bD(T_\Co)/R_{\gent}$, and it maps finitely onto $\bar\Delta$. This map is birational exactly when the map $\fentwo\to\overline{\fentwo}$ is generically @{term:def:injective-map/injective} on $\Delta_2$.
:::

::: {.proof}

(1) is @thm:coble-pair-ksba.
(2) The normalization map is finite, so the @{term:def:codomain-of-a-map/image} of the @{term:def:closed-subset/closed-set} $W_\Delta$ is @{term:def:closed-subset/closed}, and it is the closure of the @{term:def:codomain-of-a-map/image} of $\Delta_2$.
(3) $\overline{\fentwo}^{\mcf}$ contains $\fentwo$ as an open subset, so $\Delta_2$ is open in $W_\Delta$, and the normalization of $W_\Delta$ contains the normalization of $\Delta_2$ as an open dense subset; the latter is $\bD(T_\Co)/R_{\gent}$ by @thm:normalization. The map to $\bar\Delta$ is the composite of two finite maps, and a finite surjective map of @{term:def:irreducible-closed-subset/irreducible} varieties is birational exactly when it is generically @{term:def:injective-map/injective}.
:::

::: {.proposition #prop:coble-nodal-ksba-specialization title="The stable pair at the general Coble period"}

At a @{term:def:picard-general-coble} point of $\Delta_2$ in the non-unigonal degree-$2$ model, write $S$ for the smooth @{term:def:coble-surface}, $C$ for its anti-bicanonical curve, and $W$ for the divisorial fixed locus of the degree-$2$ deck transformation. Let $\mu\colon S\to Z$ contract $C$, and let $\bar W=\mu_*W$. For the rational coefficient $0<\eps\ll1$ of [@AEGS25, Def. 2.10], the pair assigned to this @{term:def:period-map/period} by the normalization map $\overline{\fentwo}^{\mcf}\to\overline{\fentwo}$ is $(Z,\eps\bar W)$.

:::

::: {.proof}

**The parameter and its smoothing.** Use the non-unigonal diagram [@AEGS25, §2.1, pp. 584--585] with $Y=\PP^1\times\PP^1$, $\tau(x,y)=(-x,-y)$, and $D=Y/\tau$. The discriminant is the locus with a node fixed by the lifted @{term:def:enriques-surface/enriques-involution} (see [@AEGS25, Def. 2.7 and the discussion following it, p. 587]); the unigonal locus is a distinct Heegner divisor there. At the @{term:def:picard-general-coble} Coble @{term:def:period-map/period} the @{term:def:orthogonal-complement/orthogonal-complement} of $\tilde h$ in $S_\Co$ is $(\generators{-1}\perp\generators{-2}\perp E_8)(2)$, with just the two opposite roots $\pm\delta$ (@prop:coble-degree-two-space). Thus the degree-four K3 model has exactly the one contracted $(-2)$-curve, and in the non-unigonal model its double-cover branch divisor has precisely an @{term:def:nodal-curve} at one fixed point of $\tau$ and no other singularities. This is the degree-two Coble model of [@DK13, §8, p. 522]. This locus is dense in the Coble divisor.

Take the invariant branch section $f_0\in H^0(Y,\OO_Y(4,4))^\tau$ of this model, with $f_0(p)=0$ at that fixed point. Choose an invariant section $g$ nonzero at $p$ and a pencil $f_t=f_0+tg$ whose general member is smooth and misses all four fixed points. Such a pencil exists: the four corner monomials span the values at the four fixed points and generate the line bundle everywhere, so the invariant @{term:def:linear-system-divisors/linear-system} is @{term:def:base-point-free-linear-system/base-point-free} and Bertini applies. After shrinking the @{term:def:base-scheme/base} curve $A$ about $0$, the only singular branch @{term:def:base-scheme/fibre} is the central one. Let $\pi\colon\mathcal X\to Y\times A$ be the finite @{term:def:flat-morphism/flat} double cover given in the total space of $\OO_Y(2,2)$ by $z^2=f_t$. Let $\mathcal R=(z=0)$ and let $\iota$ be the lift of $\tau$ acting as minus the natural linearization on the covering coordinate. Its fixed locus consists of the central point over $p$: the natural linearization of $\OO_Y(2,2)$ has eigenvalue $+1$ at each fixed point of $\tau$. Put $q\colon\mathcal X\to\mathcal Z=\mathcal X/\iota$, and let $\mathcal W=\mathcal R/\iota\subset\mathcal Z$. The quotient is @{term:def:projective-variety/projective} and @{term:def:flat-morphism/flat} over $A$; invariants are a direct summand over the characteristic-zero @{term:def:base-scheme/base}, and taking them @{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change}. The branch divisor and hence $\mathcal R$ are @{term:def:flat-morphism/flat} over $A$, and exactness of invariants gives the @{term:def:flat-morphism/flat} @{term:def:closed-subset/closed} divisor $\mathcal W$ with the stated @{term:def:base-scheme/fibres}. Away from the central fixed point $q$ is étale of @{term:def:degree-of-finite-morphism/degree} two. The generic @{term:def:base-scheme/fibre} $(\mathcal Z_t,\eps\mathcal W_t)$ is precisely the pair in [@AEGS25, §2.1, Def. 2.10].

**Stability, including the singular point.** The double-cover @{term:def:canonical-bundle} formula gives $K_{\mathcal X_t}\sim0$ and $\mathcal R_t\sim\pi_t^*\OO_Y(2,2)$, which is @{term:def:ample-line-bundle}. The surfaces $\mathcal X_t$ are normal, and at the central $A_1$ point the pair is analytically $(\{xy=z^2\},\eps(z=0))$. The finite cover $(u,v)\mapsto(u^2,v^2,uv)$ is étale in codimension one and pulls the boundary back to the two coordinate axes, each with coefficient $\eps$. That pair on $\AA^2$ is log @{term:def:mmp-singularities/canonical} for $0<\eps\le1$. For a finite @{term:def:cells/morphism} in @{term:def:characteristic-of-field/characteristic} zero with $K_{X'}+B'=\nu^*(K_X+B)$, log canonicity is equivalent upstairs and downstairs [@KM98, Prop. 5.20]. Applying this first to the $A_1$ chart and then to $q_t$ proves log canonicity on $\mathcal Z_t$. The latter equality of log @{term:def:canonical-bundle/canonical-divisors} holds because the quotient is étale in codimension one, and the divisors are rational Cartier: sufficiently divisible powers of the naturally linearized $\omega_{\mathcal X/A}$ and $\OO_{\mathcal X}(\mathcal R)$ descend to the quotient (the square of a linearized line bundle has trivial @{term:def:group-orbit/stabilizer} actions for this order-two @{term:def:group/group}). Thus $q_t^*(K_{\mathcal Z_t}+\eps\mathcal W_t)\sim_\QQ\eps\mathcal R_t$ is @{term:def:ample-line-bundle}; finite surjective @{term:def:pullback-of-divisor/pullback} detects ampleness. Every @{term:def:base-scheme/fibre} is normal, so log canonicity gives semi-log canonicity.

For the family condition, for each $m\in\ZZ$ and integer $k$ the sheaf
$$
\qty{q_*(\omega_{\mathcal X/A}^{\otimes m}(k\mathcal R))}^\iota
$$
is @{term:def:flat-morphism/flat} over $A$ and @{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change}, since the relative dualizing sheaf of the double cover is [invertible]{.other-sense} and compatible with @{term:def:base-scheme/base-change}, the @{term:def:cells/morphism} $q$ is finite, and the invariant projector is $(1+\iota)/2$. On every @{term:def:base-scheme/fibre} it is $S_2$: the @{term:def:codomain-of-a-map/source} is a Cohen--Macaulay hypersurface, an @{term:def:finite-locally-free-module/invertible-sheaf} has depth two at its @{term:def:closed-subset/closed} points, and depth at a @{term:def:closed-subset/closed} point of the finite @{term:def:codomain-of-a-map/target} is computed by local cohomology supported on its finite @{term:def:codomain-of-a-map/inverse-image}. Taking a direct summand @{term:def:group-orbit/preserves} this depth bound. On the complement of the fixed point it is the usual descended log pluricanonical sheaf. Fibrewise $S_2$ extension across the codimension-two exceptional set therefore identifies these sheaves with the relative reflexive log pluricanonical sheaves, also after @{term:def:base-scheme/base-change}: the base-changed modules are @{term:def:flat-morphism/flat} with $S_2$ @{term:def:base-scheme/fibres} and hence have relative depth at least two along that set. Taking $k=\lfloor m\eps\rfloor$ gives the base-change condition for the @{term:def:ksba-compactification/stable-pair} family; sufficiently divisible $m$ give an [invertible]{.other-sense} @{term:def:ample-line-bundle/relatively-ample} sheaf.

The point of the @{term:def:hsd-period-domain/period} quotient. The central @{term:def:k3-surface/k3-surface} has an $A_1$ singularity and the lifted @{term:def:endomorphism-monoid/involution} fixes its node; by @prop:coble-quarter-singularity the central quotient is $Z$ and its @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} is $S$. The @{term:def:strict-transform} of $\mathcal W_0$ on $S$ is $W$: off the contracted curve both are the divisorial ramification of the map to $D$, and the @{term:def:strict-transform} is determined there. The @{term:def:period-map/periods} of the smooth members specialize to the central discriminant @{term:def:period-map/period}: after the quadratic @{term:def:base-scheme/base-change} of the $A_1$ smoothing, simultaneous resolution gives a smooth K3 family, with the @{term:def:numerical-polarization/polarization} pulled back from $Y$ and with the vanishing root $\delta$ algebraic at the central @{term:def:period-map/period}. The polarized @{term:def:hsd-period-domain/period} quotient in [@AEGS25, Defs. 2.5--2.7] identifies this limit with the degree-$2$ Coble point. Equivalently, the two rulings on $Y$ give the two half-pencil classes on the quotient resolution: each @{term:def:pullback-of-divisor/pullback} of a ruling has square zero, and their intersection upstairs is two, so their descended classes have intersection one. The line bundles descend on the central quotient by choosing the sign of each linearization to be trivial at its only fixed point; pulling back to $S$ gives $F_1,F_2$ perpendicular to $C$. Their sum is $h$ and its @{term:def:pullback-of-divisor/pullback} to the resolved K3 is the class $\tilde h$ of Def. 2.5.

The @{term:def:ksba-compactification/stable-pair} family gives a classifying map to the proper separated KSBA space. By [@AEGS25, Thm. 5.9] the normalization map agrees on the smooth Enriques locus with this classifying map, and two maps agreeing on the punctured curve agree at the central point by separatedness. The pair at that point is consequently $(Z,\eps\bar W)$. This is distinct from the pair on the smooth resolution in @thm:coble-pair-ksba.

:::

::: {.proposition #prop:coble-two-pair-log-volumes title="Log divisors and volumes of the two degree-two Coble pairs"}

In the setting of @prop:coble-nodal-ksba-specialization, use the same sufficiently small positive rational $\eps$ for the @{term:def:ksba-compactification/stable} resolved pair $(S,\frac12C+\eps W)$ and the contracted @{term:def:ksba-compactification/stable-pair} $(Z,\eps\bar W)$. Then
$$
\mu^*(K_Z+\eps\bar W)=K_S+\frac{1+\eps}{2}C+\eps W,
$$
whereas $K_S+\frac12C+\eps W\sim_\QQ\eps W$. Their log @{term:def:mmp-singularities/canonical} volumes are respectively $8\eps^2$ for the contracted pair and $7\eps^2$ for the resolved pair.
:::

::: {.proof}

By @prop:coble-pair-class, $C^2=-4$, $W^2=7$ and $W\cdot C=2$. The relation $C\sim-2K_S$ gives $K_S\cdot C=2$. Both $\mu^*\bar W-W$ and $\mu^*K_Z-K_S$ are rational multiples of $C$. Intersection with $C$, using the projection formula, gives coefficient $1/2$ in each case. This proves the log-divisor formula. The log divisors are @{term:def:ample-line-bundle} on their respective @{term:def:ksba-compactification/stable} surfaces, and the square of a rational Cartier divisor is preserved by birational @{term:def:pullback-of-divisor/pullback}. The two volumes are therefore
$$
\eps^2(W+C/2)^2=\eps^2(7+2-1)=8\eps^2,\qquad \eps^2 W^2=7\eps^2.
$$
:::

::: {.theorem #thm:coble-two-pair-arcwise-models title="The two stable reductions on one trait"}
Fix $\eps$ as in @prop:coble-two-pair-log-volumes. Let $U$ be the common dense locus of numerical degree-two Coble data on which both stable-pair constructions above are defined. Let $Y_{\mathrm{res}}$ and $Y_{\mathrm{con}}$ be the normalizations of the respective reduced coarse KSBA closures of $(S,\frac12C+\eps W)$ and $(Z,\eps\bar W)$, in their own stable-pair moduli spaces, in particular with their different log volumes. Over $U$, contraction and @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} identify the general @{term:def:isomorphism-of-objects/isomorphism} classes, recovering $h$ from $W\sim K_S+2h$ as in @cor:coble-degree-two-ksba-normalization.

Put $c_0=1/2$ and $c_1=(1+\eps)/2$. Let $(T,0)$ be a trait over $\CC$ whose generic point lies in $U$. After one common finite @{term:def:base-scheme/base} extension, choose the @{term:def:ksba-compactification/stable} reduction $f_0:(X_0,\Delta_0)\to T$ of $(S,c_0C+\eps W)$, and the @{term:def:ksba-compactification/stable} reduction $f_1:(X_1,\Delta_1)\to T$ of the [canonical]{.other-sense} model of $(S,c_1C+\eps W)$. Thus the generic family of $f_1$ is $(Z,\eps\bar W)$; the first marked divisor is zero, since $K_S+c_1C+\eps W$ is big and @{term:def:nef-cone/nef} but not @{term:def:ample-line-bundle}. Write $F_i$ for the reduced special @{term:def:base-scheme/fibre} of $X_i$.

There is a [regular]{.other-sense} @{term:def:projective-variety/projective} common log resolution $M\to T$ with birational @{term:def:cells/morphisms} $p_i:M\to X_i$ such that, for each $i$,
$$X_i\simeq\operatorname{Proj}_T\bigoplus_m f_{M*}\OO_M(mD_i),$$
where, in the same divisible Veronese indexing,
$$D_i=K_{M/T}+V+H+c_iC_M+\eps W_M.$$
Here $V$ is the reduced special @{term:def:base-scheme/fibre}, $H$ is the reduced sum of all @{term:def:base-scheme/horizontal} primes exceptional over $S_\eta$, and $C_M,W_M$ are the closures of the generic divisors. The output and its divisor are independent of the common log resolution and of the generic modification. In the second model the first marked divisor is zero, so it is the contracted @{term:def:ksba-compactification/stable} reduction.

If $V_j$ maps birationally onto a component $F_{ij}$ of $F_i$, write $g:V_j\to B_{ij}$ for the induced map to its normalization, $G_{ij}$ for its reduced preimage of the conductor, and $\Delta_{ij}^{\nu}$ for the pulled-back @{term:conv:stable-subgroup/stable} boundary. Thus $K_{B_{ij}}+G_{ij}+\Delta_{ij}^{\nu}$ is the different of $(X_i,\Delta_i+F_i)$ along $F_{ij}$; the total space $X_i$ is normal, so no total-space double locus contributes along $F_{ij}$. Write $\Phi=f_M^*(0)=\sum_km_kV_k$ for the full special @{term:def:base-scheme/fibre}. Then $m_j=1$, and the [exact]{.other-sense} normalization-conductor [comparison]{.other-sense} is
$$K_{V_j}+\sum_{k\ne j}V_k|_{V_j}+H|_{V_j}+c_iC_M|_{V_j}+\eps W_M|_{V_j}
\sim_{\QQ}g^*(K_{B_{ij}}+G_{ij}+\Delta_{ij}^{\nu})+E_i|_{V_j},$$
with $E_i|_{V_j}\ge0$.
:::

::: {.proof}
Flatness and the reduced $S_2$ @{term:def:base-scheme/fibres} make the total spaces normal. Indeed, the total space satisfies $S_2$: over the special point flatness adds the uniformizer to a [regular]{.other-sense} sequence, while the generic surface is already normal. At a codimension-one point of $X_i$ over $0$, the total local ring is one-dimensional and the uniformizer generates its [maximal]{.other-sense} ideal because the quotient by it is the reduced local ring of the special @{term:def:base-scheme/fibre}. At a codimension-one point over the generic point, normality of the generic surface gives regularity. Serre's criterion applies. Consequently $(X_i,\Delta_i+F_i)$ is log @{term:def:mmp-singularities/canonical} by the stable-family condition, equivalently inversion of [adjunction]{.other-sense} over the trait.

A common [regular]{.other-sense} log resolution exists with all the stated supports in simple normal crossings. Put $L_i=K_{X_i/T}+\Delta_i+F_i$. Write $E_i=D_i-p_i^*L_i$. At a prime divisor not exceptional for $p_i$, the two local rings at its generic point are the same discrete valuation ring, so the coefficient in $E_i$ vanishes. At a vertical exceptional prime it is @{term:def:discrepancy} plus one, hence nonnegative by log canonicity, [even]{.other-sense} if the full special @{term:def:base-scheme/fibre} pulls back with multiplicity greater than one. For $P\subseteq H$, restrict to the generic @{term:def:base-scheme/fibre}: the discrepancy-plus-one coefficient is again nonnegative for either endpoint. The remaining possibility is $P=C_M$. At $i=1$, @prop:coble-two-pair-log-volumes gives the [exact]{.other-sense} coefficient zero there; at $i=0$, $C_M$ is not exceptional. These cases cover every prime, so $E_i$ is effective and $p_i$-exceptional.

For every sufficiently divisible $m$, normality gives $(p_i)_*\OO_M(mE_i)=\OO_{X_i}$: a @{term:def:pullback-of-divisor/pullback} with a pole along a prime divisor of $X_i$ cannot have that pole cancelled by the exceptional divisor $mE_i$. Thus
$$ (p_i)_*\OO_M(mD_i)=\OO_{X_i}(mL_i).$$
After applying $f_{i*}$, the equalities are exactly the section rings in the statement. Relative ampleness of $K_{X_i/T}+\Delta_i$ recovers $X_i$ as their relative Proj after the same Veronese reindexing; finite generation follows because the @{term:def:codomain-of-a-map/target} is already a @{term:def:ksba-compactification/stable} reduction. Since $F_i=f_i^*(0)$, the [twist]{.other-sense} by the pulled-back special @{term:def:base-scheme/fibre} does not alter relative Proj. For independence on a fixed arc, dominate two common models by $q:N\to M$. The same four-case calculation gives $D_{N,i}=q^*D_{M,i}+E$ with $E\ge0$ exceptional, and normality gives $q_*\OO_N(mE)=\OO_M$. Common domination makes the resulting section-ring identifications transitive. This proves independence for the fixed arc and its @{term:def:ksba-compactification/stable} reductions.

Since $p_i^*F_i=\Phi$ is the full special @{term:def:base-scheme/fibre} and $F_i$ is reduced, the component $V_j$ dominating a component of $F_i$ has $m_j=1$; no multiplicity is claimed for other components. By absolute @{term:not:divisor-adjunction/adjunction} and $K_{M/T}=K_M-\Phi$,
$$
(K_{M/T}+V)|_{V_j}
= K_{V_j}+(V-V_j)|_{V_j}-\Phi|_{V_j}
\sim_{\QQ} K_{V_j}+\sum_{k\ne j}V_k|_{V_j},
$$
because $\Phi|_{V_j}$ is the @{term:def:pullback-of-divisor/pullback} of a point divisor on $T$ and hence trivial in divisor class, whatever the $m_k$ are. On the other hand, normalization @{term:not:divisor-adjunction/adjunction} for the special slc component gives $(K_{X_i/T}+\Delta_i+F_i)|_{F_{ij}}$ as $K_{B_{ij}}+G_{ij}+\Delta_{ij}^{\nu}$. Restricting $D_i=p_i^*L_i+E_i$ therefore gives the displayed formula. No restriction of $E_i$ contains $V_j$, so it is effective. The @{term:def:pullback-of-divisor/pullback} of each special @{term:def:base-scheme/fibre} is trivial in divisor class.
:::

::: {.theorem #thm:coble-weighted-model-over-graph title="The normal coarse closure over the normalized graph"}
Keep $U$, $Y_{\mathrm{res}}$ and $Y_{\mathrm{con}}$ as in @thm:coble-two-pair-arcwise-models, and let $G$ be the reduced closure of the graph over $U$ in $Y_{\mathrm{res}}\times Y_{\mathrm{con}}$, with normalization $\nu:G^{\nu}\to G$. Choose a rational $\eps'$ with $\eps<\eps'\le1/2$, and put $a=(c_1,\eps')$, $b_i=(c_i,\eps)$. After shrinking the dense locus to the log-terminal simple-normal-crossing pairs, there are a proper normal variety $Y_a$ and proper birational @{term:def:cells/morphisms}
$$\phi_0:Y_a\longrightarrow Y_{\mathrm{res}},\qquad
\phi_1:Y_a\longrightarrow Y_{\mathrm{con}}.$$
Their product lifts uniquely to a proper birational surjection $q:Y_a\to G^{\nu}$ with $\phi_i=\pi_i\circ q$, where $\pi_i:G^{\nu}\to Y_i$ are the two graph projections. Neither $\phi_i$ nor $q$ is asserted to be finite.
:::

::: {.proof}
The affine formula
$$K_S+c_1C+\eps'W=\mu^*(K_Z+\eps\bar W)+(\eps'-\eps)W$$
shows that the $a$-pair is @{term:def:ksba-compactification/stable}: the @{term:def:pullback-of-divisor/pullback} is big and @{term:def:nef-cone/nef} and the added divisor is @{term:def:ample-line-bundle}. After shrinking to transverse simple-normal-crossing boundaries, the boundary coefficients are less than one, so the pair is log @{term:def:mmp-singularities/terminal}. At $b_0$ the original resolved pair is @{term:def:ample-line-bundle}; at $b_1$ the identity of @prop:coble-two-pair-log-volumes makes it big and @{term:def:nef-cone/nef}, with [canonical]{.other-sense} model $(Z,\eps\bar W)$. The first divisor in this [canonical]{.other-sense} model is zero. This is compatible with the marked-family definition: coefficient $c_1$ stays positive while the zero divisor occupies the first label. Every prime divisor in a marked family must dominate the @{term:def:base-scheme/base}, so that label stays empty on the @{term:def:irreducible-closed-subset/irreducible} contracted closure.

Apply the normalized wall-crossing construction of Ascher--Bejleri--Inchiostro--Patakfalvi [@ABIP23], to a quasicompact @{term:def:locally-closed-subset/locally-closed} log-terminal $a$-stable substack having the generic locus as a dense open. Definitions 1.3 and 1.6 formalize the three normalized closures, and Definition 7.3 applied independently to $a\mapsto b_0$ and $a\mapsto b_1$ supplies two reductions. Theorem 1.8 gives the marked normalized families and Theorem 1.9 the quasi-finite normalized $\beta$-steps. Tame finite @{term:def:group/group} quotients make the coarse space of a normal stack normal; normalizing a reduced proper stack then has the corresponding normalization on coarse spaces.

ABIP Definitions 2.7, 2.11, and 2.12 provide the relative-divisor and marked-family conditions; Remarks 2.8--2.9 and the paragraph following Remark 2.9 give the generic Cartier condition and the divisorial @{term:def:pullback-of-divisor/pullback} operation with a common denominator. The forgetful map has finite @{term:def:base-scheme/geometric-fibres}: the labels' supports lie inside a fixed weighted sum and their positive weights bound the finitely many nonnegative integral multiplicities at each prime. Over a normal trait, extend a generic marking by divisorial closure, with no added vertical divisors. Its new supports stay inside those of the slc @{term:conv:stable-subgroup/stable} boundary, so Kollár's Mumford condition in *Families of varieties of general type*, Temporary Definition 4.2.4, is inherited: an slc pair is smooth at the generic support points. Flatness of the @{term:def:base-scheme/horizontal} closure follows from the absence of base-parameter @{term:def:torsion-module/torsion}; its support has pure one-dimensional @{term:def:base-scheme/fibres} by the principal ideal theorem, and properness gives nonempty specialization of every @{term:def:base-scheme/horizontal} component. At each such generic support point the @{term:def:cells/morphism} is smooth; after localizing to that smooth locus, Kollár's Theorem 4.4 gives the required relative Cartier property there. With those four conditions, ABIP's cited @{term:def:pullback-of-divisor/pullback} operation applies to every further @{term:def:base-scheme/base-change} and two closures with a common generic marking coincide. Hence the valuative criterion gives properness.

The set-theoretic map $\varphi_t$ in ABIP Definition 1.6 takes a marked generic object to the [canonical]{.other-sense} model of its prescribed marked divisors. The labels on each reduction's source-normalized family are therefore exactly those prescribed by the [source]{.other-sense} family on its dense open. On this dense open, forgetting labels is the identity on each of the two original manuscript closures. Consequently the restriction to the normalized @{term:def:codomain-of-a-map/image} closure is proper and birational, and is a finite birational @{term:def:isomorphism-of-objects/isomorphism} of the normal coarse closures.

On the generic locus the reduction at $b_0$ leaves both $S,C,W$ unchanged. At $b_1$, @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of the unique [cyclic]{.other-sense} quotient singularity of type $\frac14(1,1)$ recovers $S,C$ and the @{term:def:strict-transform} of $W$, and $W\sim K_S+2h$ recovers $h$ as in @cor:coble-degree-two-ksba-normalization. Hence the reductions are generically one-to-one on coarse points and birational. The generic identifications of the graph show that the product @{term:def:landing-factorization/lands-in} $G$; density and properness give surjectivity there, and normality gives the unique lift $q$ to $G^{\nu}$.
:::

::: {.proposition #prop:coble-normalized-graph-fibre-criterion title="Fibre criterion for the normalized graph"}
Use the notation of @thm:coble-weighted-model-over-graph. For $e\in\{0,1\}$, the following are equivalent.

1. $\pi_e$ is an @{term:def:isomorphism-of-objects/isomorphism}.
2. $\pi_e$ has finite @{term:def:base-scheme/fibres}.
3. $\phi_{1-e}$ is constant on every @{term:def:base-scheme/fibre} of $\phi_e$.
4. There is a @{term:def:cells/morphism} $\psi:Y_e\to Y_{1-e}$ with $\phi_{1-e}=\psi\circ\phi_e$.

Nonfiniteness of $\pi_e$ is therefore equivalent to the existence of an integral @{term:def:projective-variety/projective} curve $L\subset Y_a$ for which $\phi_e(L)$ is a point but $\phi_{1-e}(L)$ is a curve. A curve contracted by both reductions is inconclusive, because it disappears in $q$. In particular, the @{term:def:base-scheme/fibres} of $\phi_0,\phi_1$ are not equivalent to the graph @{term:def:base-scheme/fibres} $\pi_0,\pi_1$.
:::

::: {.proof}
Fix $e=0$; reversing the indices proves the other case. Surjectivity of $q$ gives $q(\phi_0^{-1}(y))=\pi_0^{-1}(y)$ for every $y\in Y_0$. Properness makes a quasi-finite $\pi_0$ finite, and normality of $Y_0$ then makes a finite birational map an @{term:def:isomorphism-of-objects/isomorphism}. If it is an @{term:def:isomorphism-of-objects/isomorphism}, $\psi=\pi_1\circ\pi_0^{-1}$ supplies the last property, which plainly makes $\phi_1$ constant on every @{term:def:base-scheme/fibre} of $\phi_0$.

Conversely suppose $\phi_1$ is constant on every such @{term:def:base-scheme/fibre}. Zariski's main theorem makes the @{term:def:base-scheme/fibre} $F=\phi_0^{-1}(y)$ connected. It therefore maps to one point of $G$, and finiteness of $\nu$ makes $q(F)$ a point because $q(F)$ is also connected. If constancy fails on some @{term:def:base-scheme/fibre}, choose a curve $L$ there on which $\phi_1$ is nonconstant; then $q(L)$ is a curve over $y$. The map $q$ contracts every curve contracted by both $\phi_0$ and $\phi_1$.
:::

::: {.proposition #prop:cusp2-two-a7-cover-model title="Conditional two-$A_7$ normal form at the primed cusp-two wall"}
On a trait whose primed central model has the cusp-two Type III $A_{15}$ configuration, suppose that the two normalized @{term:def:ksba-compactification/stable} cover components have a common @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} $\pi_i:\widetilde V\to V_i$ on which the prescribed roots are [represented]{.other-sense} by effective @{term:def:irreducible-closed-subset/irreducible} $(-2)$-curves disjoint from the conductor. Write $L_0,L_1$ for the @{term:def:ample-line-bundle} @{term:def:ksba-compactification/stable} log @{term:def:numerical-polarization/polarizations} divided by the common positive coefficient $\eps$, and suppose that $A=\pi_1^*L_1$ is @{term:def:orthogonal-complement/orthogonal} to the whole chain, which $\pi_1$ contracts. Also assume that the exceptional correction for the $c_0$ coefficient is supported in that chain. Then the contraction on this fixed common resolution is forced as follows: two outer $A_7$ chains contract, and the middle curve survives with square $-1/4$. Its contraction recovers the $c_1$ component. The conductor boundary and its gluing are unchanged by these contractions.

Explicitly, let $\psi:X\to S$ be the generic @{term:not:coble-ten-point-blowup/k3-double-cover}, $E$ the reduced @{term:def:codomain-of-a-map/inverse-image} of $C$, and $R_0=\psi^*W$. Put $A=R_0+E$. Then the two cover divisors are $K_X+\eps(A-E)$ at $c_0$ and $K_X+\eps A$ at $c_1$. On the ordered chain $E_1,\ldots,E_{15}$ with $E=E_8$,
$$
(A-E)\cdot E_i=(0,0,0,0,0,0,-1,2,-1,0,0,0,0,0,0),
$$
so $A-E$ is not @{term:def:nef-cone/nef} on the unchanged smooth chain: in particular, the outer neighbouring curves have negative @{term:def:degree-line-bundle-curve/degree}, although their sum with the middle curve and the affine null vector have @{term:def:degree-line-bundle-curve/degree} zero. Thus $A-E$ cannot be used with the big-and-nef section-ring argument of the unmodified cusp-$245$ @{term:def:dlt-model/half-divisor-model}. Both outer contractions are necessary.

Write $\pi_0^*L_0=A-E-F$ for the @{term:def:numerical-polarization/polarization} of the normalized $c_0$ candidate, with $F\ge0$ chain-supported. Contracted chain curves have intersection zero, while every uncontracted chain curve has positive intersection. There is exactly one such effective $F$, namely
$F_8=0,\qquad F_i=\frac{\min(i,16-i)}8\qquad(i\ne8).$
Consequently, with $\widetilde E=E+F=\pi_0^*\bar E$ and $P=A-\widetilde E$, one has
$\bar E^2=\widetilde E^2=-\frac14,\qquad
P\cdot\widetilde E=\frac14,\qquad P^2=A^2-\frac14,\qquad A\cdot\widetilde E=0.$
These are @{term:def:intersection-number-divisor-curve/intersection-numbers} on $\widetilde V$, equivalently the rational @{term:def:intersection-number-divisor-curve/intersection-numbers} on $V_0$ computed by @{term:def:pullback-of-divisor/pullback}.
:::

::: {.proof}
The @{term:def:pullback-of-divisor/pullback} identities on the double cover follow from $K_X=\psi^*K_S+E$ and $\psi^*C=2E$. By hypothesis, $A$ is the @{term:def:pullback-of-divisor/pullback} of the rescaled @{term:def:ksba-compactification/stable} @{term:def:ample-line-bundle/ample-class} $L_1$ after the $c_1$ contraction, so it is @{term:def:orthogonal-complement/orthogonal} to every chain curve, while $E_i^2=-2$. Crepancy gives $K_{\widetilde V}\cdot E_i=0$, and $K_{\widetilde V}+\widetilde D\sim0$ on the @{term:def:anticanonical-pair} gives $\widetilde D\cdot E_i=0$. The disjointness hypothesis excludes chain curves from the support of $\widetilde D$; vanishing @{term:def:intersection-number-divisor-curve/intersection-numbers} alone would permit cancellations between its components.

Let $Q$ be the negative @{term:def:cartan-matrix} of the $A_{15}$ chain, put $M=-Q$, and let $e_8$ denote its eighth coordinate vector. Thus $M$ is @{term:def:definiteness/positive-definite}. Write $f=(F_i)$ and $r=-Qe_8$. The intersections of $P=A-E-F$ with the chain form the vector
$$
p=r-Qf=r+Mf.
$$
Effectivity of the exceptional correction, nefness of the @{term:def:pullback-of-divisor/pullback}, and its vanishing on the support of that correction give
$$
f\ge0,\qquad p\ge0,\qquad f^Tp=0.
$$
Every chain curve that is not contracted has strictly positive @{term:def:degree-line-bundle-curve/degree}, because $L_0$ is @{term:def:ample-line-bundle}.

The coefficients displayed in the statement satisfy these conditions: taking $F_0=F_{16}=0$, the consecutive second-difference equations give $p_i=0$ for $i\ne8$ and $p_8=1/4$. They are the unique solution. Indeed, if $g\ge0$ and $q=r+Mg\ge0$ are another solution with $g^Tq=0$, then
$$
(f-g)^TM(f-g)
 =(f-g)^T(p-q)
 =-f^Tq-g^Tp\le0.
$$
Positive definiteness forces $f=g$. Since $p$ vanishes exactly on the two outer chains and is positive at the middle curve, ampleness identifies exactly those outer chains as the exceptional set of $\pi_0$.

The divisor $E+F$ has @{term:def:degree-line-bundle-curve/degree} zero on both contracted chains and pushes forward to the middle curve $\bar E$, so it is its rational @{term:def:pullback-of-divisor/pullback}. Directly,
$$
E\cdot F=\frac74,\qquad F^2=-\frac74,\qquad
(E+F)^2=-2+2\frac74-\frac74=-\frac14.
$$
Orthogonality of $A$ gives all the remaining displayed intersection identities. Contracting $\bar E$ then contracts the entire $A_{15}$ chain and recovers the prescribed $c_1$ contraction. Because the chain is disjoint from the conductor, both contractions are @{term:def:isomorphism-of-objects/isomorphisms} near the conductor and preserve its marked gluing. The calculation in `computations/reports/coble_650-cusp2-two-a7.py` gives the same solution.

:::


::: {.remark #rmk:cusp2-two-a7-action-obstruction title="The root action does not preserve the two-$A_7$ contraction"}
[Even]{.other-sense} under the common-resolution and effective-root hypotheses of @prop:cusp2-two-a7-cover-model, that numerical candidate is not a component-preserving equivariant model for the prescribed root action. @{term:def:reflection-in-a-vector/initial-reflection} in the middle root sends the outer class $E_7$ to $E_7+E_8$. Its @{term:def:codomain-of-a-map/image} modulo the span of the discarded side chains is the nonzero class of $\bar E$. The standard prescribed composite sends the same outer class to $-(E_8+E_9)$, whose @{term:def:codomain-of-a-map/image} is likewise nonzero. Under the alternative sign convention it would negate the retained effective $\bar E$, impossible against its positive @{term:def:numerical-polarization/polarization} @{term:def:numerical-polarization/degree}. Thus the contraction @{term:def:kernel-cokernel} is not preserved.

Consequently any model with a [regular]{.other-sense} prescribed @{term:def:endomorphism-monoid/involution} must either permute components or contain additional effective components receiving those classes. Such a realization, together with its quotient and conductor @{term:def:pullback-square/pushout}, is sought in @qst:coble-resolved-contracted-ksba-comparison. The @{term:def:lattice/lattice} calculation is recorded in `computations/reports/coble_650-root-mmp.py` and `coble_650-root-mmp-run.txt`.
:::

::: {.proposition #prop:coble-reduced-curve-gluing-rigidity title="Finite reduced-curve gluing over fixed normalized components"}
Fix the normalized polarized components of an slc @{term:def:ksba-compactification/stable} surface pair, including their @{term:def:ample-line-bundle} boundaries, differents, marked conductor curves and incidence graph. Assume that all identification gluings take place on reduced conductor curves with marked point data, not on arbitrary nonreduced gluing @{term:def:scheme-as-lrs/schemes}. Then there are only finitely many @{term:def:ksba-compactification/stable-pairs} obtainable from these data. There are also only finitely many prescribed boundary-preserving @{term:def:endomorphism-monoid/involutions} on each fixed normalized component. In particular, a positive-dimensional normalized-graph @{term:def:base-scheme/fibre} on this locus cannot come solely from continuous conductor self-gluing or from varying a prescribed @{term:def:endomorphism-monoid/involution}; it must come from varying normalized polarized components.
:::

::: {.proof}
Start with one marked normal conductor curve $(\Gamma,D)$. Ampleness and @{term:not:divisor-adjunction/adjunction} give positive @{term:def:degree-line-bundle-curve/degree} of $K_\Gamma+D$, with coefficients at most one. If $\Gamma$ has genus at least two, its automorphisms are finite. If $\Gamma$ is [elliptic]{.other-sense}, positivity makes the marking support a nonempty finite set. After choosing an origin and a point of that support, a translation preserving the support is determined by the @{term:def:codomain-of-a-map/image} of the chosen point, so there are only finitely many such translations. The origin-preserving @{term:def:endomorphism-monoid/automorphism-group} of an [elliptic]{.other-sense} curve is finite, and the full marked @{term:def:endomorphism-monoid/automorphism-group} is therefore finite as well; nonzero @{term:def:torsion-module/torsion} translations are allowed by this argument. If $\Gamma\cong\PP^1$, positivity and coefficients at most one force at least three marked points, and an automorphism in the identity component fixes each of them. The marked @{term:def:endomorphism-monoid/automorphism-group} is therefore finite; the same holds on all components of a reducible marked conductor and on their finite incidence graph.

Each gluing @{term:def:isomorphism-of-objects/isomorphism} between two marked components is a torsor under one of these finite @{term:def:group/groups}, so all individual gluing-isomorphism @{term:def:scheme-as-lrs/schemes} are finite. Taking the product over the finite graph, and then taking the conductor @{term:def:pullback-square/pushout}, leaves finitely many @{term:def:isomorphism-of-objects/isomorphism} classes of full @{term:def:ksba-compactification/stable-pairs}: the specified conductor identifications determine at most one such @{term:def:pullback-square/pushout}. Separately, a normalized polarized component has @{term:def:ample-line-bundle} log-canonical divisor and therefore finite @{term:def:endomorphism-monoid/automorphism-group}, so it admits only finitely many prescribed @{term:def:endomorphism-monoid/involutions}. For the cusp-41 self-gluing example (`computations/reports/coble_650-gluing-rigidity.py`), a Type II flip has precisely three fixed-point-free two-torsion translations.
:::


::: {.proposition #prop:coble-typeii-stable-four-point-conductor title="Stable positive-degree single-rectangle conductors"}
Let $V$ be a smooth anticanonical surface with an integral smooth [elliptic]{.other-sense} curve $E\in|-K_V|$, a big @{term:def:nef-cone/nef} $\QQ$-Cartier divisor $H$, and an @{term:def:endomorphism-monoid/involution} preserving both with finite fixed locus and four fixed points on $E$. Contract the $H$-null curves, and then form the Enriques quotient, or perform these operations in the opposite order. If $H\cdot E>0$, the contraction is an @{term:def:isomorphism-of-objects/isomorphism} around each of the four points: their $A_1$ singularities on the normalized @{term:conv:stable-subgroup/stable} quotient, the rational conductor, its four branch points, and its [elliptic]{.other-sense} double-cover modulus survive unchanged. In a two-end single rectangle the two $H\!\mid_E$ [degrees]{.other-sense} have the same sign, so exactly one end cannot collapse while the other survives.
:::

::: {.proof}
For an integral $H$-null curve $\Gamma\ne E$, @{term:not:divisor-adjunction/adjunction} gives $\Gamma^2-E\cdot\Gamma=2p_a(\Gamma)-2$, while effectivity and Hodge [index]{.other-sense} leave only $(\Gamma^2,E\cdot\Gamma)=(-1,1)$ or $(-2,0)$. A $(-1,1)$ null curve through a fixed point is preserved by the @{term:def:endomorphism-monoid/involution}: otherwise, at that common point its intersection with its @{term:def:codomain-of-a-map/image} is $a\ge1$ and their Gram determinant $1-a^2$ is nonpositive, whereas a negative-definite two-curve Gram matrix has positive determinant. Contracting that $(-1)$-curve descends the @{term:def:endomorphism-monoid/involution}. At the smooth isolated fixed @{term:def:codomain-of-a-map/image} point its tangent action must then be $-\id$, whose exceptional lift fixes every point of the exceptional curve, contrary to the finite fixed locus. Thus none of the four points meets a null curve. When $E$ is not null, contraction restricts to an @{term:def:isomorphism-of-objects/isomorphism} around each of them, in either order of contraction and quotient, by the equivariant @{term:def:ksba-compactification/stable} construction.

The rest is a direct quotient calculation. Riemann--Hurwitz for $E\to E/\sigma$ gives a @{term:def:projective-morphism-of-schemes/projective} line with four distinguished branch points. At each, local linearization gives the invariants $(x^2,xy,y^2)$ with $x^2y^2-(xy)^2=0$, an [ordinary]{.other-sense} $A_1$ germ, and conductor $(x^2,xy)$; blowing up no branch point is therefore hidden by the @{term:def:ksba-compactification/stable} contraction. Normalizing three branch points to $0,1,\infty$ and writing the fourth as $\lambda$ gives the double cover
$$y^2=x(x-1)(x-\lambda),\qquad
j(\lambda)=256\frac{(\lambda^2-\lambda+1)^3}{\lambda^2(\lambda-1)^2}.$$
The [exact]{.other-sense} symbolic checks are in `computations/reports/coble_650-four-point-transfer.py`.

Under a single global $H$, identify the two copies of the [elliptic]{.other-sense} double curve with $E$ and put $H_i=H|_{V_i}$. The two restrictions agree on $E$, so
$$
H_1\cdot E=\deg(H|_E)=H_2\cdot E.
$$
For a $\QQ$-Cartier divisor this identity is computed after taking a common Cartier multiple and dividing its @{term:def:degree-line-bundle-curve/degree} by that multiple. At positive @{term:def:degree-line-bundle-curve/degree} the preceding argument applies on both ends, matching their marked normalized gluing. At zero @{term:def:degree-line-bundle-curve/degree} both original conductors collapse; the resulting @{term:def:pullback-square/pushout} is part of @qst:coble-resolved-contracted-ksba-comparison.
:::

::: {.lemma #lem:coble-finite-admissible-stable-covers title="Finitely many admissible double covers of a fixed stable pair"}
Fix a @{term:def:projective-variety/projective} slc @{term:def:ksba-compactification/stable} surface pair $F=(S,\tfrac12 C+\eps W)$ over $\CC$, including its marked branch divisor $C$. Let $\nu:S^\nu\to S$ be the normalization, let $D_S$ be its reduced conductor, and let $C^\nu$ be the @{term:def:strict-transform} of $C$. Set
$$
U=S^\nu\setminus
 \qty{\operatorname{Supp}(C^\nu+D_S)\cup\operatorname{Sing}(S^\nu)}.
$$
Identify $U$ with its @{term:def:codomain-of-a-map/image} in $S$. There are only finitely many @{term:def:isomorphism-of-objects/isomorphism} classes over $S$ of finite covers $f:X\to S$ such that $X$ is @{term:def:demi-normal-slc/demi-normal}, the generic @{term:def:degree-of-finite-morphism/degree} over each component of $S$ is at most two, every component of $X$ dominates a component of $S$, and $f^{-1}(U)\to U$ is étale. The conclusion includes slc cover pairs with boundary prescribed by @{term:def:pullback-of-divisor/pullback} of the fixed marked divisor $W$. No flatness of $f$ along the excluded locus is assumed.
:::

::: {.proof}
On each connected component of $U$, an étale cover of @{term:def:degree-of-finite-morphism/degree} one is unique, and an étale double cover is a $\ZZ/2$-torsor, including the [split]{.other-sense} torsor. Such torsors are classified by
$$
H^1_{\mathrm{\acute et}}(U,\ZZ/2).
$$
This @{term:def:group/group} is finite by [Milne, *Lectures on Étale Cohomology*, v2.21, Theorem 19.1(b), printed p. 123](https://www.jmilne.org/math/CourseNotes/LEC.pdf): $U$ is a variety over the separably @{term:def:closed-subset/closed} field $\CC$, and $\ZZ/2$ is a constructible @{term:def:torsion-module/torsion} sheaf of [invertible]{.other-sense} order. There are finitely many connected components, so finitely many possible restrictions of the cover to $U$.

For each restriction, its finite function algebra determines the normalization $X^\nu$ uniquely: on each component it is the integral closure of $S^\nu$ in that function algebra. These normalizations are finite because @{term:def:scheme-as-lrs/schemes} of finite type over $\CC$ are excellent. Thus there are finitely many possible finite maps $X^\nu\to S^\nu\to S$.

The conductor $D_X\subset X^\nu$ of a @{term:def:demi-normal-slc/demi-normal} $X$ is a reduced divisor. It is disjoint from the @{term:def:codomain-of-a-map/inverse-image} of $U$, since that part of $X$ is étale over a smooth surface and hence normal. A finite map cannot send a divisor to an isolated point. Consequently $D_X$ is a union of components of the fixed reduced @{term:def:codomain-of-a-map/inverse-image} of $C^\nu+D_S$. This gives only finitely many possibilities for $D_X$. Its normalization $D_X^n$ is finite over $S$. An automorphism of $D_X^n$ over $S$ is determined on its generic points: it permutes finitely many components and gives embeddings between finite separable extensions of the function fields of their @{term:def:codomain-of-a-map/image} curves. There are finitely many such embeddings, and a @{term:def:cells/morphism} between reduced curves and a separated @{term:def:codomain-of-a-map/target} is determined by its restriction to a dense open subset. Hence there are finitely many possible conductor @{term:def:endomorphism-monoid/involutions} over $S$.

Finally, a @{term:def:demi-normal-slc/demi-normal} surface is uniquely determined by its normalization, conductor and normalized-conductor @{term:def:endomorphism-monoid/involution} (see [@Kol23a, §11.36, printed p. 423 in the author-final version]). In the stable-pair case this is the uniqueness direction of the gluing correspondence [@Kol23a, Theorem 11.38, printed p. 424 in the author-final version]. Only @{term:def:endomorphism-monoid/involutions} for which the gluing exists and has the required slc pair structure are retained; this can only decrease the finite set. The map to $S$ descends uniquely when the @{term:def:endomorphism-monoid/involution} is over $S$, and the prescribed pulled-back markings introduce no continuous choices. This proves the lemma.
:::

::: {.remark #rmk:coble-finite-cover-lemma-applies title="The branch condition in the stable-cover application"}
For the @{term:def:ksba-compactification/stable} @{term:not:coble-ten-point-blowup/k3-double-cover} of a branch-marked resolved limit, the quotient construction gives the Hurwitz equality. On normalizations, with $D_X,D_S$ the conductors and $R^\nu=(f^\nu)^*W^\nu$, it is
$$
K_{X^\nu}+D_X+\eps R^\nu
 =(f^\nu)^*
   \qty{K_{S^\nu}+D_S+\tfrac12 C^\nu+\eps W^\nu}.
$$
Here compatible @{term:def:canonical-bundle/canonical-divisors} are chosen. Indeed, the @{term:def:endomorphism-monoid/involution} extends to the actual @{term:def:ksba-compactification/stable} cover by uniqueness of @{term:def:ksba-compactification/stable} reduction. Its quotient with the ramification boundary is the @{term:def:ksba-compactification/stable} reduction of the generic resolved pair, and thus is the fixed resolved limit by separatedness. The coefficient $1/2$ is the ramification coefficient in this quotient, with the branch marking retained.

Over the smooth open $U$ in @lem:coble-finite-admissible-stable-covers, the [ordinary]{.other-sense} Hurwitz formula is
$K_{X^\nu}=(f^\nu)^*K_U+\operatorname{Ram}(f^\nu)$.
Subtracting it from the preceding equality gives
$\operatorname{Ram}(f^\nu)+D_X=0$ there. Both divisors are effective, so neither a ramification divisor nor a conductor component occurs above $U$. Purity of the branch locus [@stacks-0BMB, Lemma 58.21.4] then makes the finite normal cover étale over $U$: the @{term:def:codomain-of-a-map/target} is [regular]{.other-sense} and the map is unramified in codimension one. The @{term:def:codomain-of-a-map/source} is already normal over $U$, since the reduced conductor is absent.
:::


::: {.proposition #prop:coble-fixed-j-resolved-constant-family title="The elliptic modulus is constant on a resolved-constant Type II family"}
Use the common weighted model of @thm:coble-weighted-model-over-graph. Let $B$ be an @{term:def:irreducible-closed-subset/irreducible} graph family whose contracted special @{term:def:base-scheme/fibres} lie in the Type II retained-conductor stratum, and suppose that the resolved reduction $\phi_0$ is constant on $B$, with normalized central resolved pair $F_0$. Then:
1. the contracted Baily--Borel [elliptic]{.other-sense} modulus is constant;
2. on every generic-$U$ Type II trait, the endpoint Coble VHS has the same [elliptic]{.other-sense} modulus on its anti-invariant part as its resolved cover;
3. after further shrinking $B$, its Baily--Borel @{term:def:codomain-of-a-map/image} lies in one Type II @{term:def:hsd-boundary-component}, whose cusp class is [represented]{.other-sense} by a rational @{term:def:isotropic-subspace/isotropic} plane $J$, and the normalized component/conductor combinatorics are fixed.
Thus any positive-dimensional @{term:def:base-scheme/fibre} of this @{term:def:orientation-classes/orientation} has a dense open subset in one fixed $(J,j)$ Type II stratum with fixed normalized component and conductor combinatorics.
:::

::: {.proof}
Consider one generic-$U$ trait through the common weighted model, taking a finite extension carrying the @{term:def:ksba-compactification/stable} families when necessary. Its punctured contracted singular arc lies in the singular one-node boundary of @thm:coble-equivariant-one-node-boundary, since its $A_1$ fixed node is a section. By @thm:coble-boundary-integral-vhs, the integral Coble local system and Hodge filtration are the anti-invariant subsystem of the resolved cover's local system and filtration. The simultaneous resolution extends that filtration on the exceptional-root @{term:def:orthogonal-complement/orthogonal-complement}. Thus these endpoint constructions have the same monodromy logarithm and limiting mixed Hodge structure on that subsystem.

We also need its relation to the full K3 degeneration. Write $L=H^2(X_t,\ZZ)$, $S_\Co=L^{\iota_\Co}$ and $T_\Co=S_\Co^\perp$. The generic resolved cover has the invariant divisor $R_0=\psi^*W$ with $R_0^2=14$ by @prop:coble-two-pair-log-volumes. Monodromy fixes this class and @{term:def:group-orbit/preserves} $S_\Co$. Its action on $S_\Co$ therefore lies in the @{term:def:group-orbit/stabilizer} of a positive vector. The perpendicular @{term:def:lattice/lattice} $R_0^\perp\cap S_\Co$ is @{term:def:definiteness/negative-definite}, so its integral isometry @{term:def:group/group} is finite; restriction to that @{term:def:lattice/lattice} is @{term:def:injective-map/injective} on this @{term:def:group-orbit/stabilizer}, since $R_0$ and its perpendicular span $S_\Co\otimes\QQ$. After a finite @{term:def:base-scheme/base-change} the monodromy logarithm $N$ vanishes on $S_\Co$. Since $N$ is skew-adjoint, $\operatorname{im}N_\QQ\subset T_\Co\otimes\QQ$. In Type II the @{term:def:saturation/saturated} monodromy plane is therefore
$$
J=L\cap\operatorname{im}N_\QQ
 =T_\Co\cap\operatorname{im}N_\QQ.
$$
The induced limiting Hodge filtration agrees integrally. Consequently the [elliptic]{.other-sense} modulus of the full cover and of the Coble anti-invariant subsystem agrees, by [@AEH24, Proposition 3.16, printed p. 11 in the author manuscript]. On the contracted retained-conductor locus the published proof of [@AEGS25, Theorem 5.9] recovers this same modulus from the [elliptic]{.other-sense} double curve or the four marked points of its rational quotient.

On the fixed branch-marked resolved pair $F_0$, @lem:coble-finite-admissible-stable-covers and @rmk:coble-finite-cover-lemma-applies give finitely many admissible @{term:def:ksba-compactification/stable} cover pairs, including reflexive or nonflat covers along the excluded locus.

Here $R_0$ is the genus-eight fixed curve of the resolved del Pezzo @{term:def:endomorphism-monoid/involution}: the one-nodal $(4,4)$ cover has type $(3,3,1)$ [@AE22, Lemma 4.10, arXiv v2 p. 19]. It is the fixed curve of genus at least two required by [@AEH24, Theorem 3.26, printed p. 15]. That theorem makes $R_0$ @{term:def:recognizable-divisor/recognizable} and its normalized stable-pair compactification semitoroidal, with a @{term:def:cells/morphism} to Baily--Borel. This compactification is the normalization of the reduced stable-pair closure [@AEH24, Definition 3.7, printed p. 9]. Normalization is finite, so each fixed @{term:def:ksba-compactification/stable} cover pair has finitely many lifts to it and hence finitely many Baily--Borel @{term:def:codomain-of-a-map/images}. The full-cover and anti-invariant [comparison]{.other-sense} above makes the resulting [elliptic]{.other-sense} $j$-values exactly the possible contracted moduli.

For each $b\in B$, a local branch of a hyperplane section through a point above $b$ on the common weighted model supplies a generic-$U$ trait. Its resolved central pair is $F_0$, so the contracted Baily--Borel modulus belongs to the finite set just obtained. The Baily--Borel map followed by the [elliptic]{.other-sense} $j$-map is algebraic on the Type II boundary; its @{term:def:codomain-of-a-map/image} on @{term:def:irreducible-closed-subset/irreducible} $B$ is @{term:def:irreducible-closed-subset/irreducible} and finite, hence one point. This proves constancy. Constructibility of the Type II and component/conductor strata allows a further shrink to one cusp class and fixed combinatorics. Choose a representative rational @{term:def:isotropic-subspace/isotropic} plane $J$ for that class.
:::


::: {.theorem #thm:coble-extra-node-normalized-limits title="Extra-node normalized stable limits"}
For the explicit fixed-node pencil defined below, the resolved and contracted normalized central @{term:def:ksba-compactification/stable-pairs} are $F_{\mathrm{res}}$ and $F_{\mathrm{con}}$, with the component counts, singularities, conductors and log divisors given below. Both are single-component normal pairs with empty conductor. The two coefficient families of relative log @{term:def:mmp-singularities/canonical} section rings commute with arbitrary @{term:def:base-scheme/base-change}. The normalized graph @{term:def:base-scheme/fibre} over the point of $Y_{\mathrm{res}}$ determined by $F_{\mathrm{res}}$ is finite.
:::

::: {.proof}

1. The fixed-node pencil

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
The [exact]{.other-sense} four-chart computation in `computations/reports/coble_650-fixed-pencil-first-run.txt` and
`computations/reports/coble_650-fixed-pencil-charts-run.txt` verifies that $F$ has only an @{term:def:nodal-curve} at $p$, $G$ is smooth,
and their intersection is eight transverse nodes in four @{term:def:free-module/free} $\tau$-orbits. For generic $t\ne0$ the
branch has only the @{term:def:nodal-curve} at $p$; at $t=0$ it has precisely these nine nodes. The quadratic part at
$p$ is
$$(1+t)x^2+(1+t)xy+(1+2t)y^2,$$ whose discriminant is $-(1+t)(3+7t)$, so it is an @{term:def:nodal-curve} away from the
finitely many excluded members.

Let
$$
\mathcal X^\sharp=\{z^2=f_t\},\qquad
\delta(x,y,z,t)=(x,y,-z,t),\qquad
\iota(x,y,z,t)=(-x,-y,-z,t).
$$
These commuting @{term:def:endomorphism-monoid/involutions} preserve the branch divisor. The del Pezzo ramification divisor is
$\widehat R=(z=0)$, and the $\iota$-ramification on the fixed-node resolution is the exceptional curve
over $p$. The factor $\iota$ is the Coble @{term:def:endomorphism-monoid/involution}.

2. Resolution of the fixed node

On generic @{term:def:base-scheme/fibres}, $\mathcal X^\sharp_t$ has only the $A_1$ node at $p$, fixed by $\iota$. On the @{term:def:closed-subset/closed}
@{term:def:base-scheme/fibre} there are the eight additional $A_1$ points, exchanged in four @{term:def:free-module/free} pairs. Resolve only that fixed
point, keeping the other fibre-nodal positions in place.

Blow up $p\times B$ in the smooth family $Y\times B$, and write $\pi:\Bl_pY\to Y$. Its two
usual charts are $(x,y)=(u,uv)$ and $(x,y)=(sr,r)$, with $(s,r)=(1/v,uv)$. By the usual transverse
$A_1$ double cover, the @{term:def:base-scheme/base-change} of $\mathcal X^\sharp$ and its normalization give a proper
@{term:def:projective-variety/projective} partial resolution.

Locally the branch germ has equation $xy$; in the first chart,
$$z^2=xy=u^2v.$$
Normalized cover coordinates are
$$w=z/u,\qquad w^2=v,\qquad (x,y,z)=(u,uw^2,uw).$$
Likewise, the second chart has coordinates $(r,\xi)$ with
$$\xi=z/r,\qquad \xi^2=s,\qquad (x,y,z)=(\xi^2r,r,r\xi).$$
The charts are planes, and on the overlap $r=uw^2$, $\xi=1/w$, $u=\xi^2r$.
Consequently the exceptional curve is $E_p=\{u=r=0\}$, a $\mathbb P^1$ with affine coordinates $w$ and $\xi=1/w$.
The normal-coordinate transition $u=\xi^2r$ gives normal bundle $\mathcal O(-2)$ and self-intersection $-2$. The pulled-back branch has multiplicity
$2E_{\rm bl}$, whereas its @{term:def:strict-transform} is what defines the double-cover branches; the normalized
cover has no extra central surface component.

On both charts the lifted @{term:def:endomorphism-monoid/involution} is
$$\iota(u,w)=(-u,w),\qquad \iota(r,\xi)=(-r,\xi).$$
It fixes $E_p$ pointwise and acts by $-1$ on its normal direction, so the fixed locus on the partial resolution is a relative curve. At each of the other eight nodes, $H\ne0$ and the derivative of $z^2-FG-tH$ with respect to $t$ is nonzero. Thus the total threefold is smooth there, while the @{term:def:closed-subset/closed} @{term:def:base-scheme/fibre} has an @{term:def:ordinary-double-point} and the map to the trait is not smooth at that point. The @{term:def:projective-variety/projective} partial resolution $\mathcal X$ is smooth, and its @{term:def:cells/morphism} to the trait is smooth away from these eight points.

Finite invariants commute with @{term:def:base-scheme/base-change} and preserve normality. Hence $\mathcal S=\mathcal X/\iota$
is @{term:def:flat-morphism/flat}, @{term:def:projective-variety/projective} and normal over the trait. In fact the local quotients are invariants under charts
of pseudo-reflection type along the branch at $p$, so the total quotient is smooth there. It is also smooth at the @{term:def:codomain-of-a-map/images} of the eight additional nodes, where the quotient map is étale. Its @{term:def:closed-subset/closed} @{term:def:base-scheme/fibre} $F_0=\mathcal S_0$ is one normal surface with four $A_1$ points,
coming from four $\iota$-orbits on which $\iota$ is etale. The separately contracted model
$X_0^\sharp/\iota$ has the fixed $1/4(1,1)$ singularity, because on the standard smooth A1 cover the
@{term:def:endomorphism-monoid/involution} is $i$. It therefore has four $A_1$ points and one $1/4(1,1)$ point.

Write
$$E=E_p,\qquad C=\psi(E),\qquad \psi:\mathcal X\to\mathcal S.$$
The central surface is $F_0$, and $\widetilde S\to F_0$ is the further resolution of its four $A_1$ points
with exceptional curves $D_1,\ldots,D_4$. Since $\psi^*C=2E$, Hurwitz gives
$\psi^*K_{\mathcal S/B}=-E$. Hence on the central model
$$C^2=-4,\qquad K=-C/2,\qquad K+C/2=0.$$
The covering exceptional curves give $D_i^2=-2$, pairwise disjoint from one another and from $C$.

3. Markings and @{term:def:ksba-compactification/stable} central pairs

Use $\widetilde S\to F_0$ as in Section 2. The direct $(1,1)$ class satisfies
$$\psi^*h=q^*\mathcal O_Y(1,1),$$
where $q$ is the composite double cover and resolution. Thus $h^2=2$, and precisely $E_p$ and the eight
other resolution curves have zero $h$-degree upstairs. Their quotients give
$$\operatorname{Null}(h)=\{C,D_1,\ldots,D_4\}.$$
Every other curve has positive integral $h$-degree: its @{term:def:codomain-of-a-map/image} curve on $Y$ has positive bidegree against
the @{term:def:ample-line-bundle/ample-class} $(1,1)$.

Let $\delta$ be the deck transformation of the degree-two map, and let $W_D$ be the specialization
on $F_0$ of its ramification marking $W$. In the K3-over-Coble square, $\delta$ acts by $z\mapsto-z$, while the Coble @{term:def:endomorphism-monoid/involution} is
$\iota(x,y,z)=(-x,-y,-z)$. Hence $\psi^*W_D$ is the specialization of the $\delta$-fixed ramification
curve $\widehat R=(z=0)$. The [complete]{.other-sense} @{term:def:pullback-of-divisor/pullback} of $W_D$ to $\widetilde S$ is the marked cycle
$$\sum_{i=1}^{4}D_i+\psi(\widetilde B_F)+\psi(B_G),$$
comprising the additional exceptional branches and the @{term:def:codomain-of-a-map/images} of the normalized @{term:def:strict-transform/strict} branches of $F$
and $G$. At each extra $A_1$ point the local surface is $z^2=ab$ and the [complete]{.other-sense} marking is the Cartier divisor $(z=0)$. Each of its two individual branches has Cartier @{term:def:index-of-log-del-pezzo-surface/index} two. On the resolution the two @{term:def:strict-transform/strict} branches meet $D_i$ at distinct transverse points, and the @{term:def:pullback-of-divisor/pullback} of $(z=0)$ contains $D_i$ with multiplicity one. Denote the [complete]{.other-sense} @{term:def:pullback-of-divisor/pullback} by $\widehat W$. The @{term:def:strict-transform/strict} branch classes give
$$\widehat W=K+2h,\qquad \widehat W+C/2=2h,\qquad
\widehat W^2=7,\qquad (2h)^2=8,\qquad \widehat W.C=2.$$
The marking includes the exceptional multiplicities in this [complete]{.other-sense} @{term:def:pullback-of-divisor/pullback}. At the four $A_1$ points its @{term:def:pullback-of-divisor/pullback} to the uniformizing smooth double cover is the pair of coordinate axes. At the $1/4(1,1)$ point the uniformizing $\mu_4$-cover likewise pulls $\bar W$ back to $\{st=0\}$. The log-canonical boundary conditions therefore hold for the fixed rational $0<\varepsilon<\varepsilon'\le1/2$.

Put $W=K+2h$ on $\widetilde S$. The displayed intersections give $W.C=2$ and $W.D_i=0$. For every other integral curve $N$, one has $h.N\ge1$ and
$$m=-K.N=C.N/2\ge0.$$
If $N^2<0$, @{term:not:divisor-adjunction/adjunction} gives
$$2p_a(N)-2=N^2-m,\qquad m\le N^2+2\le1,$$
so $W.N=2h.N-m\ge1$. If $N^2\ge0$, the class of $N$ lies in the closure of the positive-cone component selected by $h$. Since $W^2=7$ and $W.h=4>0$, the Hodge [index]{.other-sense} theorem gives $W.N>0$. Hence $W$ is @{term:def:nef-cone/nef}, with
$$\operatorname{Null}(K+2h)=\{D_1,\ldots,D_4\},\qquad
\operatorname{Null}(2h)=\{C,D_1,\ldots,D_4\}.$$
After contracting the $D_i$, every curve of $F_0$ has positive @{term:def:degree-line-bundle-curve/degree} against $W_D$, whose square is $7$. The local equation $(z=0)$ proves that $W_D$ is Cartier at the four $A_1$ points, so Nakai--Moishezon makes it @{term:def:ample-line-bundle}. The two log classes are
$$K+C/2+\varepsilon\widehat W=\varepsilon(K+2h),$$
$$K+\frac{1+\varepsilon}{2}C+\varepsilon\widehat W=2\varepsilon h.$$
Their corresponding log volumes are $7\varepsilon^2$ and $8\varepsilon^2$.

On the contracted model $Z_c=X_0^\sharp/\iota$, write $\widehat P=\widehat W+C/2=2h$, whose null set is
exactly the full exceptional configuration. The [pullback]{.other-sense} formulas at the Wahl resolution are
$$\mu_C^*K_{Z_c}=K+C/2,\qquad \mu_C^*\bar W=W_D+C/2.$$
Consequently
$$\mu_C^*(K_{Z_c}+\varepsilon\bar W)
=K+\frac{1+\varepsilon}{2}C+\varepsilon W_D.$$
The contracted log class is @{term:def:ample-line-bundle} on $Z_c$ because all five $h$-null curves have been contracted.
Log canonicity follows from the local quotient models and their reduced branch divisors. Therefore the two
closed-fibre pairs
$$F_{\mathrm{res}}=(F_0,C/2+\varepsilon W_D),\qquad
F_{\mathrm{con}}=(Z_c,\varepsilon\bar W)$$
are @{term:def:ksba-compactification/ksba-stable}.

4. @{term:def:base-scheme/initial-base-change} for the relative log @{term:def:mmp-singularities/canonical} models

Apply the finite-generation/relative-generation theorem proved in
`research/669-relative-section-rings/checks/claim.md`.

For the resolved family take $V=\mathcal S$. For the contracted family take $\mathcal Z=\mathcal X^\sharp/\iota$,
with the same $\iota$. The @{term:def:projective-variety/projective} double-cover families are @{term:def:flat-morphism/flat} and Cohen--Macaulay. Their finite
$\mathbf Z/2$-quotients are @{term:def:flat-morphism/flat} in @{term:def:characteristic-of-field/characteristic} zero: invariants are a direct summand of the @{term:def:flat-morphism/flat}
coordinate algebra, and taking invariants @{term:def:relative-evaluation/commutes} with all @{term:def:base-scheme/base-change}. Both total spaces are normal, since
finite invariants preserve normality (the resolved case uses the normal partial resolution of Section 2).
Each double-cover @{term:def:base-scheme/fibre} is integral: its nonempty reduced branch divisor has [odd]{.other-sense} multiplicity along each component and hence is not a square in the function field of $Y$. The partial resolution and the finite quotient preserve integrality. The @{term:def:base-scheme/fibres} are therefore reduced, proper and geometrically connected, so $H^0(V_t,\mathcal O_{V_t})$ is the residue field at $t$. Cohomology and @{term:def:base-scheme/base-change} therefore give $f_*\mathcal O_V=\mathcal O_B$.

The marked divisors are effective @{term:def:flat-morphism/flat} relative $\mathbb Q$-Cartier divisors; sufficiently divisible
Veronese multiples are Cartier. Take $0<\varepsilon<1/2$, as required by
$0<\varepsilon<\varepsilon'\le1/2$. At the fixed $1/4(1,1)$ point, the bare canonical-cover computation
has @{term:def:discrepancy} $-1/2$, and the reduced branch gives the [ordinary]{.other-sense} two-coordinate log-terminal threshold:
log canonicity pulls back to a pair of coordinate axes, with $2\varepsilon<1$ for klt. At the other $A_1$
points the Kollár--Mori finite-cover criterion applies to the reduced @{term:def:nodal-enriques-surface/nodal} marking, with the same threshold.
Thus $(V,\Delta)$ is klt, with $\Delta$ supported on the @{term:def:base-scheme/horizontal} markings.

The prescribed $D=K_{V/B}+\Delta$ is $\mathbb Q$-Cartier, relatively big and relatively @{term:def:nef-cone/nef}. Every nearby
non-excluded member has the stated stable-pair data: only finitely many nonzero @{term:def:definiteness} values were excluded. On the central @{term:def:base-scheme/fibre} the direct
curve-cone argument of Section 3 proves the required positivity.

For every sufficiently divisible $r$, put $\mathcal L=\mathcal O_V(2rD)$. Finite surjective @{term:def:pullback-of-divisor/pullback}
along the stated double cover detects nefness and bigness, and the quotient log-class formulas are exactly
$$\psi^*(K_V+\Delta)=K_{\mathcal X/B}+\varepsilon P,$$
with $\widehat W$ on $\widetilde S$ used for the resolved [comparison]{.other-sense}. On the K3 model, put
$$P_{\mathrm{res}}=2q^*\mathcal O_Y(1,1)-E,\qquad
P_{\mathrm{con}}=2q^*\mathcal O_Y(1,1).$$
Then $P_{\mathrm{res}}^2=14$, it is $\psi^*W_D$ and has the null curves corresponding to the $D_i$;
$P_{\mathrm{con}}^2=16$ and its null curves are precisely $E$ and the eight other resolution curves.
The corresponding contractions recover $F_0$ and $Z_c$, respectively. Passing to a Veronese @{term:def:group-orbit/preserves} these log @{term:def:mmp-singularities/canonical} models.

For every $m>0$, relative vanishing gives [@Fuj14, Theorems 1.10 and 1.16]
$$R^i f_*(\mathcal L^{\otimes m})=0\qquad(i>0),$$
$h^0$ @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change}, the relative Veronese is [finitely generated]{.other-sense} and generated over the @{term:def:base-scheme/base} after a further Veronese, and its relative Proj is @{term:def:flat-morphism/flat} and @{term:def:relative-evaluation/commutes} with all @{term:def:base-scheme/base-changes}. Perfectness and cohomology-and-base-change on the Dedekind @{term:def:base-scheme/base} give
$$f'_*(\mathcal L')\cong f_*\mathcal L\otimes_B\mathcal O_{B'}.$$
The central pairs are therefore the @{term:def:closed-subset/closed} @{term:def:base-scheme/fibres} of the @{term:def:ksba-compactification/stable} relative Projs
$$\Proj_B\bigoplus_m f_*\mathcal O_V(mD).$$
Separatedness identifies them with the coarse KSBA @{term:def:ksba-compactification/stable} limits of this trait. Each is normal and @{term:def:irreducible-closed-subset/irreducible}, with empty conductor.

5. Intrinsic [comparison]{.other-sense} of the two @{term:def:ksba-compactification/stable-pairs}

On $F_{\mathrm{res}}$, $C$ is the unique marked component with coefficient $1/2$, because
$\varepsilon\ne1/2$. It has square $-4$, and $K_{F_0}=-C/2$ and $W_D=K_{F_0}+2h$ determine $h$ from the marked
pair (rationality and Picard torsion-freeness on this explicit model). The intrinsic relative Proj of
$$K_{F_0}+\frac{1+\varepsilon}{2}C+\varepsilon W_D$$
is $\mu_C:F_0\to Z_c$ from Sections 3--4. It leaves the other four $A_1$ points unchanged and [creates]{.other-sense} exactly
the stated $1/4(1,1)$ point. Conversely the unique $1/4(1,1)$ singularity recovers $F_0$ by resolving it, with
$W_D=\mu_C^*\bar W-C/2$. Thus the @{term:def:isomorphism-of-objects/isomorphism} classes of these marked @{term:def:ksba-compactification/stable-pairs} determine one another.

6. Family-level contraction and the normalized-point @{term:def:base-scheme/fibre}

Let $\mathcal Y_a$
be the proper Deligne--Mumford stack of the normalized high-weight model, with the universal normalized
marked family of [@ABIP23, arXiv v2, Definitions 1.3 and 1.6 and Remark 1.7],
and let $\Phi_i$ be its two reductions to the endpoint moduli stacks. Their coarse maps are $\phi_i$, as in
@thm:coble-weighted-model-over-graph.

For a $\mathbb C$-point $\xi$ of $\mathcal Y_a$, choose an integral curve in an étale atlas through a lift of
$\xi$ and meeting $U$. Normalize this curve and localize at a point above the lift. This gives a trait $T$ and a @{term:def:cells/morphism}
$\tau:T\to\mathcal Y_a$ with $\tau(0)=\xi$. Pulling back the universal marked family yields a
@{term:def:flat-morphism/flat} proper @{term:def:ksba-compactification/stable} family over $T$, with its marked divisors. The reductions of that
family are @{term:def:ksba-compactification/stable} families at the two coefficients; separatedness identifies their @{term:def:closed-subset/closed} coarse classes
with $\phi_i(\xi)$.

Write $f:\mathcal S\to T$ for this $b_0$ @{term:def:ksba-compactification/stable} family, with marked divisors $\mathcal C,\mathcal W$ and @{term:def:closed-subset/closed} pair $F_{\rm res}$. The curve $\mathcal C_0=C$ is smooth and disjoint from the four $A_1$ points of $F_0$. The family is smooth along $\mathcal C$: its generic and @{term:def:closed-subset/closed} @{term:def:base-scheme/fibres} are smooth there. The relative marking is therefore Cartier along its support and @{term:def:flat-morphism/flat} over $T$. Its @{term:def:base-scheme/fibres} are $\mathbb P^1$ with normal bundle of @{term:def:degree-line-bundle-curve/degree} $-4$. The surfaces in both @{term:def:base-scheme/fibres} are Gorenstein, so the @{term:def:flat-morphism/flat} family has [invertible]{.other-sense} relative dualizing sheaf. Since $K_{\mathcal S/T}+\mathcal C/2+\varepsilon\mathcal W$ is rational Cartier, so is $\mathcal W$.

Put
$$
\mathcal H=\mathcal W+\tfrac12\mathcal C,\qquad
D=K_{\mathcal S/T}+\tfrac{1+\varepsilon}{2}\mathcal C
  +\varepsilon\mathcal W.
$$
On the generic @{term:def:base-scheme/fibre}, $\mathcal H_\eta=2h$; on the @{term:def:closed-subset/closed} @{term:def:base-scheme/fibre}, $\mathcal H_0=W_D+C/2=2h$ by Section 3. Both are big and @{term:def:nef-cone/nef}. The null locus on $F_0$ is precisely $C$, since its four $A_1$ resolution curves have already been contracted. On each @{term:def:base-scheme/fibre} $K+\mathcal C/2\sim_{\mathbb Q}0$, so $D$ is relatively big and @{term:def:nef-cone/nef} and has the same null curves as $\mathcal H$.

Both @{term:def:base-scheme/fibre} pairs $(\mathcal S_t,\mathcal C_t/2)$ are klt. At the increased coefficients, the generic pair is klt on the chosen simple-normal-crossing locus $U$. The @{term:def:closed-subset/closed} pair $(F_0,c_1C+\varepsilon W_D)$ is also klt: $C$ and $W_D$ meet transversely at smooth points, their coefficients are less than one, and at each $A_1$ point the finite smooth cover pulls $\varepsilon W_D$ back to two transverse axes of coefficient $\varepsilon<1/2$ [@KM98, Proposition 5.20]. Inversion of [adjunction]{.other-sense}, as used in @thm:coble-two-pair-arcwise-models, gives log canonicity of
$$
(\mathcal S,\mathcal S_0+c_1\mathcal C+\varepsilon\mathcal W)
$$
and klt singularities of $(\mathcal S,\mathcal C/2)$.

Choose $r>0$ with $rD$ Cartier. For every $m>0$, the divisor $mrD-(K_{\mathcal S/T}+\mathcal C/2)$ is relatively big and @{term:def:nef-cone/nef}. Relative vanishing and basepoint freeness apply to the klt pair $(\mathcal S,\mathcal C/2)$ [@Fuj14, Theorems 1.10 and 1.16]. Thus
$$R^if_*\mathcal O_{\mathcal S}(mrD)=0\quad(i>0),$$
and a sufficiently divisible Veronese is relatively generated. The same vanishing holds on each @{term:def:base-scheme/fibre}. Since the @{term:def:finite-locally-free-module/invertible} sheaves are @{term:def:flat-morphism/flat} over $T$, [@stacks-0B91, Lemma 36.30.4] and cohomology and @{term:def:base-scheme/base-change} make every positive graded direct [image]{.other-sense} @{term:def:finite-locally-free-module/locally-free} and identify its @{term:def:pullback-square} under arbitrary @{term:def:base-scheme/base-change} with the corresponding direct [image]{.other-sense}. @{term:def:degree-line-bundle-curve/initial-degree} zero follows from the reduced geometrically connected @{term:def:base-scheme/fibres} and $f_*\mathcal O_{\mathcal S}=\mathcal O_T$. The graded algebra is therefore @{term:def:flat-morphism/flat} over $T$, and its relative Proj is @{term:def:flat-morphism/flat} and @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change}. Consequently
$$
\pi:\mathcal S\longrightarrow
\mathcal Z=\operatorname{Proj}_T
 \bigoplus_{m\ge0}f_*\mathcal O_{\mathcal S}(mrD)
$$
has @{term:def:closed-subset/closed} @{term:def:base-scheme/fibre} the contraction of $C$ on $F_0$, namely $Z_c$. This is the section ring of the @{term:def:nef-cone/nef} degree-two class, after rescaling and a Veronese; it leaves the four $A_1$ points unchanged.

To compare with the $b_1$ @{term:def:ksba-compactification/stable} reduction of the same trait, take a common log resolution as in @thm:coble-two-pair-arcwise-models. Give the reduced vertical support and each @{term:def:base-scheme/horizontal} prime exceptional over the generic resolved surface coefficient one, and give the @{term:def:strict-transform} of $\mathcal C$ coefficient $c_1$. On the contracted side, the @{term:def:discrepancy} difference at this last prime is zero by the generic identity
$$
\mu^*(K_Z+\varepsilon\bar W)
 =K_S+c_1C+\varepsilon W.
$$
Log canonicity makes the remaining @{term:def:discrepancy} differences effective and exceptional over the respective models. Normality and the projection formula therefore identify the sufficiently divisible section ring on the common resolution with both the ring of $D+\mathcal S_0$ on $\mathcal S$ and the log section ring of the $b_1$ @{term:def:ksba-compactification/stable} reduction, twisted by its special @{term:def:base-scheme/fibre}. These [twists]{.other-sense} are pulled back from $T$ and do not change relative Proj. Hence $\mathcal Z$ is that @{term:def:ksba-compactification/stable} reduction, with boundary $\bar{\mathcal W}=\pi_*\mathcal W$ and @{term:def:closed-subset/closed} pair $F_{\rm con}$. On the @{term:def:closed-subset/closed} @{term:def:base-scheme/fibre} the @{term:def:pullback-square} is
$$
\pi_0^*(K_{Z_c}+\varepsilon\bar W)
 =K_{F_0}+\tfrac{1+\varepsilon}{2}C+\varepsilon W_D
$$
by @prop:coble-two-pair-log-volumes. Thus the contracted coarse class of every such trait is $F_{\rm con}$.

Let $y\in Y_{\rm res}$ be the normalized point determined by the @{term:def:closed-subset/closed} model of Sections 2--4. Every @{term:def:closed-subset/closed} normalized graph point $(y,z)$ comes from a stack point as above, so a generic-$U$ trait exists with resolved coarse class $F_{\rm res}$. The contraction identifies its opposite unnormalized coarse class with $F_{\rm con}$. Thus $\pi_1(\pi_0^{-1}(y))$ lies in the finite normalization preimage of $[F_{\rm con}]$. The finite graph normalization then gives finitely many @{term:def:closed-subset/closed} points in $\pi_0^{-1}(y)$, so this finite-type $\mathbb C$-scheme is finite.

The coordinate calculations are in `computations/reports/coble_650-fixed-pencil-first.py`, `coble_650-fixed-pencil-charts.py`, and their `-run.txt` transcripts.
:::


::: {.proposition #prop:extra-node-reverse-fibre title="The reverse normalized fibre at the extra-node endpoint"}
Use $F_{\rm con}=(Z_c,\varepsilon\bar W)$ from @thm:coble-extra-node-normalized-limits and its normalized coarse class $z\in Y_{\rm con}$. Then $\pi_1^{-1}(z)$ is finite. Every generic-$U$ contracted @{term:def:ksba-compactification/stable} trait whose @{term:def:closed-subset/closed} pair is $F_{\rm con}$ admits a simultaneous Wahl extraction whose resolved @{term:def:ksba-compactification/stable} @{term:def:closed-subset/closed} pair is $F_{\rm res}$ with its marking.
:::

::: {.proof}
Take any such contracted @{term:def:ksba-compactification/stable} family $f:\mathcal Z\to T$. Its generic and special surfaces are geometrically integral normal surfaces, so the total space is normal by flatness, $S_2$, and the usual uniformizer argument at the generic point of the special @{term:def:base-scheme/fibre}.

**The underlying family is $\mathbb Q$-Gorenstein.** On the generic contracted @{term:def:coble-surface} @thm:coble-log-enriques-resolution gives $2K\sim0$: on its @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} $2K_S+C\sim0$ and $\mu^*(2K_Z)=2K_S+C$. This relation descends to the fraction field $K$ of $T$. Indeed Cartierness descends from $\bar K$, and the line bundle $\mathcal O(2K_{\mathcal Z_\eta})$ becomes trivial over $\bar K$. Field-extension @{term:def:base-scheme/base-change} for $H^0$ makes its space of sections one-dimensional over $K$; a nonzero section becomes nowhere vanishing over $\bar K$, hence is already nowhere vanishing over $K$. Choose the resulting rational function witnessing $2K_{\mathcal Z_\eta}\sim0$ and regard it as a function on $\mathcal Z$. Its divisor differs from the integral Weil divisor $2K_{\mathcal Z/T}$ only vertically. Since $\mathcal Z_0$ is integral and reduced, there is one vertical prime, with integral coefficient, and it is principal over the trait. Hence $2K_{\mathcal Z/T}$ is principal and in particular Cartier. The @{term:def:base-scheme/fibres} are Cohen--Macaulay, so the relative dualizing module is @{term:def:flat-morphism/flat} and @{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change} (see [@stacks-0BV8; @stacks-0C0Z]). Its [invertible]{.other-sense} locus is open. Each @{term:def:base-scheme/fibre} has a unique non-Gorenstein point; the four special $A_1$ points are Gorenstein. The generic non-Gorenstein point is geometrically unique, so its residue field is $K$: any nontrivial finite extension in @{term:def:characteristic-of-field/characteristic} zero would give more than one geometric point. Properness therefore extends this $K$-point to a section $\sigma:T\to\mathcal Z$, whose @{term:def:closed-subset/closed} point belongs to the @{term:def:closed-subset/closed} non-Gorenstein locus and hence is the $\frac14(1,1)$ singularity.

**The completed local family is a product.** Locally trivialize $2K_{\mathcal Z/T}$ along $\sigma$. The [cyclic]{.other-sense} algebra $\mathcal A=\mathcal O_{\mathcal Z}\oplus\omega_{\mathcal Z/T}$, with multiplication chosen by the trivialization, is finite of generic @{term:def:rank-of-free-module/rank} two over $\mathcal O_{\mathcal Z}$. Its two summands are @{term:def:flat-morphism/flat} over $T$, so $\operatorname{Spec}_{\mathcal Z}\mathcal A$ is a @{term:def:flat-morphism/flat} family over $T$. Formation of the underlying module @{term:def:relative-evaluation/commutes} with @{term:def:base-scheme/base-change}. On the special @{term:def:base-scheme/fibre} its multiplication agrees with the [canonical]{.other-sense} index-one-cover multiplication away from the isolated non-Gorenstein point; equality extends across that point because the @{term:def:codomain-of-a-map/target} is $S_2$. Thus its special @{term:def:base-scheme/fibre} is the $A_1$ index-one cover, and the grading gives its $\mu_2$-equivariant deformation.

The versal $\mathbb Q$-Gorenstein deformation in [@Hac13, arXiv v1, (2.1) and the paragraph following Remark 2.1] specializes at $n=2,a=1$ to
$$\{xy=z^2+s(t)\}/\mu_2,\qquad
(x,y,z)\mapsto(-x,-y,-z),\qquad s(0)=0.$$
The fixed locus of the action is $(x=y=z=0)$, which lies over $s(t)=0$. A nonzero $s$ would make every generic quotient @{term:def:base-scheme/fibre} Gorenstein, contrary to the persistent non-Gorenstein section $\sigma$. Hence $s\equiv0$, and the completed germ of $(\mathcal Z,\sigma)$ over $T$ is the product of the $1/4(1,1)$ germ with $T$.

**Extract the Wahl curve simultaneously.** Blow up the ideal of $\sigma(T)$ and write $\mu:\widehat{\mathcal S}\to\mathcal Z$ for this @{term:def:projective-morphism-of-schemes/projective-morphism}, with exceptional relative curve $\mathcal E$. The local $\frac14(1,1)$ surface germ is the [cone]{.other-sense} on the fourth Veronese of $\mathbb P^1$; its vertex blowup is the total space of $\mathcal O_{\mathbb P^1}(-4)$, as the two charts with ratios $v/u$ and $u/v$ show. The completed product germ proves this over the trait. Faithfully @{term:def:flat-morphism/flat} descent therefore gives flatness of the algebraic blowup near $\mathcal E$ and identifies both @{term:def:base-scheme/fibres} with the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of the $\frac14(1,1)$ singularity, with one $(-4)$-curve and no exceptional vertical surface. Away from $\sigma$ the blowup is an @{term:def:isomorphism-of-objects/isomorphism}. So $\widehat{\mathcal S}$ has reduced geometrically connected normal @{term:def:projective-variety/projective} @{term:def:base-scheme/fibres}, with generic @{term:def:resolved-coble} and special surface $F_0$.

The original marking $\bar{\mathcal W}$ is $\mathbb Q$-Cartier because its @{term:def:ksba-compactification/stable} log class and $2K_{\mathcal Z/T}$ are $\mathbb Q$-Cartier. Let $\mathcal W'$ be its @{term:def:base-scheme/horizontal} @{term:def:strict-transform}. The only exceptional prime of $\mu$ is the @{term:def:base-scheme/horizontal} divisor $\mathcal E$, so
$$
\mu^*\bar{\mathcal W}=\mathcal W'+a\mathcal E.
$$
On the generic @{term:def:base-scheme/fibre}, $W_\eta\cdot\mathcal E_\eta=2$ and $\mathcal E_\eta^2=-4$, so the projection formula gives
$$
0=\mu_\eta^*\bar W_\eta\cdot\mathcal E_\eta=2-4a.
$$
Hence $a=1/2$ on the total space. Restrict a sufficiently divisible Cartier multiple to the @{term:def:closed-subset/closed} @{term:def:base-scheme/fibre}. By the closed-fibre formula of Section 3,
$$
\mathcal W'_0
 =\mu_0^*\bar W-\tfrac12C
 =W_D.
$$
The exceptional curve is a @{term:def:flat-morphism/flat} relative Cartier divisor. Near it the extracted total space is @{term:def:regular-scheme/regular}, so the effective divisor $\mathcal W'$ is Cartier. It contains no component of either @{term:def:base-scheme/fibre}, and is therefore @{term:def:flat-morphism/flat} over $T$ there. Away from $\mathcal E$ it is the original @{term:def:calculus-horizontal-section/flat} marking. Thus the extraction gives the relative marked divisors $\mathcal E,\mathcal W'$ with generic markings $C,W$ and @{term:def:closed-subset/closed} markings $C,W_D$.

The local extraction and the @{term:def:isomorphism-of-objects/isomorphism} away from $\mathcal E$ give
$$
K_{\widehat{\mathcal S}/T}
 =\mu^*K_{\mathcal Z/T}-\tfrac12\mathcal E.
$$
Put
$$
L=K_{\widehat{\mathcal S}/T}+\tfrac12\mathcal E
  +\varepsilon\mathcal W'.
$$
It is $\mathbb Q$-Cartier. Its generic and @{term:def:closed-subset/closed} restrictions are the @{term:def:ample-line-bundle} log classes of the resolved @{term:def:ksba-compactification/stable-pairs}, so $L$ is @{term:def:ample-line-bundle/relatively-ample}. Those @{term:def:base-scheme/fibre} pairs are klt by the same local computations as in Sections 3 and 6 of @thm:coble-extra-node-normalized-limits. Inversion of [adjunction]{.other-sense} makes
$$
(\widehat{\mathcal S},
 \widehat{\mathcal S}_0+\tfrac12\mathcal E+\varepsilon\mathcal W')
$$
log @{term:def:mmp-singularities/canonical}.

Choose a Cartier multiple $rL$ with $r>1$. On each @{term:def:base-scheme/fibre} and for every $m>0$,
$$
mrL_t-(K_{\widehat{\mathcal S}_t}
       +\tfrac12\mathcal E_t+\varepsilon\mathcal W'_t)
 =(mr-1)L_t
$$
is @{term:def:ample-line-bundle}. Vanishing [@Fuj14, Theorem 1.10] and [@stacks-0B91, Lemma 36.30.4] therefore make the positive graded direct [images]{.other-sense} @{term:def:finite-locally-free-module/locally-free} and compatible with arbitrary @{term:def:base-scheme/base-change}. @{term:def:degree-line-bundle-curve/initial-degree} zero follows from the reduced geometrically connected @{term:def:base-scheme/fibres}. Relative ampleness recovers $\widehat{\mathcal S}$ from this Veronese section ring, whose relative Proj consequently @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change}.

Compare this marked family with the resolved @{term:def:ksba-compactification/stable} reduction of the same generic pair on a common log resolution, as in @thm:coble-two-pair-arcwise-models. Log canonicity makes the @{term:def:discrepancy} differences effective and exceptional. Normality and the projection formula identify the sufficiently divisible log section rings, after removing the common [twist]{.other-sense} by the special @{term:def:base-scheme/fibre}. Their relative Projs and @{term:def:base-scheme/horizontal} markings therefore agree. Hence the extraction is the resolved @{term:def:ksba-compactification/stable} family, with @{term:def:closed-subset/closed} marked pair $F_{\rm res}$ and the stable-family base-change conditions. The coefficient-changing section rings are the rings just compared.

Now let $(y,z)$ be any @{term:def:closed-subset/closed} point of the normalized graph over $z$. As in the proof of @thm:coble-extra-node-normalized-limits, a lift to the high-weight stack gives a generic-$U$ trait through it. The extraction just made identifies its opposite *unnormalized* resolved class with $[F_{\rm res}]$. Writing $\nu_{\rm res}:Y_{\rm res}\to\bar Y_{\rm res}$ and $\nu_{\rm con}:Y_{\rm con}\to\bar Y_{\rm con}$ for the normalization maps to the reduced closures, the possible graph points over $z$ consequently lie, through the finite graph normalization, in $\nu_{\rm res}^{-1}([F_{\rm res}])\times\{z\}$. This is finite. The @{term:def:dualizable-object/dual} conclusion for points over $y$ is $\{y\}\times\nu_{\rm con}^{-1}([F_{\rm con}])$. A positive-dimensional finite-type $\mathbb C$-fibre would contain infinitely many @{term:def:closed-subset/closed} $\mathbb C$-points, contradicting these containments. Hence both graph @{term:def:base-scheme/fibres} are finite @{term:def:scheme-as-lrs/schemes}.
:::

Thus @thm:coble-extra-node-normalized-limits and the reverse family constructed in @prop:extra-node-reverse-fibre give finite normalized graph @{term:def:base-scheme/fibres} over both specified points of $Y_{\mathrm{res}}$ and $Y_{\mathrm{con}}$.

The fixed-node pencil has the normal central quotient constructed in @thm:coble-extra-node-normalized-limits. Its central @{term:def:base-scheme/fibre} is therefore not a union $F_0\cup C$ of two surface components. A smoothing of the node has a different local equation and need not have this central quotient.


::: {.proposition #prop:coble-quarter-ade-normalized-fibres title="Finite normalized fibres with one $\frac14(1,1)$ singularity and Du Val singularities elsewhere"}
Let $z$ be a @{term:def:closed-subset/closed} point of $Y_{\rm con}$ whose underlying @{term:def:ksba-compactification/stable-pair} $(Z_0,\varepsilon\bar W_0)$ has a geometrically integral normal surface, exactly one $1/4(1,1)$ singularity and only Du Val singularities elsewhere. Then $\pi_1^{-1}(z)$ is finite. Likewise, let $\mu_0:X_0\to Z_0$ be the [minimal]{.other-sense} extraction of the $\frac14(1,1)$ singularity alone, with exceptional curve $C$, put $W_0'=\mu_0^*\bar W_0-C/2$, and let $y$ be the corresponding normalized resolved endpoint. Then $\pi_0^{-1}(y)$ is finite. Moreover, all such matched endpoints lie in one common open subset of $G^\nu$ on which both projections are @{term:def:isomorphism-of-objects/isomorphisms} onto their open @{term:def:codomain-of-a-map/images} in the normal closures; each @{term:def:base-scheme/fibre} over these endpoints is one reduced point. Here $W_0'$ is the divisorial specialization, not necessarily the @{term:def:strict-transform} under increased branch contact.
:::

::: {.proof}
**Simultaneous extraction and integral class specialization.** For any generic-$U$ contracted @{term:def:ksba-compactification/stable} trait $\mathcal Z\to T$, the construction in @prop:extra-node-reverse-fibre gives a section blowup $\mu:\widehat{\mathcal S}\to\mathcal Z$ with no exceptional vertical surface. In more detail, $2K_{\mathcal Z/T}$ is principal by the relation $2K\sim0$ on the generic contracted @{term:def:coble-surface} and the single principal vertical @{term:def:base-scheme/fibre}; Hacking's equation [@Hac13, arXiv v1, (2.1) and the paragraph following Remark 2.1] forces the completed germ to be the product of the Wahl germ with the trait. Its section blowup yields the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of the $\frac14(1,1)$ singularity on each @{term:def:base-scheme/fibre}, with @{term:def:base-scheme/horizontal} exceptional $(-4)$-curve $\mathcal C$, and any further special Du Val points remain [ordinary]{.other-sense} Du Val points. $$K_{\widehat{\mathcal S}/T}=\mu^*K_{\mathcal Z/T}-\tfrac12\mathcal C,
\qquad \mathcal W'=\mu^*\bar{\mathcal W}-\tfrac12\mathcal C.$$

After a further finite extension, Artin's simultaneous-resolution theorem [@Art74, Theorem 2; @LM18, arXiv:1411.4797v3, proof of Proposition 3.1] resolves the remaining rational double points in a @{term:def:regular-scheme/regular} proper algebraic space over $T$. Let $S_0$ be its special @{term:def:base-scheme/fibre}, a smooth @{term:def:resolution/projective-resolution} of $X_0$, with map $S:S_0\to Z_0$ induced by the family. The generic integral class $h$ from $W\sim K_S+2h$ extends to a Cartier divisor $\mathcal H$ on the @{term:def:regular-scheme/regular} total space. On the generic @{term:def:base-scheme/fibre} $S^*\bar{\mathcal W}\sim2\mathcal H$. Extending an integral multiple of this relation to the total function field and removing the vertical contribution, which is a multiple of the principal pulled-back point on $T$, yields
$$2H_S\sim_{\mathbf Q}S^*\bar W_0.$$
The @{term:def:intersection-number-divisor-curve/intersection-numbers} are constant in the family, so $H_S^2=2$.

Let $P_0$ be the [minimal]{.other-sense} @{term:def:resolution/projective-resolution} of $X_0$, and let $r:S_0\to P_0$ be the induced birational @{term:def:cells/morphism}. Define $H_0=r_*H_S$ as an integral Weil divisor on the smooth surface $P_0$, hence as an integral Cartier divisor. Birational pushforward @{term:def:group-orbit/preserves} principal divisors, so, writing $\lambda_S=\lambda_0\circ r$, the relation on $S_0$ gives
$$2H_0\sim_{\mathbf Q}r_*S^*\bar W_0
 =r_*r^*(\lambda_0^*\bar W_0)=\lambda_0^*\bar W_0.$$
Consequently $r^*H_0\sim_{\mathbf Q}H_S$, so $H_0^2=H_S^2=2$ and $H_0$ is @{term:def:nef-cone/nef}. For every integral Cartier divisor $A$ on $P_0$, the projection formula gives $H_0.A=H_S.r^*A\in\mathbf Z$. The null curves of $H_0$ are precisely $C$ and the remaining ADE exceptional curves; every other integral curve has positive integral @{term:def:degree-line-bundle-curve/degree}. The global second-canonical relation gives $K_{Z_0}\sim_{\mathbf Q}0$, hence $K_{P_0}\sim_{\mathbf Q}-C/2$ by the Wahl @{term:def:discrepancy} and crepancy along the ADE curves.

Put $D=2H_0-C/2$. Then $D^2=7$, $D.C=2$, $D.H_0=4$, and $D.E=0$ for every remaining ADE exceptional curve $E$.

For any other @{term:def:irreducible-closed-subset/irreducible} curve $N$, $H_0.N\ge1$ is integral and $C.N\ge0$. If $N^2<0$, @{term:not:divisor-adjunction/adjunction} gives
$$N^2-\tfrac12C.N=2p_a(N)-2\ge-2,$$
so $C.N/2\le1$, and hence
$$D.N=2H_0.N-C.N/2\ge1.$$
If $N^2\ge0$, put $p=H_0.N\ge1$ and $q=C.N\ge0$. The intersection projection of $N$ onto the span of $H_0$ and $C$ is
$$N_{\rm sp}=\frac{p}{2}H_0-\frac{q}{4}C,\qquad
N^2\le N_{\rm sp}^2=\frac{p^2}{2}-\frac{q^2}{4},$$
where the inequality comes from negative definiteness of the complementary numerical subspace. If $D.N=2p-q/2\le0$ then $q\ge4p$ and so
$$N^2\le N_{\rm sp}^2\le\frac{p^2}{2}-4p^2=-\frac{7p^2}{2}<0,$$
a contradiction. Hence $D.N>0$.

Thus $D$ is big and @{term:def:nef-cone/nef} on $P_0$, with null locus exactly the remaining ADE curves. It is the numerical @{term:def:pullback-of-divisor/pullback} of the $\mathbf Q$-Cartier divisor $W_0'$ on $X_0$. Since $(W_0')^2=7>0$ and $W_0'$ has positive @{term:def:degree-line-bundle-curve/degree} on every curve of $X_0$, Nakai--Moishezon makes $W_0'$ @{term:def:ample-line-bundle}.

**Section rings over a trait.** Let $T=\operatorname{Spec}A$ be a trait, and let $f:\mathcal X\to T$ be @{term:def:projective-variety/projective} and @{term:def:flat-morphism/flat} with geometrically integral normal @{term:def:base-scheme/fibres}. Let $\mathcal L$ be [invertible]{.other-sense} on $\mathcal X$. Suppose that on each @{term:def:base-scheme/fibre} $t$ there is a @{term:def:projective-variety/projective} birational contraction $g_t:X_t\to Z_t$ onto a normal @{term:def:projective-variety/projective} surface and an @{term:def:ample-line-bundle} [invertible]{.other-sense} $M_t$ such that
$$L_t\simeq g_t^*M_t,\qquad Rg_{t*}\mathcal O_{X_t}\simeq\mathcal O_{Z_t}.$$
Then, after a sufficiently high Veronese, the positive graded pieces of $R=\bigoplus_{j\ge0}f_*\mathcal L^{Nj}$ are finite @{term:def:free-module/free} and commute with every @{term:def:base-scheme/base-change}, $R$ is @{term:def:module-subcategories}, and $\operatorname{Proj}_TR$ is @{term:def:flat-morphism/flat} and @{term:def:projective-morphism-of-schemes/projective} over $T$, @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change}, and its @{term:def:cells/morphism} from $\mathcal X$ restricts on each @{term:def:base-scheme/fibre} to the stated contraction $g_t$.

Indeed, the projection formula and Leray spectral sequence give
$$H^i(X_t,L_t^m)=H^i(Z_t,M_t^m).$$
By Serre vanishing on the @{term:def:ample-line-bundle} @{term:def:codomain-of-a-map/target} $Z_t$ [@stacks-0B5U], choose $N$ so that these @{term:def:group/groups} vanish for $i>0$ and $m\ge N$ on both @{term:def:base-scheme/fibres} and $M_t^N$ is generated on both @{term:def:base-scheme/fibres}. For $j>0$, Stacks Project Lemma 36.30.4 [@stacks-0B91] makes $Rf_*\mathcal L^{Nj}$ @{term:def:polarization/perfect} with arbitrary derived @{term:def:base-scheme/base-change}. Its @{term:def:base-scheme/fibre} complexes are concentrated in @{term:def:degree-line-bundle-curve/degree} zero, hence the [perfect]{.other-sense} complex over the local DVR is [represented]{.other-sense} by a finite @{term:def:free-module} in @{term:def:graded-object/degree} zero. Thus the positive graded pieces have every [ordinary]{.other-sense} base-change compatibility. The finite $A$-algebra $H^0(\mathcal X,\mathcal O)$ embeds in $H^0(X_\eta,\mathcal O)=\operatorname{Frac}(A)$ by flatness. Since $A$ is @{term:def:integrally-closed-ring/integrally-closed}, it equals $A$. For a uniformizer $\varpi$ of $A$, the map $A/\varpi A\to H^0(X_0,\mathcal O)=A/\varpi A$ is therefore surjective. The uniformizer sequence makes $H^1(\mathcal X,\mathcal O)$ @{term:def:torsion-free-module/torsion-free} over $A$, and the Tor spectral sequence for the [perfect]{.other-sense} complex $Rf_*\mathcal O$ gives arbitrary @{term:def:base-scheme/base-change} in @{term:def:graded-object/degree} zero.

The special-fibre graded ring is the @{term:def:ample-line-bundle} section ring on $Z_0$, hence [finitely generated]{.other-sense}. Lift a finite set of homogeneous algebra generators to $R$ using the proved special @{term:def:base-scheme/base-change}. In each @{term:def:graded-object/degree}, Nakayama shows that the $A$-subalgebra they generate equals $R$. Joint generation on both @{term:def:base-scheme/fibres} gives generation on $\mathcal X$ by Nakayama, so @{term:def:relative-evaluation/evaluation} defines the section-ring @{term:def:cells/morphism} from $\mathcal X$. Formation of Proj @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change}, and its degree-zero homogeneous charts are direct summands of localizations of a graded algebra @{term:def:flat-morphism/flat} over $A$, hence @{term:def:flat-morphism/flat}. On each @{term:def:base-scheme/fibre} this Proj is $\operatorname{Proj}\bigoplus_jH^0(Z_t,M_t^{Nj})$, so its @{term:def:cells/morphism} is exactly $g_t$.

**Higher direct [images]{.other-sense} at the $\frac14(1,1)$ singularity.** Apply the lemma first to its @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} $g_t$ on either @{term:def:base-scheme/fibre}. Its entire exceptional curve is $C\simeq\mathbb P^1$, with $\mathcal O_C(C)=\mathcal O_{\mathbb P^1}(-4)$; away from that point $g_t$ is an @{term:def:isomorphism-of-objects/isomorphism} onto the normal @{term:def:codomain-of-a-map/target} $Z_t$. The completed vertex germ is the [cone]{.other-sense} on the fourth Veronese of $\mathbb P^1$, resolved by its vertex blowup. On the two standard charts, the [maximal]{.other-sense} ideal of the vertex pulls back to $\mathcal O(-C)$: the five degree-four generators have a common factor defining the zero section, and one is a generator of that ideal on each chart. For every $n\ge1$ there is an @{term:def:exact-pair}
$$0\longrightarrow\mathcal O_C(4n)\longrightarrow\mathcal O_{(n+1)C}
 \longrightarrow\mathcal O_{nC}\longrightarrow0.$$
All higher cohomology of $\mathcal O_C(4n)$ and of $\mathcal O_C$ vanishes, so induction gives
$$H^i(\mathcal O_{nC})=0\qquad(n\ge1,\ i>0).$$
The theorem on formal functions [@stacks-02OC], applied over the local ring of the vertex, and [faithful]{.other-sense} flatness of completion therefore give $R^ig_{t*}\mathcal O=0$ there for $i>0$. It vanishes away from the vertex as well, and proper birationality with normal @{term:def:codomain-of-a-map/target} gives $g_{t*}\mathcal O=\mathcal O_{Z_t}$. Hence $Rg_{t*}\mathcal O\simeq\mathcal O_{Z_t}$.

The resolved @{term:def:ksba-compactification/stable} reduction. On each @{term:def:base-scheme/fibre} the increased-coefficient log class is $\mu^*(K_Z+\varepsilon\bar W)$, relatively @{term:def:nef-cone/nef} and big with special null locus exactly $C$. Extracting and subtracting the effective part gives log canonicity by decreasing an effective boundary, and the actual normal @{term:def:projective-morphism-of-schemes/projective} @{term:def:flat-morphism/flat} family has reduced geometrically connected @{term:def:base-scheme/fibres}. Inversion of [adjunction]{.other-sense} gives log canonicity after adding the special @{term:def:base-scheme/fibre}.
On each @{term:def:base-scheme/fibre} of the already constructed extraction $\widehat{\mathcal S}$, the low-weight log class
$$K+\tfrac12C+\varepsilon W'=\varepsilon W'$$
is @{term:def:ample-line-bundle} by the numerical descent above. Apply the trait lemma with the identity contractions to a divisible Cartier multiple of this class. Its positive Veronese therefore has finite-free graded pieces with arbitrary @{term:def:base-scheme/base-change}, @{term:def:graded-object/degree} zero $\mathcal O_T$, and @{term:def:flat-morphism/flat} relative Proj. The common-regular-log-resolution [comparison]{.other-sense} of @thm:coble-two-pair-arcwise-models identifies this section ring and boundary with those of the resolved @{term:def:ksba-compactification/stable} reduction: coefficient one is included on the reduced vertical and generic-exceptional support, @{term:def:discrepancy} differences are effective, and normality pushes their positive multiples back to the structure sheaf. Its special pair is precisely $(X_0,C/2+\varepsilon W_0')$.

The contracted @{term:def:ksba-compactification/stable} reduction. Let $(\mathcal X,\mathcal C/2+\varepsilon\mathcal W')$ be a resolved @{term:def:ksba-compactification/stable} family over generic $U$ with @{term:def:closed-subset/closed} pair $(X_0,C/2+\varepsilon W_0')$. Both @{term:def:base-scheme/fibres} are smooth along $\mathcal C$, so the family is smooth there and $\mathcal C$ is Cartier. Since the @{term:def:ksba-compactification/stable} log class is $\mathbf Q$-Cartier, adding $\varepsilon\mathcal C/2$ gives the $\mathbf Q$-Cartier divisor
$$D_{\rm inc}=K_{\mathcal X/T}+\tfrac{1+\varepsilon}{2}\mathcal C+\varepsilon\mathcal W'.$$
After passing to a sufficiently divisible Cartier multiple $\mathcal L$, the preceding calculation shows that on each @{term:def:base-scheme/fibre} $L_t=g_t^*M_t$, where $g_t$ contracts the exceptional $(-4)$-curve and $M_t$ is the @{term:def:ample-line-bundle} [invertible]{.other-sense} multiple of $K_{Z_t}+\varepsilon\bar W_t$. Apply the trait lemma to construct the high-weight relative Proj. The common-resolution calculation of @thm:coble-two-pair-arcwise-models, with coefficient one on the reduced vertical and generic-exceptional support and the generic crepant identity on $C$, identifies that Proj with the contracted @{term:def:ksba-compactification/stable} reduction, including its boundary, and identifies its special pair with $(Z_0,\varepsilon\bar W_0)$. This construction @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change}.

Every @{term:def:closed-subset/closed} normalized graph point above $z$ or $y$ is realized by such an actual generic-$U$ trait after finite @{term:def:base-scheme/base-change}. The reverse and forward high-Veronese [comparisons]{.other-sense} force its opposite unnormalized class to be respectively $(X_0,C/2+\varepsilon W_0')$ or $(Z_0,\varepsilon\bar W_0)$, in each case a single class. The possible normalized coordinates then lie in a finite normalization @{term:def:base-scheme/fibre}, so both $\pi_1^{-1}(z)$ and $\pi_0^{-1}(y)$ are finite @{term:def:scheme-as-lrs/schemes}.

**The common open [comparison]{.other-sense}.** Let $U_i\subset Y_i$ be the [maximal]{.other-sense} open over which the proper birational projection $\pi_i:G^\nu\to Y_i$ is an @{term:def:isomorphism-of-objects/isomorphism}. Since each $Y_i$ is normal, Stacks Project Lemma 33.17.3(3) [@stacks-0BFP] puts every finite-fibre point proved above in the corresponding $U_i$. In particular, $\pi_1$ is an @{term:def:isomorphism-of-objects/isomorphism} near $z$, so its @{term:def:scheme-as-lrs/scheme} @{term:def:base-scheme/fibre} there is one reduced point $g$. That point lies over $y$, and the forward finite-fibre conclusion puts $g$ over $y$ in $\pi_0^{-1}(U_0)$ as well. Hence
$$V=\pi_0^{-1}(U_0)\cap\pi_1^{-1}(U_1)$$
is an open subset of $G^\nu$ containing every matched graph point above the endpoints with one $\frac14(1,1)$ singularity and Du Val singularities elsewhere. Its two projections are @{term:def:isomorphism-of-objects/isomorphisms} onto their open @{term:def:codomain-of-a-map/images} in $Y_{\rm res}$ and $Y_{\rm con}$, so the dense-locus correspondence is an @{term:def:isomorphism-of-objects/isomorphism} on those common open @{term:def:codomain-of-a-map/images}.
:::


::: {.proposition #prop:coble-normal-klt-contracted-typei title="Normal klt contracted limits have Type I period monodromy"}
Keep $U$, $Y_{\mathrm{con}}$ and $\varepsilon$ as in @thm:coble-two-pair-arcwise-models. Let $(\mathcal Z,\varepsilon\overline{\mathcal W})\to(T,0)$ be a contracted @{term:def:ksba-compactification/stable} family from that theorem with generic point in $U$, including coefficient traits over extension fields of $\CC$ and their finite extensions. Write $(Z_0,\varepsilon\bar W_0)$ for its special pair. If $Z_0$ is geometrically integral, normal and klt, then the prescribed generic [canonical]{.other-sense} K3 cover admits a smooth proper algebraic-space model after a finite extension of $T$. The pulled-back étale realization of the actual K3 cohomology has zero monodromy logarithm. On complex analytic arcs, the actual integral K3 VHS has Type I limiting monodromy.

If a Type II or III endpoint has $Z_0$ geometrically integral and normal, then $Z_0$ is strictly log @{term:def:mmp-singularities/canonical} somewhere, and every strictly log @{term:def:mmp-singularities/canonical} germ lies off $\operatorname{Supp}\bar W_0$.
:::

::: {.proof}
After a finite extension defining the prescribed generic cover, write $T=\operatorname{Spec}A$, with uniformizer $t$ and fraction field $K$. Normality of the two surface @{term:def:base-scheme/fibres} makes them Cohen--Macaulay; flatness then makes $\mathcal Z$ Cohen--Macaulay. At a @{term:def:base-scheme/horizontal} codimension-one point its local ring is @{term:def:regular-scheme/regular} by normality of the generic @{term:def:base-scheme/fibre}. The only vertical prime is the reduced integral @{term:def:base-scheme/fibre} $Z_0$; at its generic point the [maximal]{.other-sense} ideal is generated by $t$, since the quotient by $t$ is a field. Thus $\mathcal Z$ is normal by Serre's criterion. The generic relation $2K_{Z_\eta}\sim0$ follows from @thm:coble-log-enriques-resolution. A rational function witnessing it has
$$
2K_{\mathcal Z/T}-\operatorname{div}(f)=aZ_0
=\operatorname{div}(t^a)
$$
for some $a\in\mathbf Z$. It therefore gives a trivialization
$\theta:\omega_{\mathcal Z/T}^{[2]}\simeq\mathcal O_{\mathcal Z}$.

The relative dualizing sheaf is @{term:def:flat-morphism/flat} over $T$ and restricts to the dualizing sheaf on each @{term:def:base-scheme/fibre} (see [@stacks-0BV8; @stacks-0C0Z]). On the relatively Gorenstein locus, $\theta$ is an [invertible]{.other-sense} multiplication on its square. This locus contains every codimension-one point of each normal @{term:def:base-scheme/fibre}. Reflexive extension on the @{term:def:base-scheme/fibres} consequently gives $\omega_{Z_s}^{[2]}\simeq\mathcal O_{Z_s}$, with the multiplication induced by $\theta$. The generic $1/4(1,1)$ point extends to a section after a finite extension by properness. Its specialization remains non-Gorenstein, because the relatively Gorenstein locus is open [@stacks-0C09]. Thus both @{term:def:base-scheme/fibres} have an index-two point, and every local @{term:def:index-of-log-del-pezzo-surface/index} divides two.

Form the algebra
$$
\mathcal A=\mathcal O_{\mathcal Z}\oplus\omega_{\mathcal Z/T},
\qquad
\omega_{\mathcal Z/T}\otimes\omega_{\mathcal Z/T}
\longrightarrow\omega_{\mathcal Z/T}^{[2]}
\xrightarrow{\theta}\mathcal O_{\mathcal Z},
$$
and put $\mathcal V=\operatorname{Spec}_{\mathcal Z}\mathcal A$. It is finite over $\mathcal Z$, proper and @{term:def:flat-morphism/flat} over $T$, and its @{term:def:base-scheme/fibre} algebra is $\mathcal O_{Z_s}\oplus\omega_{Z_s}$ with this [canonical]{.other-sense} multiplication. On the generic @{term:def:base-scheme/fibre} $\theta$ can differ from the multiplication of the prescribed [canonical]{.other-sense} cover by $c\in K^\times$: the ratio is an [invertible]{.other-sense} function on the proper geometrically integral $Z_\eta$, hence a constant. Adjoining $\sqrt c$ identifies the two cover algebras by rescaling their [canonical]{.other-sense} summands. We make this finite extension and retain that identification.

On every @{term:def:base-scheme/geometric-fibre} the cover is étale at index-one points and is the local index-one cover at index-two points. Its algebra is $S_2$, as the direct sum of two reflexive sheaves on a normal surface, and it is étale in codimension one; hence the cover is normal. If it were disconnected, its two components would each have @{term:def:degree-of-finite-morphism/degree} one over the normal integral $Z_s$. Each would be finite and birational, hence isomorphic to $Z_s$, contradicting the connected local index-one cover at an index-two point. The tautological trivialization of the @{term:def:canonical-bundle/canonical-sheaf} on the étale locus extends reflexively, giving $\omega_{V_s}\simeq\mathcal O_{V_s}$.

Since $Z_s$ is klt and the cover is étale in codimension one, the finite-cover @{term:def:discrepancy} formula makes $V_s$ klt. Its @{term:def:canonical-bundle/canonical-divisor} is Cartier, so its discrepancies are integers; being greater than $-1$, they are nonnegative. A [canonical]{.other-sense} surface singularity is Du Val [@CKM88, Proposition 6.7, Definition 6.8 and Propositions 6.10--6.11, pp. 40--42]. Thus both @{term:def:base-scheme/geometric-fibres} of $\mathcal V/T$ have only rational double points.

The generic @{term:def:base-scheme/fibre} is the prescribed one-node contraction of a @{term:def:k3-surface/k3-surface}, so $\chi(\mathcal O_{V_\eta})=2$. @{term:def:flat-morphism/initial-flat} proper invariance of Euler [characteristic]{.other-sense} gives $\chi(\mathcal O_{V_0})=2$ [@stacks-0B9T]. Geometric connectedness and trivial dualizing sheaf give $h^0=h^2=1$, and therefore $h^1=0$, on each @{term:def:base-scheme/geometric-fibre}. [Minimal]{.other-sense} Du Val resolutions are crepant and their singularities are rational, so those resolutions are smooth @{term:def:k3-surface/k3-surfaces}.

The relative singular locus of $\mathcal V/T$ is proper with finite @{term:def:base-scheme/fibres}, hence finite over $T$. Artin's simultaneous-resolution theorem applies after a finite extension of the trait [@Art74, Introduction and Theorem 2; @LM18, proof of Proposition 3.1]. The resolution is @{term:def:minimal-resolution-of-surface-singularity/minimal} on each @{term:def:base-scheme/geometric-fibre}, as required in Artin's definition. It gives a proper @{term:def:cells/morphism} $\widetilde{\mathcal V}\to\mathcal V$ for which $\widetilde{\mathcal V}/T$ is smooth and proper, with K3 @{term:def:base-scheme/fibres}. Uniqueness of the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} and the fixed generic-cover identification identify $\widetilde{\mathcal V}_\eta$ with the prescribed generic @{term:def:k3-surface/k3-surface}.

Smooth proper @{term:def:base-scheme/base-change} gives trivial inertia on the $\ell$-adic cohomology after this extension, for every coefficient trait [@LM18, Theorem 2.4]. Let $g$ be the smooth proper structure @{term:def:cells/morphism} on an algebraic complex chart of the universal resolved cover. Apply Betti--étale [comparison]{.other-sense} with coefficients $\mathbf Z/\ell^n$ and take inverse limits. This identifies $R^2g_{\mathrm{\acute et},*}\mathbf Z_\ell$ with the $\mathbf Z_\ell$-realization of the actual integral K3 local system [@AGV72, Exposé XVI, Theorem 4.1]. This [comparison]{.other-sense} respects the @{term:def:endomorphism-monoid/involution} and descends along the chart @{term:def:isomorphism-of-objects/isomorphisms}. Proper smooth @{term:def:base-scheme/base-change} pulls the étale sheaf back to the prescribed generic cover on every coefficient trait. Its monodromy logarithm is therefore zero after unipotent @{term:def:base-scheme/base-change}. On complex analytic arcs the [comparison]{.other-sense} and the injection of the K3 @{term:def:lattice/lattice} into its $\mathbf Z_\ell$-realization give finite integral monodromy. By @thm:coble-equivariant-one-node-boundary and @thm:coble-boundary-integral-vhs, the actual Coble VHS is its anti-invariant integral subsystem, compatibly with the Hodge filtration. The logarithm on the full K3 @{term:def:lattice/lattice} and its Coble subsystem is zero, so the Kulikov type is I by [@AE23, Theorem 3.13].

Now let the normal geometrically integral endpoint have Type II or III. The preceding conclusion excludes klt singularities. The construction of $2K_{Z_0}$ above used only normality and geometric integrality, so $K_{Z_0}$ is $\mathbf Q$-Cartier. Since $(Z_0,\varepsilon\bar W_0)$ is log @{term:def:mmp-singularities/canonical} with effective boundary, $Z_0$ is log @{term:def:mmp-singularities/canonical}. Its non-klt germs are therefore simple [elliptic]{.other-sense}, cusp, or finite quotients of these types [@CKM88, Proposition 6.12, p. 42]. Moreover, $K_{Z_0}+\varepsilon\bar W_0$ is $\mathbf Q$-Cartier, so $\bar W_0$ is $\mathbf Q$-Cartier. At a strictly log @{term:def:mmp-singularities/canonical} point $p$, choose an exceptional divisor $E$ with centre $p$ and $a(E;Z_0)=-1$. If $p\in\operatorname{Supp}\bar W_0$, a positive Cartier multiple of $\bar W_0$ is locally defined by a function vanishing at $p$, hence $\nu_E(\bar W_0)>0$. Then
$$
a(E;Z_0,\varepsilon\bar W_0)
=-1-\varepsilon\nu_E(\bar W_0)<-1,
$$
contrary to log canonicity of the @{term:def:ksba-compactification/stable-pair}.
:::


::: {.question #qst:coble-resolved-contracted-ksba-comparison title="Boundary comparison of the resolved and contracted KSBA compactifications"}


Research: [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671).

Construct the prescribed effective-root realization and [regular]{.other-sense} action for the two-$A_7$ model of @prop:cusp2-two-a7-cover-model, subject to @rmk:cusp2-two-a7-action-obstruction. Determine normalized component variation inside a fixed Type II $(J,j)$ stratum, the zero-degree and wholly Type III conductor @{term:def:pullback-square/pushouts}, and the effect of nonreduced [gluing data]{.other-sense}. Determine the opposite @{term:def:orientation-classes/orientation} also when the two special pairs have no common @{term:def:ksba-compactification/stable} cover. The constraints for reduced gluing, positive-degree conductors and fixed [elliptic]{.other-sense} modulus are @prop:coble-reduced-curve-gluing-rigidity, @prop:coble-typeii-stable-four-point-conductor and @prop:coble-fixed-j-resolved-constant-family.

On the normal @{term:def:irreducible-closed-subset/irreducible} locus with one $1/4(1,1)$ point and otherwise only Du Val singularities, both normalized graph projections are @{term:def:isomorphism-of-objects/isomorphisms} near the matched endpoints by @prop:coble-quarter-ade-normalized-fibres. Determine whether the reduced unnormalized closures are unibranch there and whether the correspondence descends to an @{term:def:isomorphism-of-objects/isomorphism} between neighbourhoods in those closures. Determine the @{term:def:base-scheme/fibres} and their @{term:def:scheme-as-lrs/scheme} structures over the remaining singularity types, reducible or nonnormal surfaces, and Type II/III limits. A normal geometrically integral Type II or III contracted endpoint has strictly log @{term:def:mmp-singularities/canonical} points. Every such point lies off $\operatorname{Supp}\bar W_0$ and has a simple [elliptic]{.other-sense}, cusp or finite-quotient germ as in @prop:coble-normal-klt-contracted-typei.

Determine the @{term:def:base-scheme/fibres} and exceptional loci of both reductions $\phi_i$ and of both normalized-graph projections $\pi_i$. By @prop:coble-normalized-graph-fibre-criterion, determine whether one of $\phi_0,\phi_1$ factors through the other, or construct an integral curve in a @{term:def:base-scheme/fibre} of one reduction which the other reduction does not contract. At the trait level this asks for actual traits with equal normalized resolved limits and unequal normalized contracted limits, or vice versa. Construct the relevant components, conductors and gluing @{term:def:endomorphism-monoid/involutions} using the integral-affine, Kulikov and @{term:def:dlt-model/dlt-models}, and identify their two @{term:def:ksba-compactification/stable} contractions with the relative log @{term:def:mmp-singularities/canonical} models of @thm:coble-two-pair-arcwise-models. Compare the constructed models by the traitwise section-ring identity and determine equality of their points in the normalized coarse closures.

The normalized Heegner closure in @cor:coble-polarized-semitoroidal-closures is $Y_{\mathrm{con}}$. Determine the compactification $Y_{\mathrm{res}}$, its possible semitoroidal description, and the maps or @{term:def:isomorphism-of-objects/isomorphisms} between the original closures. Compare the @{term:def:hsd-arithmetic-subgroup/arithmetic} gluing of @thm:coble-semitoroidal-normalized-closure with the root-marked ADE/dlt realization, its prescribed [regular]{.other-sense} actions and normal forms in @prob:comparison-theorem. Compute the five restricted plane-model cusp @{term:def:semitoroidal-compactification/semifans} of @rmk:coble-plane-model-invariance-open and determine whether $\Orth(T_\Co)$ carries them to one another. Determine a stable-pair interpretation of the Coxeter @{term:def:toroidal-compactification} with the marking of @warn:coble-marking. The unpolarized compactification and its relation to these constructions are sought in @qst:coble-unpolarized-compactification.

:::

::: {.corollary #cor:coble-degree-two-ksba-normalization title="Normalization of the degree-two Coble stable-pair closure"}

The finite @{term:def:cells/morphism} in @thm:coble-degree-two-compactification(3) is birational, so the normalization of $W_\Delta$ is the normalization of $\bar\Delta$.

:::

::: {.proof}

On the dense locus of @prop:coble-nodal-ksba-specialization, the pair $(Z,\eps\bar W)$ determines the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} $S$, the exceptional curve $C$, and the @{term:def:strict-transform} $W$. The equality $W\sim K_S+2h$ of @prop:coble-pair-class(1) recovers $h$ uniquely in the @{term:def:group/torsion-free} @{term:def:group/group} $\Pic(S)$ (the smooth @{term:def:coble-surface} is a rational surface). The polarized pair determines its @{term:def:period-map/period} by @prop:coble-polarized-moduli(2) and @prop:coble-degree-two-space(2). Hence the finite map is generically @{term:def:injective-map/injective}, and in @{term:def:characteristic-of-field/characteristic} zero a generically @{term:def:injective-map/injective} finite dominant @{term:def:cells/morphism} of integral varieties is birational. The @{term:def:codomain-of-a-map/source} is normal, which gives the claimed normalization by the universal property of normalization.

:::


::: {.theorem #thm:coble-semitoroidal-normalized-closure title="Normalization of a type IV subdomain closure"}

Let $V\subset V'$ be a rational @{term:def:polarization/nondegenerate} quadratic subspace of @{term:def:signature} $(2,n)$ in @{term:def:signature} $(2,n')$, with $n\ge3$. Let $G'$ be an integral congruence @{term:def:arithmetic-group} on $V'$, and $H$ the @{term:def:codomain-of-a-map/image} on $V$ of its setwise subdomain @{term:def:group-orbit/stabilizer}. Use connected [domains]{.other-sense} and component-preserving actions. Suppose $X=\bD(V)/H\to Y=\bD(V')/G'$ is generically @{term:def:injective-map/injective}. For a @{term:def:semitoroidal-compactification} $\overline Y^{\mathcal F}$, the normalization $Z$ of the reduced closure of $X$ in it is the @{term:def:semitoroidal-compactification} of $X$ whose @{term:def:maximal-cone-of-fan/maximal-cones} are the full-dimensional intersections of the ambient @{term:def:semitoroidal-compactification/semifan} with the cusp subspaces of $V$. The faces and rank-two compatibility data are those of this resulting @{term:def:semitoroidal-compactification/semifan}.

:::

::: {.proof}

Choose an ambient toroidal fan $\mathcal G$ refining $\mathcal F$ by [@AE23, Thm. 5.14]. For each @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $I$ in $V$ the inclusion of cusp spaces is $I^{\perp V}/I\hookrightarrow I^{\perp V'}/I$. Intersect the ambient fan with these subspaces to obtain $\mathcal G_X$. The finite toroidal and [minimal]{.other-sense} maps with these induced @{term:def:closed-cone/cones} are supplied by K.-W. Lan, [@Lan22], Proposition 3.4(1)--(5), in Case (1), with the weaker level-inclusion hypothesis of Proposition 3.4. In particular part (4) specifies the induced @{term:def:closed-cone/cones}, and part (5) gives finiteness for that choice.

For application to these @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients, take a normal neat principal congruence subgroup of the ambient @{term:def:group/group}, preserving the component and with determinant one. Take it sufficiently deep that its subdomain @{term:def:group-orbit/stabilizer} acts trivially on the @{term:def:definiteness/negative-definite} @{term:def:orthogonal-complement/orthogonal-complement} of $V$: the integral isometry @{term:def:group/group} of the complementary @{term:def:lattice/lattice} is finite. The @{term:def:codomain-of-a-map/source} @{term:def:group/group} on this level is the induced @{term:def:congruence-group/congruence-group} for the inclusion $\mathrm{SO}(V)\hookrightarrow\mathrm{SO}(V')$ acting identically on the @{term:def:orthogonal-complement/orthogonal-complement}. This inclusion respects the type IV Shimura data. The rational cusp-space maps are precisely the above inclusions and their rank-two analogues. The rational @{term:def:closed-cone/cones} are unchanged on passing to the neat level. Every element of $H$ lifts to the original ambient @{term:def:group-orbit/stabilizer}, so the intersection fan is $H$-invariant. The maps descend after composition with the maps to the original @{term:def:codomain-of-a-map/targets}: invariance under the finite level quotient holds on the dense [domain]{.other-sense} and hence everywhere by separatedness. The descended maps are proper with finite @{term:def:base-scheme/fibres}, hence finite.

The toroidal map $X^{\mathcal G_X}\to\overline Y^{\mathcal F}$ factors through $Z$, by dominance onto the reduced closure and normality of the [source]{.other-sense}. The [minimal]{.other-sense} map $X^{\mathrm{BB}}\to Y^{\mathrm{BB}}$ is finite and generically @{term:def:injective-map/injective}, so $X^{\mathrm{BB}}$ is the normalization of its reduced @{term:def:codomain-of-a-map/image}. Thus the map from $Z$ to that @{term:def:codomain-of-a-map/image} factors through $X^{\mathrm{BB}}$. Over the open @{term:def:hsd-period-domain/period} locus the same normalization identifies the interior with $X$, and boundary maps to [minimal]{.other-sense} boundary by Lan, Proposition 3.4(1) and the compatibility of the [minimal]{.other-sense} and toroidal maps. We have the sandwich
$$
X^{\mathcal G_X}\longrightarrow Z\longrightarrow X^{\mathrm{BB}}
$$
extending the identity on $X$. Theorem 5.14 of [@AE23] applies, proving that $Z$ is semitoroidal.

To determine its @{term:def:semitoroidal-compactification/semifan}, use the contracted-curve construction in the proof of that theorem. Let $\tau$ be the codimension-one face between adjacent full-dimensional @{term:def:closed-cone/cones} of $\mathcal G_X$. Its relative interior meets the @{term:not:reflection-groups-sign-convention/positive-cone} because $n\ge3$. Denote the real @{term:def:codomain-of-a-map/source} and ambient cusp spaces by $B\subset B'$, and let $\kappa$ be the ambient @{term:def:semitoroidal-compactification/semifan} @{term:def:closed-cone/cone} whose relative interior contains the relative interior of $\tau$. This is well defined by the induced fan and the ambient refinement. On the dense one-dimensional @{term:def:split-torus/torus} of the boundary curve of $\tau$, the cocharacter map to the ambient semitoroidal stratum is
$$
B/\operatorname{span}\tau\ \longrightarrow\ B'/\operatorname{span}\kappa.
$$
This is the composite of the @{term:def:split-torus/torus} map of Lan, Proposition 3.4(2)--(3), and the @{term:def:split-torus/torus} quotient in [@AE23, Thm. 5.13]. Finite @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients and the finite normalization map do not change whether the curve is contracted. The displayed map is zero exactly when $B\subset\operatorname{span}\kappa$. At a relative interior point of $\tau$ the @{term:def:closed-cone/cone} $\kappa$ contains a neighborhood in its span; thus this zero condition holds exactly when the two adjacent @{term:def:codomain-of-a-map/source} @{term:def:closed-cone/cones} lie in the same full-dimensional intersection $\kappa\cap B$. The converse follows by taking a neighborhood across their common face. The chambers in each such intersection are connected by these adjacencies: join interior points by a @{term:def:path-connectedness} in the convex intersection inside the @{term:not:reflection-groups-sign-convention/positive-cone}, avoiding codimension-two faces. Local finiteness gives finitely many crossings. Hence the [maximal]{.other-sense} merged @{term:def:closed-cone/cones} in the proof of Theorem 5.14 are exactly the full-dimensional intersections. The same theorem supplies the faces, admissibility and rank-two compatibility.

:::

::: {.corollary #cor:coble-polarized-semitoroidal-closures title="Normalized Coble stable-pair closures"}

The normalization of $\bar Z_P$ in @thm:coble-plane-model-compactification is the @{term:def:semitoroidal-compactification} for the restricted degree-two K3 ramification @{term:def:semitoroidal-compactification/semifan}. The normalization of $\bar\Delta$ in @thm:coble-degree-two-compactification is the @{term:def:semitoroidal-compactification} for the restrictions $\mathcal F^k\cap\delta^\perp$, $k=2,3,4,5$, of @thm:coble-pair-semifan.

:::

::: {.proof}

For the plane model take $V=T_\Co\otimes\QQ\subset V'=e_0^\perp\otimes\QQ$. The ambient @{term:def:group/group} contains the @{term:def:mm-integral-spinor-data} by unimodular gluing, and so is congruence. The @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/image} and generically @{term:def:injective-map} are those of @prop:coble-plane-model-space. Algebraicity and the finite [minimal]{.other-sense} extension follow from the neat-level construction in @thm:coble-semitoroidal-normalized-closure. Apply that theorem to the ambient semitoroidal normalization of [@AET23, Thm. 1.2]. The resulting normalized closure maps finitely onto the closure of the @{term:def:ksba-compactification/stable-pairs}. On the general double-plane locus the pair determines the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} and the @{term:def:pullback-of-divisor/pullback} of the ramification divisor, of class $3e_0$; the Picard @{term:def:group/group} of a smooth K3 is @{term:def:torsion-free-module/torsion-free}, so the @{term:def:numerical-polarization/polarization} $e_0$ is recovered. The polarized @{term:def:period-map/period} therefore is recovered, by Torelli. The finite map is birational, so it is the normalization of the stable-pair closure.

For the numerical degree-two model use $V=T_\Co\otimes\QQ=\delta^\perp\subset T_\En\otimes\QQ$ and the ambient @{term:def:group/group} $\Gamma_{\En,2}$, which contains the @{term:def:mm-integral-spinor-data} by unimodular gluing with the identity on $S_\En$ fixing the @{term:def:numerical-polarization/polarization}. The setwise @{term:def:group-orbit/stabilizer} of the rational line $\QQ\delta$ sends its @{term:def:saturation/primitive-vector} to $\pm\delta$; the @{term:def:reflection-in-a-vector/reflection} in $\delta$ belongs to $\Gamma_{\En,2}$ and is trivial on its perpendicular, so its @{term:def:group-orbit/stabilizer} @{term:def:codomain-of-a-map/image} is exactly $R_{\gent}$. The interior map is generically @{term:def:injective-map/injective} by @prop:coble-degree-two-space(2) and its referenced normalization. Apply @thm:coble-semitoroidal-normalized-closure with [@AEGS25, Thm. 5.9]. The normalization of $W_\Delta$ is the asserted restricted compactification, and @cor:coble-degree-two-ksba-normalization identifies it with the normalization of $\bar\Delta$.

:::


The published theorem for a fixed curve of genus at least $2$ does apply to the K3 cover of a surface with a degree-$2$ @{term:def:numerical-polarization/polarization}, for a second @{term:def:endomorphism-monoid/involution}.
The K3 cover of a surface of @prop:coble-quarter-singularity is the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of a double cover of $\PP^1\times\PP^1$ branched along a curve of bidegree $(4,4)$ with one node. Such resolutions, with the covering @{term:def:endomorphism-monoid/involution}, form the family of type $(3,3,1)$: it is the $(+1,+1)$-move from $(2,2,0)$, on which the fixed curve of genus $9$ acquires a node and the fixed curve of the limit has genus $8$ [@AE22, Lemma 4.10, arXiv v2 p. 19].
So [@AEH24, Thm. 3.24, arXiv v2 p. 14] holds for that family, of dimension $17$. Its hypothesis fails for $\sigma$ itself, whose fixed curve $\bar C$ is rational.

::: {.proposition #prop:coble-polarized-actual-period-loci title="The two arithmetic covers and their actual smooth loci"}

Fix a connected @{term:def:hsd-period-domain/period-domain} $D=D^+(T_\Co)$, set $G=\Orth^+(T_\Co)$, $H_A=R_{\gent}\cap G$ and $H_P=\Gamma_P\cap G$. Use the compatible markings of @thm:gamma-co-is-the-stack-monodromy. Then the unmarked and degree-two universal monodromy @{term:def:codomain-of-a-map/images} are $G$ and $H_A$, respectively. The two @{term:def:hsd-arithmetic-subgroup/arithmetic} forgetful maps
$$
D/H_P\longrightarrow D/G,\qquad D/H_A\longrightarrow D/G
$$
are finite of @{term:def:degree-of-finite-morphism/degrees} $12\,951\,552$ and $67\,456$, respectively. On the degree-two side their restriction over the classical Coble @{term:def:hsd-period-domain/period} locus is the [exact]{.other-sense} degree-two @{term:def:hsd-period-domain/period} space, including the special Picard loci at which the actual @{term:def:nef-cone/nef} @{term:def:numerical-polarization/polarization} is defined; for the wider smooth moduli problem the corresponding restriction is over the complement of the anti-invariant root arrangement. On the plane side the actual ten-nodal presentation has @{term:def:hsd-period-domain/period} space the quotient of the nodal-sextic arrangement complement by $H_P$. Its map is the restriction of the indicated @{term:def:hsd-arithmetic-subgroup/arithmetic} map. On a nonempty Zariski open of the unpolarized @{term:def:hsd-period-domain/period} quotient, the plane map is finite of the full stated @{term:def:numerical-polarization/degree}.

The normalized closures in @cor:coble-polarized-semitoroidal-closures contain the respective full @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients $D/H_P$ and $D/H_A$ as open subvarieties. The actual @{term:def:hsd-period-domain/period} spaces above are dense open loci in these @{term:def:hsd-arithmetic-subgroup/arithmetic} interiors.

:::

::: {.proof}

The actual @{term:def:group/group} identifications are @thm:gamma-co-is-the-stack-monodromy. The two full @{term:def:arithmetic-group/arithmetic-groups} contain the @{term:def:mm-integral-spinor-data} by @prop:coble-polarized-moduli(1). That @{term:def:kernel-cokernel} contains a component-reversing isometry, the @{term:def:reflection-in-a-vector/reflection} in the positive norm-two generator of $T_\Co=\langle2\rangle\oplus E_{10}(2)$: it is minus the identity on the first factor, acts trivially on its order-two @{term:def:metric-dual/discriminant-group} and on the second factor, and reverses the @{term:def:orientation-classes/orientation} of a positive two-plane containing the generator. Thus restricting both ambient and covering @{term:def:group/groups} to the @{term:def:group-orbit/stabilizer} of $D$ leaves their indices unchanged. Since both covering @{term:def:group/groups} contain the projectively trivial subgroup $\{\pm\id\}$, these indices are their generic covering @{term:def:degree-of-finite-morphism/degrees}. @{term:def:hsd-arithmetic-subgroup/initial-arithmetic} finiteness is the finite-index quotient construction; the indices were computed in @prop:coble-plane-model-space(1) and @prop:coble-degree-two-space(2).

The [exact]{.other-sense} degree-two loci, their [saturation]{.other-sense} as preimages under $D/H_A\to D/G$, and Torelli on the actual @{term:def:isomorphism-of-objects/isomorphism} classes are @lem:d2-degree-two-base and @thm:coble-degree-two-torelli. For the plane model, the @{term:def:group/group} of the effective unlabelled presentation in [@YZZ25, Theorem 3.4 and Propositions 6.5--6.6] is precisely $H_P$: the gluing computation of @prop:coble-plane-model-space(1) fixes $e_0$ and permutes the ten perpendicular root classes up to signs, and the plane-period computation in @thm:gamma-co-is-stable identifies its positive restriction. The actual cover presentation has the same @{term:def:hsd-period-domain/period} space by @lem:d2-unpolarised-family and the @{term:def:projective-action/projective-monodromy} computation there. The @{term:def:nodal-enriques-surface/nodal} locus is a nonempty algebraic open in this @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient, by the arrangement-complement description in Yu--Zheng--Zhong, arXiv:2505.16727, Theorem 3.4 (p. 8), its proof and Remark 3.10 (p. 11), where the quotient of the excluded arrangement is a divisor. Its complement has @{term:def:closed-subset/closed} [image]{.other-sense} under the finite @{term:def:hsd-arithmetic-subgroup/arithmetic} forgetful map, of smaller dimension. Removing this @{term:def:codomain-of-a-map/image} gives a nonempty open over which all sheets are actual ten-nodal presentations.

The actual @{term:def:hsd-period-domain/period} spaces contain the @{term:def:picard-general-coble} points of their respective @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients, by the marked-family construction and the two @{term:def:numerical-polarization/polarization} computations. Hence the actual plane and degree-two loci have the same reduced closures as the @{term:def:hsd-arithmetic-subgroup/arithmetic} Noether--Lefschetz and Heegner loci used in the two compactification constructions. The plane @{term:def:ksba-compactification/stable-pair} at a @{term:def:nodal-curve/nodal} point recovers its degree-two quasipolarized K3 resolution and the ten exceptional curves: in the double plane their singularities are exactly ten $A_1$ points. The @{term:not:invariant-coinvariant-sublattices} is the @{term:def:saturation/primitive} closure of the span of the @{term:def:coble-polarization-classes} and these ten roots, so any other preimage branch of the same ten-nodal @{term:def:period-map/period} has the same @{term:not:invariant-coinvariant-sublattices}. The plane normalization is thus @{term:def:injective-map/injective} on that locus. The actual degree-two stable-pair closure is compared on its dense open by @prop:coble-nodal-ksba-specialization and @cor:coble-degree-two-ksba-normalization. Their common reduced @{term:def:irreducible-closed-subset/irreducible} closure has a single normalization. The normalized closures are those of @cor:coble-polarized-semitoroidal-closures, which include the full @{term:def:hsd-arithmetic-subgroup/arithmetic} interior by @thm:coble-semitoroidal-normalized-closure. The point in @lem:d2-degree-two-base(4) lies in the @{term:def:hsd-arithmetic-subgroup/arithmetic} Heegner interior outside the wider smooth degree-two Coble @{term:def:hsd-period-domain/period} locus.

:::

## Compactifications of the unpolarized arithmetic quotient

::: {.proposition #prop:coble-bb-finite title="The Baily--Borel compactifications"}

Let $\Gamma'\iscontainedin\Orth(T_\Co)$ be a subgroup that contains $\ker\rho$. Then the covering $\bD(T_\Co)/\Gamma'\to F^{\mathrm{un}}_\Co$ extends to a finite @{term:def:cells/morphism} of the Baily--Borel compactifications.
:::

::: {.proof}

Put $\Gamma=\Orth(T_\Co)$ and $N=\ker\rho$, a normal subgroup of finite @{term:def:index}, and for a @{term:def:group/group} $G$ between $N$ and $\Gamma$ let $A(G)$ be the graded ring of $G$-automorphic forms on $\bD(T_\Co)$.
The Baily--Borel compactification of $\bD(T_\Co)/G$ is the @{term:def:projective-variety/projective} spectrum of $A(G)$, the forms of @{term:def:numerical-polarization/degree} $k$ being the sections of the $k$-th power of an @{term:def:ample-line-bundle/ample-line-bundle} on it [@Loo02, Thm. 2.4], as in the proof of @cor:looijenga-empty-arrangement. So $A(G)$ is a @{term:def:module-subcategories} algebra.
The finite @{term:def:group/group} $\Gamma/N$ acts on $A(N)$ with ring of invariants $A(\Gamma)$, so $A(N)$ is a finite module over $A(\Gamma)$, and so is its subring $A(\Gamma')$.
A finite extension of graded rings induces a finite @{term:def:cells/morphism} of @{term:def:projective-variety/projective} spectra, and on $\bD(T_\Co)/\Gamma'$ it is the covering.
:::

A @{term:def:semitoroidal-compactification} of $\bD(T_\Co)/\Gamma'$ maps to its Baily--Borel compactification (@cor:toroidal-to-baily-borel), and so to that of $F^{\mathrm{un}}_\Co$.
A $\Gamma'$-admissible @{term:def:semitoroidal-compactification/semifan} $\mcf'$ is the restriction of an $\Orth(T_\Co)$-admissible @{term:def:semitoroidal-compactification/semifan} exactly when $g(\mcf'_I)=\mcf'_{gI}$ for every $g\in\Orth(T_\Co)$ and every @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line $I$; then it defines a @{term:def:semitoroidal-compactification} of $F^{\mathrm{un}}_\Co$ (@def:semitoroidal-compactification), and the compactification of the cover maps finitely onto it. Call $\mcf'$ *$\Orth(T_\Co)$-invariant* in that case.

::: {.theorem #thm:coble-symmetrized-compactification title="Semitoroidal descent using all conjugate polarizations"}

Use one connected component $D$ of the Coble @{term:def:hsd-period-domain/period-domain} and let $\Gamma$ be the component-preserving subgroup of $\Orth(T_\Co)$. Write $X_G=D/G$ for a finite-index subgroup $G$ of $\Gamma$. Take either normalized polarized compactification $Y_H$ from @cor:coble-polarized-semitoroidal-closures, at $H=\Gamma_P$ or $R_{\gent}$ intersected with $\Gamma$, with @{term:def:semitoroidal-compactification/semifan} $\mathcal F_H$. Then there is a normal @{term:def:projective-variety/projective} @{term:def:semitoroidal-compactification} of $X_G$ whose @{term:def:maximal-cone-of-fan/maximal-cones} are the full-dimensional intersections of @{term:def:closed-cone/cones} of the finite collection of translated @{term:def:semitoroidal-compactification/semifans}
$$
\{g\mathcal F_H:g\in G/(G\cap H)\}.
$$
The faces and rank-two compatibility data are those of this common refinement. This applies in particular to $D/\Gamma_\Co$ with $\Gamma_\Co=\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy, the universal monodromy of the unpolarized cover stack $\mathcal K^{\mathrm{an}}$ (@def:gamma-co-groups(1)), which is the full unpolarized @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient on one component.

:::

::: {.proof}

Put $N=\bigcap_{g\in G}g(G\cap H)g^{-1}$, the finite-index normal [core]{.other-sense}. For each left coset $g(G\cap H)$ define $p_g:X_N\to X_H$ by $[x]\mapsto[g^{-1}x]_H$. The map is independent of the coset representative, and normality of $N$ makes it well defined. Let $Z_N$ be the normalization of the reduced graph closure
$$
X_N\longrightarrow X_N^{\mathrm{BB}}\times\prod_{g(G\cap H)}Y_H,\qquad
[x]\longmapsto\qty{[x],(p_g([x]))_g}.
$$
Over the open $X_N$ the graph is @{term:def:closed-subset/closed} because the factors are separated, and is isomorphic to the normal variety $X_N$. Hence $Z_N$ contains $X_N$ as an open dense subset and maps to $X_N^{\mathrm{BB}}$. It is @{term:def:projective-variety/projective} since the product is @{term:def:projective-variety/projective} and normalization is finite.

Choose a toroidal fan refining $\mathcal F_H$ [@AE23, Thm. 5.14]. Take the common intersection refinement $\mathcal T$ of its finitely many $G$-translates on the common level $N$. This rational polyhedral fan has full support, is locally finite and $G$-invariant. For admissibility, one may first choose a common admissible refinement of the finite collection at a neat finite-index level, using the standard common refinement of toroidal fans (Lan, [@Lan22], Proposition 4.10 in the same-domain case). Every @{term:def:closed-cone/cone} of the intersection fan contains a @{term:def:closed-cone/cone} of that finer fan of the same dimension with relative interior in its own relative interior. Finiteness of the finer fan's @{term:def:group-orbit/orbits} therefore gives finiteness of the intersection fan's @{term:def:group-orbit/orbits}. For a noncongruence finite-index $G$ the same argument can be made in the congruence ambient @{term:def:group/group}: include all translates by $\Gamma$ of a toroidal refinement for $H$, then use its $\Gamma$-invariant common refinement on every subgroup of finite @{term:def:index}. The level changes do not change the rational @{term:def:closed-cone/cones}.

The @{term:def:toroidal-compactification} $X_N^{\mathcal T}$ maps to all factors $Y_H$ by the toroidal refinement, translation, the finite-level quotient with unchanged fan (Lan, Proposition 3.4(5) in the same-domain case, or the @{term:def:hsd-arithmetic-subgroup/arithmetic} toroidal charts), and semitoroidal contraction [@AE23, Thm. 5.13]. These maps together with the [minimal]{.other-sense} map dominate the graph closure and factor through $Z_N$ by normality. The @{term:def:group/group} $G/N$ acts on the product by its action on the [minimal]{.other-sense} factor and permutation of the other factors, since $p_g(kx)=p_{k^{-1}g}(x)$. The closure and its normalization are invariant. The quotient $Z_G=Z_N/(G/N)$ is normal and @{term:def:projective-variety/projective}, with open $X_G$; projectivity follows by tensoring the translates of an @{term:def:ample-line-bundle/ample-line-bundle} and descending a sufficiently divisible power. All maps are equivariant by separatedness, since they are equivariant on $X_N$. The finite-level toroidal quotient with the same $G$-invariant fan is $X_G^{\mathcal T}$, by the local @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient construction. Thus
$$
X_G^{\mathcal T}\longrightarrow Z_G\longrightarrow X_G^{\mathrm{BB}}
$$
extends the identity, and [@AE23, Thm. 5.14] proves that $Z_G$ is semitoroidal.

To determine the @{term:def:closed-cone/cones}, use the proof of Theorem 5.14 on $X_N^{\mathcal T}\to Z_N$. A Type III boundary curve from a codimension-one face is contracted if and only if every graph coordinate is constant on it, since the [minimal]{.other-sense} coordinate is constant and normalization is finite. In a given coordinate $g$ this is exactly the condition that the adjacent chambers lie in the same @{term:def:closed-cone/cone} of $g\mathcal F_H$: it is the one-dimensional @{term:def:split-torus/torus} calculation of @thm:coble-semitoroidal-normalized-closure with equal @{term:def:codomain-of-a-map/source} and @{term:def:codomain-of-a-map/target} cusp spaces. The simultaneous condition merges exactly the chambers in the full-dimensional intersections in the statement. Each such intersection is convex, so the same path-through-adjacent-chambers argument proves that it is a single merged @{term:def:closed-cone/cone}. Finite quotient by $G/N$ does not change contraction of curves and identifies precisely the $G$-orbits of boundary strata. Theorem 5.14 supplies the compatible rank-two data. This proves the claimed refinement.

The construction yields a finite cover $Z_N\to Z_G$ and maps $Z_N\to Y_H$ recording the individual polarized limits. When $H\subseteq G$ and $\mathcal F_H$ is $G$-invariant, the common refinement equals $\mathcal F_H$, and the resulting map $Y_H\to Z_G$ is the compactified finite forgetful map.


:::

::: {.proposition #prop:coble-degree-two-semifan-not-invariant title="The semifans of the degree-$2$ structure are not invariant"}

Let $\mcf_A$ be the collection of the @{term:def:semitoroidal-compactification/semifans} $\mcf^{k}\intersect\delta^{\perp}$, $k=2,3,4,5$, of @thm:coble-pair-semifan at the four $0$-cusps of $\bD(T_\Co)/R_{\gent}$.
Then $\mcf_A$ is not $\Orth(T_\Co)$-invariant.
:::

::: {.proof}

The @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $T_\Co$ form one @{term:def:group-orbit/orbit} of $\Orth(T_\Co)$ (@thm:unpolarized-cusps), so an element $g$ carries the cusp over $k=2$ to the cusp over $k=5$, and it induces an isometry of their boundary @{term:def:lattice/lattices}.
If $\mcf_A$ were invariant, this isometry would carry $\mcf^2\intersect\delta^{\perp}$ to $\mcf^5\intersect\delta^{\perp}$.
By @thm:coble-pair-semifan(3) the first is a fan and the second is not, and the @{term:def:codomain-of-a-map/image} of a fan under an isometry is a fan.
:::

::: {.remark #rmk:coble-plane-model-invariance-open title="The five plane-model cusp intersections"}

The five $0$-cusps of $\bD(T_\Co)/\Gamma_P$ (@prop:coble-plane-model-space(3)) lie over the one $0$-cusp of $F^{\mathrm{un}}_\Co$ (@thm:unpolarized-cusps) and over the one $0$-cusp of $F_2$ [@AE23, Ex. 9.20, arXiv v3 p. 33].
The @{term:def:semitoroidal-compactification/semifan} that the restriction statement of @rmk:coble-plane-model-semitoroidal assigns to each of them is the intersection of the @{term:def:semitoroidal-compactification/semifan} of [@AET23, §4D, arXiv v3 p. 26], a decomposition of the @{term:not:reflection-groups-sign-convention/positive-cone} of $U\oplus E_8^2\oplus A_1$, with the subspace spanned by the boundary @{term:def:lattice/lattice} of $T_\Co$ at that cusp.
Their calculation and equivariance under $\Orth(T_\Co)$ are part of @qst:coble-resolved-contracted-ksba-comparison.

:::

::: {.remark #rmk:coble-unpolarized-what-remains title="Compactifications of the unpolarized period space"}

The unpolarized @{term:def:hsd-period-domain/period} space $F^{\mathrm{un}}_\Co$ has its Baily--Borel compactification and the @{term:def:toroidal-compactification} for the Coxeter fan at its one $0$-cusp (@thm:coble-coxeter-semifan), which is invariant under the full isometry @{term:def:group/group} of the boundary @{term:def:lattice/lattice}.
A @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifan} requires the marking of @warn:coble-marking. By @prop:coble-degree-two-semifan-not-invariant the degree-$2$ structure supplies a nonconstant collection of restricted @{term:def:semitoroidal-compactification/semifans} over the one cusp. At the cusp over $k=2$ the @{term:def:semitoroidal-compactification/semifan} of the degree-$2$ structure is the @{term:def:refinement-coarsening-of-fan/coarsening} of this Coxeter fan by one irrelevant @{term:not:coxeter-polytope-faces} (@thm:coble-pair-semifan(1) and (2)).

For the unpolarized cover stack, @thm:gamma-co-is-the-stack-monodromy gives $\Gamma_\Co=G=\Orth^+(T_\Co)$. Its @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient $\fco=D/G$ is the same @{term:def:hsd-arithmetic-subgroup/arithmetic} variety as $F^{\mathrm{un}}_\Co$ (the other component is exchanged by the @{term:def:reflection-in-a-vector/reflection} described in @prop:coble-polarized-actual-period-loci). Its @{term:def:hsd-arithmetic-subgroup/arithmetic} Baily--Borel boundary is the one line and one plane @{term:def:group-orbit/orbit} of @thm:o2-positive-parabolic-families, with one flag @{term:def:group-orbit/orbit}. The actual degree-two @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient has four line, seven plane and thirteen flag @{term:def:group-orbit/orbits} by the same theorem. The actual smooth @{term:def:period-map/period} loci are those of @prop:coble-polarized-actual-period-loci.

The two polarized @{term:def:hsd-arithmetic-subgroup/arithmetic} quotients map to $\fco$ with @{term:def:numerical-polarization/degrees} $12\,951\,552$ and $67\,456$ by @prop:coble-polarized-actual-period-loci. Their Baily--Borel extensions are finite. The @{term:def:base-scheme/geometric-fibres} of the actual degree-two forgetful stack @{term:def:cells/morphism} over @{term:def:picard-general-coble} objects are infinite by @thm:coble-finite-stack-cover-obstruction.

Applying @thm:coble-symmetrized-compactification with this $G$ to either normalized polarized stable-pair closure constructs a @{term:def:projective-variety/projective} @{term:def:semitoroidal-compactification} of $\fco$ recording the conjugate polarized limits on a common normal level.

For $n=1$ in @qst:coble-n-polarizing-divisor, a divisor $R+a\,f^*H$ with $H$ @{term:def:ample-line-bundle} depends on $H$. On a @{term:def:picard-general-coble} surface, the $\Aut(S)$-orbit of $H$ is infinite by @thm:coble-invariant-classes. For the hyperplane class of a plane model, $\bar C+\sum_i f^*E_i$ is the ramification divisor of the double plane (@thm:coble-plane-model-compactification(1)).
:::
