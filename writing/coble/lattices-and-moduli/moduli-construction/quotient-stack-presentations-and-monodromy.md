# Quotient-stack presentations and monodromy {#sec-quotient-stack-presentations}



## Quotient-stack presentations

Let $M$ be an even lattice of signature $(1,t)$ with $t\leq19$ and a primitive embedding $M\injects L$ into the $\mathrm{K3}$ lattice, and put $N=M^{\perp L}$, of signature $(2,19-t)$ [@Dol96, §3]. Let $\bD_M$ be the period domain of [@Dol96, §3], the set of positive oriented $2$-planes in $N_\RR$, which has two connected components; let $\Delta(N)=\theset{\delta\in N:\delta^2=-2}$ and let $\bD^\circ_M\definedas\bD_M\setminus\bigcup_{\delta\in\Delta(N)}H_\delta$ be the complement of the hyperplanes of the $(-2)$-vectors of $N$ [@Dol96, §3]. Write $\Orth(N)^*\definedas\ker\qty(\Orth(N)\to\Aut(A(N)))$ for the discriminant kernel [@Dol96, Prop. 3.3] and $\Orth(N)^{+,*}\definedas\Orth(N)^*\intersect\Orth^+(N)$ for the subgroup preserving the components of $\bD_M$.

::: {.proposition #prop:quotient-stack-of-periods title="The chamber-retaining and the corrected ample lattice-polarized quotients"}
Over complex spaces fix a primitive embedding of the hyperbolic lattice $M$ into the K3 lattice $L$, put $N=M^{\perp L}$, and let $K=\ker(\Orth(N)\to\Orth(A_N))$.

1. For the corrected lattice-polarization convention of [@AE25, Definitions 4.1–4.2, Theorem 4.7, Corollary 4.8 and Theorem 4.22], fix a very irrational positive vector $h\in M_\RR$ (in no proper rational hyperplane). On the locus where its image is ample, the marked space is $\bD_M^\circ$, and the unmarked-in-$L$ stack with the embedding of $M$ still specified is $[\bD_M^\circ/K]$. For the quasipolarized problem the quotient is instead the quotient of the marked quasipolarized space by $K$; its marked period fibres are the chambers described in Theorem 4.7. In general it is not $[\bD_M/K]$.
2. If $K$ exchanges the two period components, restriction gives the equivalent one-component presentation $[(\bD_M^\circ)^+/K^+]$ in the ample case. For an unpolarized analytic K3 surface the actual stack is $[N_{\mathrm{K3}}/\Orth(L)]$, with the full marked K3 space $N_{\mathrm{K3}}$, not the quotient of the period domain alone.
:::

::: {.proof}
The full markings extending a specified embedding of $M$ are a torsor under the subgroup of $\Orth(L)$ fixing $M$ pointwise. Restriction of this subgroup to $N$ is injective, and its image is exactly $K$ by unimodular gluing: fixing $M$ pointwise forces the identity on its discriminant group, and each such compatible isometry of $N$ extends uniquely. On the given embedding type the marked universal family of Alexeev--Engel, Theorem 4.7, trivializes this torsor locally. A family is thus an equivariant map from its marking torsor to the marked space; conversely one descends the universal marked family along such a torsor. This constructs the mutually inverse functors including arrows over arbitrary complex-space bases, and is the marking construction of their Theorem 4.22. The ample marked period map is an isomorphism by Corollary 4.8, not just an orbit bijection. The unmarked ample quotient retains the actual action of $K$, including elements acting trivially on projective periods.

In the quasipolarized case, transitivity of reflections on a marked period fibre does not identify the quotient stack with the period-domain quotient. At a period with an algebraic root $r\in N$, the reflection in $r$ fixes the period, belongs to $K$, and interchanges $r$ and $-r$. Exactly one of these root signs is effective on a projective K3, by Riemann--Roch and positivity of an ample class. Hence this isometry cannot be the action of an automorphism of that marked object. The quasipolarized quotient uses the marked chamber space, as in the cited theorem.

Restriction to one component is the elementary equivalence of torsor groupoids for a disjoint union of components on which the acting group is transitive. The same marking-torsor proof for the full K3 lattice uses the fine marked space of [@AEH24, §2B, Theorem 2.1]. It applies to the analytic K3 functor, not to a claimed algebraic moduli stack of all K3 surfaces over a mixed-characteristic base. A projective K3 with a $(-2)$-curve gives the same reflection obstruction to the unpolarized period-domain quotient. Strong Torelli identifies automorphisms with the Hodge isometries preserving the Kähler cone, not with all period stabilizers.
:::

::: {.proposition #prop:coble-quotient-presentation title="The corrected ample quotient for the Coble invariant lattice"}
For $M=S_\Co$ and $T=T_\Co$ use the primitive embedding of @prop:coble-period-domain.

1. The primitive embedding is unique up to isometry, by the existence and uniqueness hypotheses in [@Dol96, Prop. 5.1]: $t=10$, $l(A(M))=11$, and its $2$-primary discriminant form contains $q_{U(2)}$. Indeed in the diagonal basis of $M$ the classes $(e_0+e_1)/2$ and $(e_0+e_2)/2$ span this nondegenerate hyperbolic finite form.
2. With the very irrational vector convention in @prop:quotient-stack-of-periods, the actual ample $M$-polarized stack is $[(D^+\setminus Z_T)/\widetilde\Orth^+(T)]$, where $Z_T$ is the $(-2)$-arrangement. Its objects have actual covering involutions, not an extra choice of such an involution.
3. Without the ample-vector convention, the full invariant-marked cover stack retains more chamber information. Even fixing an ample-side chamber in $M_\RR$ for its marking does not make the period map injective on objects; see @thm:coble-chamber-stack-presentations(3).
4. Neither the ample quotient in (2) nor the effective plane-model space is the unmarked Coble stack or the degree-two numerical polarization stack. In particular one cannot deduce the universal unmarked VHS monodromy by this ample quotient.
:::

::: {.proof}
The finite quadratic form in (1) has two independent isotropic generators with pairing $1/2\bmod\ZZ$, as follows from the Gram matrix $\operatorname{diag}(2,-2,\ldots,-2)$; its orthogonal complement splits off by nondegeneracy. This supplies the required $2$-primary condition of Proposition 5.1.

For (2), the component-reversing reflection in the square-two generator of $T=\langle2\rangle\perp E_{10}(2)$ is in $K$, so apply @prop:quotient-stack-of-periods. The involution $\id_M\oplus(-\id_T)$ extends to $L$ because the discriminant groups are 2-elementary. It fixes the ample vector and the Hodge structure. Strong Torelli realizes it uniquely by an involution, and the invariant lattice is exactly $M$. The fixed-locus classification of type $(11,11,1)$, and the quotient construction of @thm:coble-period-surjectivity and @rmk:marked-coble-covers-after-huybrechts, give the actual Coble family. The involution is uniquely determined by its action on integral cohomology, so the same marking and descent construction works on families. Conversely a cover with such an embedding and the specified ample vector is an object of this corrected polarized functor. The positive-dimensional open ample chambers contain very irrational positive vectors; no rational vector is assumed to be ample in every fibre of the unmarked problem.

Claims (3) and (4) follow from the explicit chamber and inertia calculations in @thm:coble-chamber-stack-presentations below.
:::

## Monodromy of a local system on a stack

::: {.theorem #thm:monodromy-exact-sequence title="The monodromy sequence of a local system on a stack, and the covering it defines"}
Let $X$ be a pointed connected topological stack which is locally path connected and semilocally $1$-connected, in the sense of [@Noo05, Definition 18.2], and let $\bL$ be a local system of lattices (@def:local-system-of-lattices) on $X$ with fibre $T$ at $x$, with monodromy representation $\rho\colon\pi_1(X,x)\to\Aut(T)$ (@def:transport-and-monodromy). Put $\operatorname{Mon}(\bL)\definedas\rho\qty{\pi_1(X,x)}$ and $K_\bL\definedas\ker\rho$. Then:

1. The sequence
$$1\too K_\bL\too\pi_1(X,x)\too\operatorname{Mon}(\bL)\too1$$
is exact (@def:exact-complex).
2. By the Galois correspondence between coverings and $\pi_1$-sets [@Noo05, Theorem 18.19 and Corollary 18.20], the subgroup $K_\bL$ corresponds to a pointed connected covering $p\colon(\widetilde X,\tilde x)\to(X,x)$ of topological stacks in the sense of [@Noo05, Definition 18.10], with $p_*\pi_1(\widetilde X,\tilde x)=K_\bL$; its group of deck transformations is $\operatorname{Mon}(\bL)$, and $X$ is the quotient of $\widetilde X$ by that group.
:::

::: {.proof}
1. is the first isomorphism theorem for $\rho$.
2. Coverings of $X$ correspond to $\pi_1(X,x)$-sets by [@Noo05, Theorem 18.19], whose hypotheses are the local ones imposed; the transitive set $\pi_1(X,x)/K_\bL$, on which $\pi_1(X,x)$ acts through $\rho$, corresponds to a connected covering, and [@Noo05, Corollary 18.20] identifies the subgroup as $p_*\pi_1(\widetilde X,\tilde x)$ and supplies the universal cover. The deck transformations of a covering corresponding to a subgroup $K$ are the automorphisms of the $\pi_1$-set $\pi_1/K$, that is $N(K)/K$ by right translations; here $K=K_\bL$ is a kernel (@def:kernel-cokernel) and hence normal, so the deck group is $\pi_1(X,x)/K_\bL=\operatorname{Mon}(\bL)$ and the covering is Galois with that group, so $X$ is its quotient.
:::

Let $\widetilde U$ be a connected manifold and $\Gamma$ a discrete group (@def:group) acting on it properly discontinuously with finite stabilizers, $U=\widetilde U/\Gamma$ the quotient orbifold (@def:orbifold-quotient-structure), $T$ a $\Gamma$-module whose structure $\varphi\colon\Gamma\to\Aut(T)$ is injective, and $\bT=(\widetilde U\times T)/\Gamma$ the equivariant system whose per-loop transport is @lem:orbifold-monodromy-of-a-nonfree-quotient. Then the transport of every loop is $\pi_1^{\mathrm{orb}}(U,\tilde x)\to\Aut(T)$, $(g,\widetilde\gamma)\mapsto\varphi(g)^{-1}$, with image $\varphi(\Gamma)=\Gamma$ and kernel $\pi_1(\widetilde U,\tilde x)$, so the exact sequence is
$$1\too\pi_1(\widetilde U,\tilde x)\too\pi_1^{\mathrm{orb}}(U,\tilde x)\too\Gamma\too1$$
(@lem:orbifold-monodromy-of-a-nonfree-quotient(1)--(2)). Applied with $\widetilde U=\bD(T_\Co)^+$ and $\Gamma=\widetilde\Orth^+(T_\Co)$ acting on $T_\Co$, this gives:

::: {.corollary #cor:monodromy-of-the-descended-local-system-on-f-s title="The tautological descended system on the target $F_S$ has monodromy group $\widetilde\Orth^+(T_\Co)$"}
Let $F_S=\qty[\widetilde\Orth^+(T_\Co)\backslash\bD(T_\Co)^+]$ be the full arithmetic target and equip it with the tautological local system descended from $\bD(T_\Co)^+\times T_\Co$. Its monodromy image is $\widetilde\Orth^+(T_\Co)$ and the kernel is $\pi_1(\bD(T_\Co)^+)$. On the complement of $Z_T$, its restriction is the universal anti-invariant system of the corrected ample invariant-polarized problem of @prop:coble-quotient-presentation(2). The component of the actual invariant-marked cover stack specified in @cor:coble-invariant-marking-monodromy has the same monodromy image, but retains its marked Kähler chambers; it is not identified with this full-domain target (@thm:coble-chamber-stack-presentations(3)). The unmarked and degree-two cover stacks instead have the actual presentations and restriction images of @thm:coble-chamber-stack-presentations(1)--(2).
:::

::: {.proof}
Apply @lem:orbifold-monodromy-of-a-nonfree-quotient with $\widetilde U=\bD(T_\Co)^+$, $\Gamma=\widetilde\Orth^+(T_\Co)$ and its faithful defining action on $T_\Co$. Its per-loop transport has image $\Gamma$ and kernel $\pi_1(\widetilde U)$; @thm:quotient-local-system-descent identifies this with the descended system. On the corrected ample locus, the marking-torsor construction in @prop:coble-quotient-presentation(2) identifies the constant marked system and its descent with the actual universal cohomology system. The path construction of @cor:coble-invariant-marking-monodromy proves the same image for its specified component of the actual invariant-marked problem. Equality of these images does not identify their moduli stacks: the chamber counterexample in @thm:coble-chamber-stack-presentations(3) and the nontrivial degree-two inertia kernel in its clause (2) give the precise obstructions.
:::

## Torelli for Coble covers

::: {.proposition #prop:torelli-for-the-coble-lattice title="Torelli for the Coble lattice"}
Use the full marked spaces of @thm:coble-atlas and the corrected ample invariant-polarization convention of @prop:coble-quotient-presentation. The transfer from K3 covers to their Coble quotients gives the following statements.

1. *Descent along $X\to X/\iota$.* The coarse period theorem of [@DK13, Proposition 3.2] identifies the intrinsic classical Coble moduli space with an open subset of the quotient for $N=\langle2\rangle\oplus E_{10}(2)$. For all smooth covers, @thm:coble-torelli-for-pairs proves the needed transfer: a Hodge isometry intertwining the involutions can be adjusted by a sign and a Weyl element commuting with the involution to preserve the Kähler cones. Strong Torelli then gives an isomorphism of covers commuting with their involutions, and it descends to the Coble quotients. The analogous quotient argument in [@DK13, §5 and Theorem 5.2] treats the different lattice $U\oplus D_9$; the Coble claim uses the pair theorem just cited.
2. *Local Torelli.* On full marked Coble charts the period map is locally an analytic isomorphism onto $D^+\setminus Z_T$ [@AEH24, Lemmas 2.7--2.8; @AE25, Theorem 3.11]. The ample invariant-polarized marked problem of @prop:coble-quotient-presentation(2) is identified with that locus. Without this ample convention, an invariant-lattice marking alone need not determine the Kähler chamber (@thm:coble-chamber-stack-presentations(3)).
3. *The singular Enriques boundary.* The Coble periods are the image of the $(-2)$-Heegner divisor of the Enriques period domain under the quotient by $\Orth(U\oplus E(2))$ [@DK13, the paragraph after Prop. 3.2], so a Torelli statement for smooth Enriques surfaces does not itself restrict to the Coble locus. The geometric boundary and its universal family are instead @thm:coble-equivariant-one-node-boundary, and the integral comparison with the actual degenerating Enriques-cover VHS is @thm:coble-boundary-integral-vhs.
4. *Image and automorphisms.* The full marked smooth-cover image is exactly $D^+\setminus Z_T$ by @thm:coble-period-surjectivity; the classical image is $D_{\mathrm{cl}}$ by @lem:d2-degree-two-base(2). A root of $T_\Co$ becoming algebraic obstructs the covering involution, so surjectivity onto the whole $D^+$ is false. For a cover $(X,\iota)$, pullback identifies its automorphisms, with composition reversed, with the integral Hodge isometries of $H^2(X,\ZZ)$ commuting with $\iota^*$ and preserving the Kähler cone. The degree-two version further fixes $\tilde h$. These are the stabilizers in the actual marked-space quotients of @thm:coble-chamber-stack-presentations, not the stabilizers in $\Orth(T_\Co)$ of the period alone.
:::

::: {.proof}
For (1), use @thm:coble-torelli-for-pairs and the universal property of the finite quotient; the cited DK13 proposition has precisely the classical hypothesis. For (2), restrict local Torelli to the period preimage and then to the open $\rho$-marked locus, as in @rmk:marked-coble-covers-after-huybrechts; the ample identification is @prop:coble-quotient-presentation(2). For (3), the arithmetic mirror description is the paragraph after [@DK13, Proposition 3.2], while the two stated boundary theorems give the actual geometric comparison. For (4), the two cited image theorems prove necessity and realization on their exact loci. Strong Torelli [@AEH24, Theorem 2.1] identifies cone-preserving Hodge isometries with unique isomorphisms. Commutation on cohomology implies commutation with the involution by faithfulness of the K3 cohomology action, so these isomorphisms descend to the quotient surfaces. Preserving $\tilde h$ is equivalent to preserving the chosen quotient class by @prop:coble-relative-picard-cohomology(1). The arithmetic stabilizer can differ from this actual automorphism group: @thm:coble-chamber-stack-presentations exhibits infinite unpolarized inertia and a nontrivial degree-two inertia kernel.
:::

::: {.lemma #lem:coble-deformations-are-not-all-of-Def-S title="The logarithmic tangent sequence and the three normal obstruction directions"}
Let $p\colon X\to S$ be the Coble double cover, with $X$ a $\mathrm{K3}$ surface, $S=\Bl_{10}\PP^2$, and branch $C\in\abs{-2K_S}$. Let $\iota$ be its deck involution and let $\Theta_S(-\log C)$ be the sheaf of derivations preserving the ideal of $C$. Then:

1. $h^1(X,\Theta_X)=20$ and its $\iota$-invariant part has complex dimension $9$. Under the identification $\Theta_X\iso\Omega^1_X$ by contraction with the holomorphic $2$-form, which anti-commutes with $\iota$ because $\iota^*\omega=-\omega$, the eigenspaces are exchanged, so $H^1(X,\Theta_X)^{\iota}\iso H^{1,1}(X,\CC)^{-}=\qty(\Pi^{\perp}\intersect\qty(T_\Co\otimes\RR))_\CC$, of complex dimension $\rank T_\Co-2=9$.
2. There are canonical isomorphisms
   $$
   (p_*\Theta_X)^{\iota}\cong\Theta_S(-\log C),\qquad
   H^j(S,\Theta_S(-\log C))\cong H^j(X,\Theta_X)^{\iota}\quad(j\ge0).
   $$
   The logarithmic tangent sequence and its first-order consequence are
   $$
   0\to\Theta_S(-\log C)\to\Theta_S\to N_{C/S}\to0,
   $$
   $$
   0\to H^1(X,\Theta_X)^{\iota}\to H^1(S,\Theta_S)
     \xrightarrow{\partial}H^1(C,N_{C/S})\to0.
   $$
   In particular the quotient by the image of the invariant cover deformations is exactly the three-dimensional normal obstruction space $H^1(C,N_{C/S})$. The pair-deformation interpretation of these groups is [@CvS06, equation (2.1) and Proposition 2.2(a)--(b)].
3. $H^2(S,\Theta_S)=0$, so the versal deformation functor of $S$ is smooth with tangent $H^1(S,\Theta_S)$, and $h^1(S,\Theta_S)=12$. The local smooth-branch pair germ embedded by (2) consequently has dimension nine and codimension three; its precise scheme-theoretic description is @prop:coble-one-boundary-deformation-germ.
:::

::: {.proof}
1. $h^1(\Theta_X)=20$ for a $\mathrm{K3}$ surface; $H^2(X,\CC)=M_\CC\oplus(T_\Co)_\CC$ with $\rank M=11$, and the period plane $\Pi$ is a positive $2$-plane inside $(T_\Co)_\RR$, so $H^{1,1}(X,\CC)$ has complex dimension $20$ and splits as $M_\CC$ of complex dimension $11$ and $\qty(\Pi^{\perp}\intersect(T_\Co)_\RR)_\CC$ of complex dimension $11-2=9$; since $\iota$ acts as $-1$ on $T_\Co$, the anti-invariant part is the complexification of the second real summand. The contraction $\Theta_X\iso\Omega^1_X$ sends $w$ to $\iota_w\omega$, and $\alpha_{\iota_*w}=\iota^*\iota_w\omega=-\iota_w\iota^*\omega=-\iota^*\alpha_w$ because $\iota^*\omega=-\omega$; so the invariant part of $H^1(X,\Theta_X)$ is the anti-invariant part of $H^{1,1}(X,\CC)$. Serre duality also gives $H^2(X,\Theta_X)=H^0(X,\Omega^1_X)^*=0$, and $H^0(X,\Theta_X)=0$.

2. The cover data satisfy the hypotheses of [@CvS06, §2]: $S$ and $C$ are smooth, $p$ is a double cover, and, with $\mathcal L=\omega_S^{-1}$,
   $$
   \mathcal L^{\otimes2}\cong\OO_S(C),\qquad
   p_*\OO_X\cong\OO_S\oplus\omega_S=\OO_S\oplus\mathcal L^{-1}.
   $$
   Locally, write $C=(t)$ and $X=(z^2=t)$, with another coordinate $y$. An invariant derivation has $D(z)=za(t,y)$ and $D(y)=b(t,y)$, hence descends to $D_*(t)=2ta$ and $D_*(y)=b$. Conversely, if $\widetilde D(t)=tc$ and $\widetilde D(y)=b$, then $D(z)=\tfrac12cz$ and $D(y)=b$ is the unique invariant lift. These formulas preserve the ideal $(t)$, are compatible with the off-branch identification, and glue. Evaluation on $t$ gives the exact sequence in (2.1) of the citation; its quotient is $N_{C/S}$ because ordinary tangent directions can realize every normal section on a smooth branch divisor.

   Since $p$ is finite, $R^jp_*\Theta_X=0$ for $j>0$. Averaging by $\iota$ in characteristic zero is exact and gives the cohomology isomorphism in (2). In particular $H^0$ and $H^2$ of $\Theta_S(-\log C)$ vanish by the K3 vanishing in (1). Since $p^*C=2R$ and $R^2=-2$, one has $C^2=-4$, and $C\cong\PP^1$ gives
   $$
   N_{C/S}\cong\OO_{\PP^1}(-4),\qquad h^0(N_{C/S})=0,
   \quad h^1(N_{C/S})=3,\quad h^2(N_{C/S})=0.
   $$
   The long exact sequence therefore has the displayed short exact segment. Its map is the deformation map of [@CvS06, Proposition 2.2(a)--(b)], not a map obtained from a cotangent pullback. It also gives $H^2(S,\Theta_S)=0$ and $h^1(S,\Theta_S)=9+3=12$; the unobstructed versal statement then follows. @prop:coble-one-boundary-deformation-germ proves the embedded-germ statement independently of the numerical dimensions.
:::

::: {.proposition #prop:coble-one-boundary-deformation-germ title="The one-smooth-boundary germ is a smooth codimension-three subgerm of the surface deformation germ"}
Let $(S,C)$ be as in @lem:coble-deformations-are-not-all-of-Def-S, and let $f:\mathcal S\to B$ be a miniversal algebraic deformation chart of $S$ at a point $b$: it is versal and its Kodaira--Spencer map $T_bB\to H^1(S,\Theta_S)$ is an isomorphism. Put $L=\omega_{f}^{-2}$ and let $c_b\in H^0(S,L_b)$ be the anti-bicanonical section defining $C$. After shrinking $B$ about $b$:

1. $B$ is smooth of dimension $12$.
2. There is a closed smooth subscheme $Z\subset B$ of dimension $9$ and codimension $3$ at $b$ such that, for every based local test family over $T\to B$, the map to $B$ factors through $Z$ exactly when $c_b$ extends to a section of $L_T$ lifting it. Its tangent and normal spaces at $b$ are
   $$
   T_bZ=H^1(S,\Theta_S(-\log C)),\qquad
   T_bB/T_bZ\cong H^1(C,N_{C/S}).
   $$
3. Evaluation gives a relative effective Cartier divisor $\mathcal C\subset\mathcal S_Z$ with $\mathcal C_b=C$. On a further open neighbourhood of $b$ in $Z$, the fibres $\mathcal C_z$ are smooth and geometrically connected, each $S_z$ is a smooth projective rational surface, and
   $$
   \abs{-K_{S_z}}=\varnothing,\qquad
   \abs{-2K_{S_z}}=\{\mathcal C_z\}.
   $$
   This neighbourhood is the local one-smooth-boundary deformation germ of $(S,C)$: every deformation of the central smooth branch pair factors through $Z$, and those satisfying the one-boundary conditions lie in this neighbourhood.
4. Conversely, the same construction identifies the section-preserving germ with the smooth-branch pair deformation problem whose first-order tangent space is computed by [@CvS06, Proposition 2.2(b)]. The construction gives the local isomorphism of germs independently of that citation. In particular the map from that pair germ to the versal surface germ is an embedded nine-dimensional germ, not merely an injection on tangent spaces.


:::

::: {.proof}
*A smooth miniversal chart.* Choose a sufficiently positive projective embedding of $S$. For a square-zero lifting, $H^2(S,\OO_S)=0$ removes the line-bundle obstruction in the units sequence. After replacing the embedding bundle by a sufficiently positive power, higher cohomology vanishing lets a basis of its sections lift; Nakayama's lemma then preserves the projective embedding. Thus the embedded Hilbert deformation chart is formally smooth over the abstract deformation functor. Algebraicity of the polarized-proper stack [@stacks-0D4X] supplies an algebraic chart. Taking a slice transverse to the auxiliary embedding directions makes its Kodaira--Spencer map an isomorphism and gives the stipulated miniversal $B$. By @lem:coble-deformations-are-not-all-of-Def-S, this $B$ is smooth with $\dim T_bB=h^1(S,\Theta_S)=12$. An arbitrary versal chart can contain additional smooth parameters; the absolute dimensions in the statement refer to the miniversal chart.

*Cohomology of the anti-bicanonical line.* By assumption $h^0(S,L_b)=1$. Serre duality gives $h^2(S,L_b)=h^0(S,3K_S)$. The latter group is zero: on the blow-down $S\to\PP^2$, a section restricts to a section on the complement of the centres, extends across their finite union, and $3K_{\PP^2}=\OO_{\PP^2}(-9)$ has no sections. Riemann--Roch now gives
$$
\chi(S,L_b)=1+\frac{(-2K_S)(-3K_S)}2=1+3K_S^2=-2,
$$
so $h^1(S,L_b)=3$. Write $i:C\hookrightarrow S$ for the inclusion. Tensoring the branch-section sequence by $L_b$ yields
$$
0\to\OO_S\xrightarrow{c_b}L_b\to i_*N_{C/S}\to0,
$$
where $L_b=\OO_S(C)$. Since $H^1(S,\OO_S)=H^2(S,\OO_S)=0$, its cohomology sequence identifies
$$
H^1(S,L_b)\xrightarrow{\sim}H^1(C,N_{C/S}).
$$

*The section zero scheme.* The morphism $f$ is proper and of finite presentation, and $L$ is of finite presentation and flat over $B$. Consequently $Rf_*L$ is perfect and commutes with arbitrary derived base change [@stacks-0B91]. Locally at $b$, represent it by a bounded complex of finite free modules. Whenever an entry of a differential becomes an isomorphism at $b$, choose complements, invert the entry after shrinking, and contract that two-term isomorphism. The remaining minimal complex has zero differentials at $b$. The central cohomology computed above therefore leaves only a two-term complex in degrees $0$ and $1$,
$$
E^\bullet:\qquad E^0\xrightarrow{d}E^1,\qquad
\rank E^0=1,\quad \rank E^1=3,\quad d_b=0.
$$
Let $Z=V(d:E^0\to E^1)$ be its zero scheme. For a test base $T\to B$, use $LT^*E^\bullet$: a lift of $c_b$ to a section of the pulled-back $L_T$ amounts locally to a generator of $T^*E^0$ annihilated by $T^*d$, so the map factors through $Z$. This argument uses the differential after base change; it does not assume that $\ker d$ commutes with base change.

*The three equations and their Jacobian.* Given a tangent vector $v\in T_bB$, take its first-order versal family and choose local equations for $c_b$, with its transition functions. Lift those equations and functions. After twisting back by the central transition functions, the first-order differences of local lifts form a Čech cocycle with coefficients in $L_b$; its class in $H^1(S,L_b)$ is precisely $d(v)(c_b)$. Its image under the isomorphism $H^1(S,L_b)\xrightarrow{\sim}H^1(C,N_{C/S})$ is the obstruction to lifting the local equations of $C$, and is the normal obstruction described in the proof of [@CvS06, Proposition 2.2(a)]. These two identifications agree up to sign. Versality and the surjectivity in @lem:coble-deformations-are-not-all-of-Def-S therefore make the derivative of $d$ at $b$ a surjection from $T_bB$ to $\operatorname{Hom}(E^0_b,E^1_b)$. After trivializing the rank-one and rank-three bundles, the three components of $d$ consequently have linearly independent linear terms. Since $B$ is smooth of dimension $12$, these components extend to a regular system of local parameters at $b$, so $Z$ is smooth of codimension $3$ and dimension $9$ at $b$, with the stated tangent and normal spaces.

*Cartier and smoothness of the universal divisor.* The zero-differential section on $Z$ and derived base change give a section $\sigma$ of $L_Z$ lifting $c_b$. Let $\mathcal C=V(\sigma)$. This is locally principal, and its central fibre is $C$, a smooth effective Cartier divisor. Because $\mathcal S_Z\to Z$ is flat and locally of finite presentation, the fibrewise Cartier criterion [@stacks-062Y] makes $\mathcal C$ a relative effective Cartier divisor after shrinking.

The morphism $\mathcal C\to Z$ is proper, being closed in $\mathcal S_Z\to Z$. At every point of $\mathcal C_b=C$ it is flat and of finite presentation with smooth central fibre, so the criterion [@stacks-01V4] gives smoothness there. Its smooth locus is open and contains the whole central curve; the image of its complement is closed by properness. Remove this image from $Z$. Smoothness makes the image of $\mathcal C\to Z$ open [@stacks-01V4], while properness makes it closed. On the connected local base every fibre is therefore nonempty. Finally, $h^0(C,\OO_C)=1$. Perfectness and base change [@stacks-0B91] with upper semicontinuity [@stacks-0BDI] give $h^0(\mathcal C_z,\OO_{\mathcal C_z})\le1$ after shrinking, hence equality on the nonempty smooth proper geometric fibres. Those fibres are thus geometrically connected.

*The open one-boundary conditions.* The equations defining the section on $Z$ make $h^0(S_z,L_z)\ge1$. Upper semicontinuity and the central value give $h^0(S_z,L_z)\le1$, hence equality. The Coble hypothesis gives $h^0(S,-K_S)=0$, and $h^0(S,K_S)=0$ by Serre duality. Also $2K_S\sim-C$; if $D\ge0$ were a nonzero effective member of $|2K_S|$, then the nonzero effective divisor $C+D$ would be principal, which is impossible by pairing with an ample class. Thus $h^0(S,2K_S)=0$. By semicontinuity again, after shrinking,
$$
H^1(S_z,\OO_{S_z})=0,\qquad
H^0(S_z,K_{S_z})=H^0(S_z,2K_{S_z})=0.
$$
These are the hypotheses of the Castelnuovo--Zariski rationality criterion used in the proof of @thm:coble-stackification-smooth-finite-type, so every $S_z$ is rational. The same semicontinuity step for $\omega_f^{-1}$ retains $h^0(S_z,-K_{S_z})=0$. Hence $\mathcal C_z$ is the unique member of $\abs{-2K_{S_z}}$, while $\abs{-K_{S_z}}$ remains empty. This proves the local one-smooth-boundary assertion.

*The converse identification.* Let $(S_T,C_T)$ be a based deformation of $(S,C)$ over $T$. Put $M=\OO_{S_T}(C_T)\otimes\omega_{S_T/T}^2$. Then $M_b\cong\OO_S$, and $S$ rational gives $H^i(S,M_b)=0$ for $i>0$. Apply [@stacks-0B91] to $M$ and repeat the cancellation argument: after shrinking, $Rf_*M$ is an invertible sheaf in degree $0$ and commutes with base change. Evaluation $f^*f_*M\to M$ is an isomorphism on the central fibre and hence, by Nakayama, near it. Thus
$$
\OO_{S_T}(C_T)\cong\omega_{S_T/T}^{-2}\otimes f^*N
$$
for an invertible sheaf $N$ on $T$. After trivializing $N$, the canonical section of $C_T$ gives a lift of $c_b$, so the classifying map $T\to B$ factors through $Z$. This is the section-preserving germ constructed above. Over Artin bases the same conclusion also follows inductively from $H^1(S,\OO_S)=H^2(S,\OO_S)=0$.

On $Z$, conversely, the relative Cartier and smoothness steps give a smooth-branch pair, with the one-boundary conditions imposed exactly on the open neighbourhood described above. These two constructions are inverse on their based local families and commute with base change. They therefore identify the germs.
:::

## The transfer at the level of the stacks

The marked spaces with their Kähler chambers give the analytic stack presentations of @thm:coble-chamber-stack-presentations. The period morphisms below are bijective on the stated isomorphism classes. Their inertia maps have kernels: unnodal unpolarized covers have infinite automorphism groups, while arithmetic period stabilizers are finite, and the numerical degree-two kernel is exhibited in that theorem.

::: {.theorem #thm:coble-period-map-of-the-stack title="The actual period map, with its marking and inertia"}
1. The period map of an actual Coble cover is naturally a map to the arithmetic quotient stack using its anti-invariant marking torsor. For a fully cohomologically marked cover it is a map to $D^+\setminus Z_T$. The eleven invariant classes alone do not give a full marking or a map to an unquotiented period domain.
2. An integral Hodge isometry of covers preserving the labels and intertwining the involutions is induced by a unique isomorphism precisely when it preserves the Kähler cones. The actual unmarked and degree-two stack presentations, including inertia, are @thm:coble-chamber-stack-presentations. The arithmetic period map gives a bijection on isomorphism classes in those two problems, not an equivalence of groupoids.
3. On full marked analytic charts the period map is locally an isomorphism, by [@AEH24, Lemmas 2.7--2.8] and @thm:coble-atlas. Its descent uses the actual marking torsor. The ramification and nef labels of the degree-two problem give the marked subspace described in @thm:coble-chamber-stack-presentations(2).
4. In particular the periods of the actual smooth Coble covers fill $D^+\setminus Z_T$ up to marking, the classical locus is $D_{\mathrm{cl}}$ up to marking, and their degree-two versions have exactly the same respective loci, with the restricted group $H$ as in @lem:d2-degree-two-base. The effective labelled nodal-sextic period problem instead has the locus $A$ of that lemma.
:::

::: {.proof}
The anti-invariant lattice local system and its Hodge line define the asserted equivariant map on the marking torsor; descent of this map is functorial in pullback. Strong Torelli, with the Kähler cone retained, is [@AEH24, Theorem 2.1]; the quotient is recovered from the commuting involution as in @thm:coble-torelli-for-pairs. The point-level and local statements are @thm:coble-torelli-for-pairs, @thm:coble-degree-two-torelli and @thm:coble-atlas. The open loci and all-points assertions are exactly @lem:d2-degree-two-base(2).
:::

::: {.proposition #prop:coble-enriques-maps-and-the-vhs title="The geometric maps and the arithmetic Heegner restriction are different maps"}
1. For each of the three arithmetic Enriques groups $\Gamma$ of @def:gamma-co-groups, the embedding of domains $D(T_\Co)\to D(T_\En)$ in the mirror of $\delta$ induces the finite normalization of the Heegner divisor on arithmetic quotients by $R_\Gamma$ and $\Gamma$ (@thm:normalization). The map is not an open immersion of the smooth surface moduli stacks.
2. On the arithmetic quotient stack of the root hyperplane by its root-line stabilizer there is an anti-invariant lattice subsystem with fibre $\delta^\perp$, obtained from the equivariant constant lattice $T_\En$. Its action factors through the restricted stabilizer. This is a construction on arithmetic stacks, not a restriction of the universal smooth Enriques family to points outside its smooth period locus. The full-divisor assertion for actual smooth D2b is refuted by @lem:d2-degree-two-base(4).
3. Forgetting the surface quotient while retaining the involution gives the geometric map $(S,X\to S,\iota)\mapsto(X,\iota)$ to K3 surfaces with involution. Over complex spaces this is an equivalence onto the type $(11,11,1)$ problem, with inverse the relative quotient, by @thm:coble-chamber-stack-presentations(1). Forgetting the involution further gives a map to the unpolarized K3 stack, not an assertion of full faithfulness for that further map. The universal K3 cohomology local system pulls back along it, and the Coble local system is the integral kernel of $\iota^*+\id$ in that pullback.
4. No family of smooth K3 surfaces with a fibrewise involution over a connected base in characteristic different from two can have both a free-involution fibre and a nonfree-involution fibre. Thus the smooth involution functor with these two alternatives is a disjoint union of open and closed substacks, not a geometric boundary compactification of the Enriques stack.
:::

::: {.proof}
The primitive mirror embedding and restricted arithmetic group are those of @thm:normalization. Its stack-level restriction uses the subgroup preserving the line of $\delta$ (the sign on the line is immaterial to $\delta^\perp$). The constant lattice and its orthogonal subsystem are equivariant for that group, giving the indicated subsystem on the quotient. On the actual family the inverse quotient and its base change are proved in @rmk:marked-coble-covers-after-huybrechts; pullback of the universal cohomology and the integral kernel description commute with local trivialization.

For (4), write $X\to B$ for the smooth proper family and $F$ for the fixed scheme. It is the equalizer of the involution and the identity, hence closed, proper and locally of finite presentation over $B$. It is smooth over $B$: in the infinitesimal lifting criterion for smoothness, take a square-zero extension with ideal $I$ of an affine test scheme and a fixed point over the closed subscheme. Locally a lift to $X$ exists by smoothness. Its difference from its involute belongs to the torsor of lifts under the pullback of $T_{X/B}\otimes I$. If $d$ is the displacement of that lift by the involution, then the linearized involution sends $d$ to $-d$. Translating the lift by $d/2$ makes it fixed. This proves local infinitesimal lifting for $F$, and finite presentation gives smoothness. The image of $F\to B$ is therefore open (smoothness) and closed (properness). The complement is the free locus. The same local argument holds for complex spaces.
:::




The actual universal Enriques-cover VHS does have a boundary restriction, via the singular partial boundary of @thm:coble-equivariant-one-node-boundary: its meridional invariant extension restricts to the integral Coble VHS by @thm:coble-boundary-integral-vhs, also with the numerical label retained by @cor:coble-one-node-boundary-degree-two.


::: {.proposition #prop:coble-monodromy-is-the-marking-group title="The monodromy of a marking torsor and the different Coble groups"}
1. For a connected period locus $U$ on which an actual marked moduli space is isomorphic to $U$, the stack quotient $[U/G]$ has the marking torsor $U\to[U/G]$. The descended lattice system with faithful action of $G$ has image $G$ in its monodromy.
2. For the corrected ample invariant-polarized problem of @prop:coble-quotient-presentation(2), the locus is $D^+\setminus Z_T$ and the group is $\widetilde\Orth^+(T)$. The cover-retaining invariant-marked problem also has this monodromy image on the specified component by @cor:coble-invariant-marking-monodromy, without requiring its marked space to be the period locus.
3. The corresponding unmarked universal VHS has image $\Orth^+(T)$ and the numerical degree-two universal VHS has image $H$ by @thm:gamma-co-is-the-stack-monodromy. A monodromy image does not determine a marking groupoid: even for degree two the period map has nontrivial kernel on inertia.
4. The chosen families over $B$ and $\bar B$ are the families of @thm:gamma-co-is-stable. Their projective images are computed there, and the integral sign question for a chosen lift is separate. The deck automorphism of the cover-retaining stack induces $-\id_T$ on the local system; this is not a proof that a chosen effective parameter family has a loop with that transport.
:::

::: {.proof}
For (1), the quotient construction gives a representable covering torsor, even in the presence of stabilizers. Connectedness supplies paths from a point to every translate by $G$, hence surjectivity onto the deck group; the exact sequence is @thm:monodromy-exact-sequence. The equivariant lattice system is the local system classified by this representation. For (2), the ample complement is connected: locally finite complex hypersurfaces have real codimension two, and paths can be chosen avoiding them (as in @thm:gamma-co-is-the-stack-monodromy). The other claims use the actual fixed-chamber family loops of that theorem and the inertia computation of @thm:coble-chamber-stack-presentations.
:::

::: {.lemma #lem:every-ample-m-polarized-k3-is-a-coble-cover title="Reconstruction from an actual invariant ample class"}
Let $M=S_\Co$ be primitively embedded in the Picard lattice of a K3 surface $X$, and assume that $M_\RR$ contains an ample class of $X$.
1. $\sigma=\id_M\oplus(-\id_T)$ extends integrally and is induced by a unique automorphism.
2. It is nonsymplectic with invariant lattice of type $(11,11,1)$ and fixed locus a smooth rational curve.
3. Its quotient is a Coble surface and the actual K3 double cover is recovered. A ten-nodal plane presentation is an additional condition, not a consequence of this reconstruction.
:::

::: {.proof}
The integral extension follows from the 2-elementary discriminant gluing. It is a Hodge isometry and fixes the given ample class; strong Torelli realizes it uniquely. The fixed-locus assertion uses the type classification in @thm:coble-period-surjectivity, not the Euler characteristic alone, and that theorem gives the quotient. The relative construction is @rmk:marked-coble-covers-after-huybrechts. In particular the mere absence of roots in the anti-invariant algebraic lattice does not say that every algebraic root lies in $M$, and does not prescribe the chamber of an arbitrarily marked surface.
:::

The deck sign belongs to the monodromy of the cover stack. Its occurrence in the chosen effective plane-model family is the question @qst:gamma-co-sign-is-realised.

::: {.remark #rmk:gamma-co-orbifold-equality title="Invariant-marked and unmarked monodromy"}
The assertion $\Gamma_\Co=\widetilde\Orth^+(T_\Co)$ for the actual universal stack is false, by @thm:gamma-co-is-the-stack-monodromy. The stable positive group is realized on the invariant-marked problem with the component specified in @cor:coble-invariant-marking-monodromy. The effective chosen plane-model lift has its own sign question.
:::

::: {.remark #rmk:is-iota-a-loop title="The deck automorphism and loops of a parameter family"}
An automorphism of a stack object defines a based stack loop, and the covering involution has transport $-\id_T$. Passing to an effective coarse parameter space loses this arrow. On the nonzero-equation torsor the scalar loop produces the sign, whereas this does not imply the sign occurs for a chosen lift on $B$ (@thm:gamma-co-is-stable and @prop:sign-is-a-loop-of-the-labelled-base).
:::

::: {.remark #rmk:findings-ii-iii-and-the-isotropy title="Ample classes, period images and inertia"}
The ample-vector condition of @prop:quotient-stack-of-periods and @lem:every-ample-m-polarized-k3-is-a-coble-cover requires an ample class in the invariant lattice. The plane line class is only nef and big. The smooth and classical period loci are given in @lem:d2-degree-two-base; the inertia kernels for both the unmarked and the degree-two period morphisms are given in @thm:coble-chamber-stack-presentations.
:::

::: {.proposition #prop:d2a-family-is-pseudo-ample title="An invariant ample class on each actual D2a fibre; the plane line class is only nef and big"}
For the plane frame $j:M\hookrightarrow\Pic(X_b)$ of @lem:d2-local-system(2), the embedding is primitive, and the plane line class $e_0$ is nef and big, not ample. Nevertheless $j(M)$ contains an ample integral class on every fibre. The marked period alone does not determine the full Kähler chamber.
:::

::: {.proof}
Primitivity and the intersection matrix are @prop:coble-period-domain(1)--(2). The map $X_b\to S_b\to\PP^2$ is generically finite, so the pullback of the line is nef with square two, hence big; it pairs to zero with each of the ten exceptional pullback curves, so is not ample. Choose instead any ample line bundle on $S_b$, a projective surface. Its pullback under the finite double cover is ample, and lies in $j(M)$ by @lem:coble-invariant-lattice-in-families(1). In the connected labelled family, every invariant integral root remains algebraic; its effective sign is locally constant since a local invariant ample class has nonzero pairing with it. Thus the invariant ample classes all lie in the chamber determined by the chosen base fibre. This proves the invariant ample-vector condition, not the assertion that a prescribed very irrational vector of this chamber is ample on every special fibre. [@AE25, Definitions 4.1--4.2, Theorem 4.7, Corollary 4.8 and Remark 4.24] distinguish the corrected ample and quasipolarized moduli using such a vector from the Weyl-chamber definition of [@Dol96, Theorem 3.1]. The latter fibre formula is not available under the old chamber hypothesis. The mixed-root example of @thm:coble-chamber-stack-presentations(3) exhibits the failure in the Coble lattice.
:::

::: {.remark #rmk:where-the-sign-is-a-loop title="Deck inertia, equation loops, and the sign of the effective presentation"}
The deck transformation is an automorphism in the actual cover-retaining stack and acts as $-\id_T$. On the nonzero-equation base the scalar loop gives the same transport (@prop:sign-is-a-loop-of-the-labelled-base). These do not establish the sign for the specified resultant lift on the effective projective presentation: @lem:d2-vanishing-reflections distinguishes projective reflection transport from its integral lift, and @thm:gamma-co-is-stable(2)--(3) proves exactly the projective and cover-retaining images. The index on $B$ is one or two, as in @qst:gamma-co-sign-is-realised. The identity $-\id_T\in W(T_\Co)$ is a lattice statement and cannot be used to settle that index without first proving that the chosen integral representation contains those reflections.
:::

::: {.proposition #prop:the-coble-locus-in-the-period-domain title="The smooth Coble period locus"}
Let $\bD=\bD(T_\Co)^+$, let $\Delta(T_\Co)=\theset{\delta\in T_\Co:\delta^2=-2}$, and let
$$Z\definedas\bigcup_{\delta\in\Delta(T_\Co)}\qty(H_\delta\intersect\bD),\qquad H_\delta=\theset{\pi\in\bD:\delta\perp\pi}.$$
Then:

1. $Z$ is a closed analytic subset of $\bD$, locally finite: every compact $K\subset\bD$ meets $H_\delta$ for only finitely many $\delta\in\Delta(T_\Co)$.
2. For $\pi\in\bD\sm Z$ the marked surface (@def:flower-pot-degeneration) $X_\pi$ is a labelled Coble cover.
3. For $\pi\in Z$ the marked surface $X_\pi$ is *not* a Coble cover: the class $\delta$ is algebraic of type $(1,1)$ on $X_\pi$ and $\sigma=\id_M\oplus(-\id_{T_\Co})$ acts on it as $-1$, so $\sigma$ is not an automorphism.
4. The periods realized by Coble covers are exactly $\bD\sm Z$, an open connected subset. The D2a base $B$ removes a strictly larger arrangement (@rmk:two-arrangements-two-bases).
:::

::: {.proof}
1. *Local finiteness.* Let $K\subset\bD$ be compact. A period in $K$ is a positive $2$-plane, and the family of these is bounded; choose $\pi_0\in\bD$ and let $\beta$ be the positive definite form $\beta(x)=-(x,x)_{\pi_0^{\perp}}+(x,x)_{\pi_0}$ on $T_\Co\otimes\RR$. On the compact $K$ the forms $\beta_\pi$ obtained by replacing $\pi_0$ by $\pi$ are uniformly equivalent to $\beta$: there is $c>0$ with $c^{-1}\beta\le\beta_\pi\le c\beta$ for all $\pi\in K$. If $\delta\perp\pi$ then $\delta\in\pi^{\perp}$, so $\beta_\pi(\delta)=-|\delta|^2$ and the uniform equivalence gives $\beta(\delta)\le c\,\beta_\pi(\delta)=c\abs{\delta}^2$. Since $\Delta(T_\Co)$ is discrete in $T_\Co\otimes\RR$ and $\beta$ is positive definite, the set of $\delta$ with $\beta(\delta)$ bounded is finite. So only finitely many hyperplanes meet $K$, and $Z$ is closed and analytic.
2. This is @thm:coble-period-surjectivity: for $\pi\notin Z$ a marking with period $\pi$ exists for which $\sigma$ is induced by an involution, its fixed locus is one smooth rational curve, and the quotient is a Coble surface whose anti-bicanonical system is a single smooth curve, with $X$ as its double cover. The marking is one whose Kähler chamber meets $M\tensor\RR$ (@thm:coble-period-surjectivity(4)); a $(-2)$-class of $\pi^{\perp}$ need not lie in $M$, and the proof does not use that. Here *labelled* means that the surface carries the isometry $\restrictionof{\varphi^{-1}}{M}$ of $M$ onto its invariant lattice; the theorem does not show that the ten classes $e_1,\dots,e_{10}$ are the classes of exceptional curves of a plane model (@rmk:coble-period-surjectivity-sources).
3. If $\pi\in H_\delta$ then $\delta\in(\pi^{\perp}\intersect T_\Co)$ is of type $(1,1)$, hence algebraic on $X_\pi$; $\sigma$ acts on it as $-1$. An automorphism of a $\mathrm{K3}$ surface preserves the effective cone, but $\delta$ and $-\delta$ cannot both be effective for $\delta^2=-2$, so a $\sigma$ realising the isometry would send an effective class to an anti-effective one, which no automorphism does. So $\sigma$ is not an automorphism and $X_\pi$ is not a Coble cover.
4. is 2 and 3 together. Connectedness is the argument of @thm:gamma-co-is-full: $Z$ is a proper closed analytic subset, a ball minus a proper analytic subset is connected, and a path meeting $Z$ can be diverted inside such a ball.
:::

The arrangement is countable and locally finite, hence closed analytic. Its complement is therefore open. The arrangement $\calH_T$ in [@YZZ25, Theorem 3.4] is compared with $Z$ in @rmk:two-arrangements-two-bases.

::: {.theorem #thm:coble-period-surjectivity title="Every period off $Z$ is the period of a marked Coble cover"}
Fix a primitive embedding $M\oplus T_\Co\subset\lkt$ with $M=\generators{2}\oplus\generators{-2}^{\oplus10}$ and $T_\Co=M^{\perp\lkt}$ (@prop:coble-period-domain), and put
$$\sigma\definedas\id_M\oplus(-\id_{T_\Co})\in\Orth(\lkt),\qquad
\Omega\definedas\theset{[\omega]\in\PP(T_\Co\tensor\CC)\ :\ \omega^2=0,\ \omega\cdot\bar\omega>0},\qquad
Z_\Omega\definedas\bigcup_{\delta\in\Delta(T_\Co)}\qty(\delta^{\perp}\intersect\Omega),$$
with $\Delta(T_\Co)=\theset{\delta\in T_\Co:\delta^2=-2}$.

Let $\pi\in\Omega\sm Z_\Omega$. Then there are a $\mathrm{K3}$ surface $X$, a marking $\varphi\colon H^2(X,\ZZ)\iso\lkt$ with $\varphi_\CC\qty(H^{2,0}(X))=\pi$, and an involution $\iota$ of $X$ with $\iota^*=\varphi^{-1}\sigma\varphi$, such that:

1. $\iota$ is nonsymplectic, and $\Fix(\iota)$ is one smooth rational curve $R$.
2. $S\definedas X/\iota$ is a nonsingular projective rational surface. The quotient map $p\colon X\to S$ is the double cover branched along $C\definedas p(R)$, a smooth rational curve with $C^2=-4$, and $K_S^2=-1$.
3. $\abs{-K_S}=\emptyset$ and $\abs{-2K_S}=\theset{C}$. So $S$ is a Coble surface in the sense of [@DK13, §3] whose anti-bicanonical system is a single smooth curve, and $(S,\ p,\ \iota)$ is an object of $\mcM_\Co$ over a point (@def:coble-moduli-functor).

Moreover:

4. *(Which markings.)* Let $(X,\varphi)$ be any marked $\mathrm{K3}$ surface with period $\pi\in\Omega\sm Z_\Omega$, and let $\mathcal K_X$ be its Kähler cone. Then $\varphi^{-1}\sigma\varphi$ is induced by an automorphism of $X$ if and only if $\varphi(\mathcal K_X)\intersect\qty(M\tensor\RR)\neq\emptyset$. For every such $(X,\varphi)$ the conclusions 1--3 hold.
5. *(Necessity.)* If $(X,\iota)$ is a $\mathrm{K3}$ surface with an involution and $\varphi$ is a marking with $\iota^*=\varphi^{-1}\sigma\varphi$, then the period $\varphi_\CC\qty(H^{2,0}(X))$ lies in $\Omega\sm Z_\Omega$.

So the set of periods of marked Coble covers is exactly $\Omega\sm Z_\Omega$.
:::

::: {.proof}
*The involution of the lattice.* The group $\lkt/(M\oplus T_\Co)$ is a subgroup of $A_M\oplus A_{T_\Co}$, and both summands are $2$-elementary, so $\id_M\oplus(-\id_{T_\Co})$ acts on $A_M\oplus A_{T_\Co}$ as the identity and preserves $\lkt$. This is the involution of [@AN06, §2.3] and [@AE22, §2A].

*Step 1: a marked surface with period $\pi$ and a prescribed chamber.* The point $\pi$ lies in the period domain of $\lkt$, so by the surjectivity of the period map [@Huy16, Theorem 7.4.1] there is a marked $\mathrm{K3}$ surface $(X,\varphi_0)$ with period $\pi$. Put
$$N_\pi\definedas\pi^{\perp}\intersect\lkt,\qquad V_\pi\definedas\pi^{\perp}\intersect\qty(\lkt\tensor\RR),\qquad \Delta_\pi\definedas\theset{\delta\in N_\pi:\delta^2=-2}.$$
Then $\varphi_0(\operatorname{NS}(X))=N_\pi$ by the Lefschetz $(1,1)$-theorem [@AEH24, §2A], $\varphi_0\qty(H^{1,1}(X,\RR))=V_\pi$, and $V_\pi$ has signature $(1,19)$ [@AEH24, §2B]. The set of vectors of positive square in $V_\pi$ has two components $P_\pi$ and $-P_\pi$. A *chamber* is a connected component of $\qty(P_\pi\sqcup-P_\pi)\sm\bigcup_{\delta\in\Delta_\pi}\delta^{\perp}$ [@AEH24, §2B, (1)].

The image $\varphi_0(\mathcal K_X)$ is a chamber. Indeed, let $\mathcal C_X\subset H^{1,1}(X,\RR)$ be the positive cone. For a class $\delta\in\operatorname{NS}(X)$ with $\delta^2=-2$, one of $\pm\delta$ is effective by the Riemann--Roch theorem [@AN06, §2.3], so a Kähler class is nonzero on $\delta$; hence $\mathcal K_X$, which is connected, lies in one connected component $\mathcal C_0$ of $\mathcal C_X\sm\bigcup\delta^{\perp}$. For a smooth rational curve $E\subset X$ the class $[E]$ has square $-2$, so $\alpha\mapsto\alpha\cdot E$ has no zero on $\mathcal C_0$; it is positive on $\mathcal K_X\subseteq\mathcal C_0$, hence positive on $\mathcal C_0$. By the description of the Kähler cone [@Huy16, Theorem 8.5.2], $\mathcal C_0\subseteq\mathcal K_X$. So $\mathcal K_X=\mathcal C_0$.

Let $\mathcal C$ be any chamber. The Weyl group $W_X$, generated by the reflections in the classes of square $-2$ of $\operatorname{NS}(X)$, acts simply transitively on the set of chambers of $\mathcal C_X$ [@Huy16, Proposition 8.5.5], and $-\id$ exchanges $\mathcal C_X$ and $-\mathcal C_X$. So there are $w\in W_X$ and $\epsilon\in\theset{\pm1}$ with $\epsilon\,\varphi_0\qty(w(\mathcal K_X))=\mathcal C$. Put $\varphi\definedas\epsilon\,\varphi_0\circ w$. It is a marking of $X$ with $\varphi(\mathcal K_X)=\mathcal C$. Its period is $\pi$: each reflection of $W_X$ is the identity on $H^{2,0}(X)$ [@Huy16, §8.5.2], and $\epsilon$ acts trivially on $\PP(\lkt\tensor\CC)$.

*Step 2: a chamber that meets $M\tensor\RR$.* The space $M\tensor\RR$ lies in $V_\pi$, because $M\perp T_\Co$ and $\pi\in\PP(T_\Co\tensor\CC)$; it has signature $(1,10)$, so its set $P^M$ of vectors of positive square is open and nonempty in it. Let $\delta\in\Delta_\pi$. If $M\tensor\RR\subseteq\delta^{\perp}$, then $\delta\in M^{\perp\lkt}=T_\Co$, so $\delta\in\Delta(T_\Co)$ and $\delta\perp\pi$, that is $\pi\in Z_\Omega$, which is excluded. Hence $\delta^{\perp}\intersect\qty(M\tensor\RR)$ is a proper linear subspace of $M\tensor\RR$ for every $\delta\in\Delta_\pi$. The set $\Delta_\pi$ is countable, and a countable union of proper linear subspaces has empty interior. So there is $h\in P^M$ with $h\cdot\delta\neq0$ for all $\delta\in\Delta_\pi$, and $h$ lies in exactly one chamber $\mathcal C_h$.

This step uses only that no element of $\Delta_\pi$ lies in $T_\Co$. An element of $\Delta_\pi$ outside $M\cup T_\Co$ is allowed: its hyperplane meets $M\tensor\RR$ in a proper subspace and subdivides the chambers, and it does not obstruct the argument.

*Step 3: $\sigma$ is induced by an involution.* By step 1 take $\varphi$ with $\varphi(\mathcal K_X)=\mathcal C_h$, and put $\sigma_X\definedas\varphi^{-1}\sigma\varphi$. It is a Hodge isometry of $H^2(X,\ZZ)$, because $\sigma$ acts on $T_\Co\tensor\CC$ as $-1$ and so fixes the point $\pi$. The class $\kappa\definedas\varphi^{-1}(h)$ is a Kähler class, and $\sigma_X(\kappa)=\kappa$ because $h\in M\tensor\RR$. So $\sigma_X(\mathcal K_X)\intersect\mathcal K_X\neq\emptyset$, and by the global Torelli theorem [@Huy16, Theorem 7.5.3] there is a unique automorphism $\iota$ of $X$ with $\iota^*=\sigma_X$. Then $(\iota^2)^*=\id$, so $\iota^2=\id$ [@Huy16, Proposition 15.2.1], and $\iota\neq\id$. It acts on $H^{2,0}(X)$ as $-1$, so it is nonsymplectic.

*Step 4: the fixed locus.* The invariant lattice $H^2(X,\ZZ)^{\iota}=\varphi^{-1}(M)$ has rank $r=11$ and discriminant group $(\ZZ/2)^{11}$, so $a=11$. Since $(r,a)$ is neither $(10,8)$ nor $(10,10)$, the fixed locus is $C_g+E_1+\dots+E_k$, a disjoint union of a nonsingular curve of genus $g=(22-r-a)/2$ and $k=(r-a)/2$ nonsingular rational curves [@AN06, §2.3; @AE22, §2A, (1)]. Here $g=0$ and $k=0$: the fixed locus is one smooth rational curve $R$. This is 1.

*Step 5: the quotient.* The pair $\qty(S=X/\iota,\ C=p(R))$ is a right DPN pair [@AN06, §2.1]: $S$ is a nonsingular projective surface with $q(S)=0$, and $C\in\abs{-2K_S}$ is nonsingular [@AN06, Definition 2.1]; since $C\neq\emptyset$, $S$ is rational [@AN06, §2.1]; and $p$ is a double cover branched along $C$, given by a line bundle $L^{-1}$ on $S$ with $L^{-2}\cong\OO_S(C)$ and $p^*L^{-1}\sim R$ [@AN06, §2.1]. The Picard group of a rational surface has no torsion, so $L^{-1}=-K_S$: $p$ is the double cover branched along $C$ defined by $-K_S$, and $p^*(-K_S)\sim R$. The map $p$ restricts to an isomorphism $R\to C$, so $C$ is a smooth rational curve. From $p^*C=2R$, $(p^*C)^2=2C^2$ and $R^2=-2$ one gets $C^2=-4$, and $C\sim-2K_S$ gives $K_S^2=-1$. This is 2.

*Step 6: the anti-canonical systems.* Pullback of sections is an injection $H^0\qty(S,\OO_S(C))\injects H^0\qty(X,\OO_X(2R))$. Let $D\in\abs{2R}$. Then $D\cdot R=-4<0$, so $R$ is a component of $D$; and $(D-R)\cdot R=-2<0$, so $R$ is a component of $D-R$; then $D-2R$ is effective and linearly equivalent to $0$, so $D=2R$. Hence $h^0\qty(X,\OO_X(2R))=1$, so $h^0\qty(S,\OO_S(-2K_S))=1$ and $\abs{-2K_S}=\theset{C}$. If $D'\in\abs{-K_S}$, then $2D'\in\abs{-2K_S}$, so $2D'=C$; this is impossible because $C$ is reduced. Hence $\abs{-K_S}=\emptyset$. So $S$ is a nonsingular projective rational surface with $\abs{-K_S}=\emptyset$ and $\abs{-2K_S}\neq\emptyset$, which is the definition of a Coble surface [@DK13, §3], and $\abs{-2K_S}$ is the single smooth curve $C$. The triple $(S,p,\iota)$ meets the three clauses of @def:coble-moduli-functor over a point: $p$ is the double cover branched along $C$ defined by $-K_S$, and $\iota$ is its covering involution. This is 3.

*Proof of 4.* If $\varphi(\mathcal K_X)$ contains a point $h\in M\tensor\RR$, then step 3 applies to this $\varphi$ and gives $\iota$; steps 4--6 use only $\iota^*=\varphi^{-1}\sigma\varphi$. Conversely, let $\varphi^{-1}\sigma\varphi=\iota^*$ for an automorphism $\iota$, and let $\kappa\in\mathcal K_X$. An automorphism preserves the Kähler cone, which is convex, so $\kappa+\iota^*\kappa\in\mathcal K_X$; this class is $\iota^*$-invariant, so $\varphi(\kappa+\iota^*\kappa)$ is $\sigma$-invariant and lies in $M\tensor\RR$.

*Proof of 5.* Let $\delta\in\Delta(T_\Co)$ be orthogonal to the period. Then $\varphi^{-1}(\delta)\in\operatorname{NS}(X)$ has square $-2$, so one of $\pm\varphi^{-1}(\delta)$ is effective, and $\iota^*$ maps it to its negative. An automorphism maps effective classes to effective classes, and a nonzero class and its negative are not both effective, because a Kähler class is positive on every effective class. So no such $\delta$ exists [@AN06, §2.3].
:::

So $\Omega$ is the set $\Omega_{T_\Co}$ of @def:type-iv-period-domain, with both components, and the $Z$ of @prop:the-coble-locus-in-the-period-domain is $Z_\Omega\intersect\bD(T_\Co)^+$.


::: {.remark #rmk:coble-period-surjectivity-sources title="Sources for period surjectivity"}
For a finite-order isometry $\rho$ of $\lkt$, [@AEH24, Lemma 2.6] identifies a $\rho$-marking by the conditions $x\in\mathbb D_\rho\sm\Delta_\rho$ and existence of an ample class in the invariant lattice. Its proof constructs, at each such period, a chamber meeting that lattice. For $\rho=\sigma$, these are $\Omega$ and $Z_\Omega$; [@AN06, §2.3] gives the same involution-lifting criterion when the orthogonal complement of the invariant lattice in the Picard lattice contains no $(-2)$-class. The proof above gives this construction from the stated results of [@Huy16]. The fixed locus and rational quotient for $(r,a,\delta)=(11,11,1)$ are given in [@AN06, §§2.1, 2.3] and [@AE22, §2A].

The classical moduli space is an open subset of $\mathcal D(N)/\Orth(N)$ by [@DK13, Proposition 3.2]; that paper restricts to blow-ups of ten distinct nodes and does not identify the open subset. Every surface here admits a plane model with ten double-point centres (@thm:coble-smooth-antibicanonical-is-a-plane-blowup), which are ten distinct nodes precisely on the classical open dense substack (@thm:coble-classical-substack-is-open-dense-and-proper).

The fibre of the full marked period map consists of the Kähler chambers meeting $M_\RR$ and need not be a point. The chamber statement is the corrected one of [@AEH24, Lemma 2.6]; [@AEH24, Remark 2.10] identifies the defect in [@Dol96, Theorem 3.1].
:::

::: {.remark #rmk:two-arrangements-two-bases title="The smooth-cover and plane-model arrangements"}


$Z$ is the union of the hyperplanes of the $(-2)$-vectors of $T_\Co$ (@prop:the-coble-locus-in-the-period-domain). Its complement is the set of periods realised by some Coble cover, because the criterion for the marking's involution to be an automorphism is that no $(-2)$-class of $T_\Co$ become algebraic.
The D2a arrangement $\calH_T$ is strictly larger. Its components arise from the classes $\gamma$ with $\gamma^2\in\set{0,-4,-6,-8}$ in @lem:d2-arrangement-classes, and a family member degenerates along these divisors (@lem:d2-vanishing-reflections(2)). The base $B$ is the labelled moduli space of @lem:d2a-family-is-yzz, with classifying map of @lem:d2a-period-map. Its arrangement is defined by that family.

Thus the D2a family gives a proper open locus among smooth Coble covers: it removes $\calH_T$, whereas smooth covers have periods in $\bD\sm Z$.

For a compact set of positive period planes, the negative forms on their orthogonal complements have a uniform positive lower bound relative to a fixed Euclidean norm. A vector $\delta$ with $\delta^2=-2$ orthogonal to one of these planes therefore has uniformly bounded Euclidean norm. Only finitely many integral vectors satisfy that bound, proving local finiteness of $Z$, as in @prop:the-coble-locus-in-the-period-domain.
:::

*The index of the labelled presentation.* The specified effective family has index one or two in $\widetilde\Orth^+(T_\Co)$ by @thm:gamma-co-is-stable(2); the sign question @qst:gamma-co-sign-is-realised remains. This is distinct from the invariant-marked image and the full unmarked image computed in @cor:coble-invariant-marking-monodromy and @thm:gamma-co-is-the-stack-monodromy.

::: {.remark #rmk:the-two-steps-and-where-they-fail title="Marking torsors and period morphisms"}
The surjectivity step is @thm:coble-period-surjectivity: each period outside the anti-invariant root arrangement is realized by a full marked cover with an invariant ample chamber. The classical ten-distinct-node locus is a further open condition (@thm:coble-classical-substack-is-open-dense-and-proper); a plane model with the eleven specified classes is not part of the unmarked moduli object.

A period map that is bijective on isomorphism classes need not be an equivalence of stacks. In particular the unmarked stack has infinite inertia at unnodal objects, and even the degree-two stack has an inertia kernel for its map to the arithmetic quotient (@thm:coble-chamber-stack-presentations). The marking torsor used to compute monodromy is the sheaf of full cohomology markings of the actual families, not the period domain. The Picard-general marked paths in @thm:gamma-co-is-the-stack-monodromy realize all of the ambient restriction image. The precise covering defined by the anti-invariant local system is @thm:coble-vhs-marking-cover. The separate problem of integral transport for the chosen effective plane-presentation family is @qst:gamma-co-sign-is-realised.
:::

::: {.remark #rmk:which-coble-surfaces-have-a-plane-model title="Coble surfaces and plane models"}
Every object of @def:coble-moduli-functor is a blow-up of $\PP^2$ at ten double points of an irreducible rational sextic (@thm:coble-smooth-antibicanonical-is-a-plane-blowup).



- In the traditional definition [@DZ99, Introduction], a Coble surface is a nonsingular projective rational surface $S$ with $|-K_S|=\varnothing$ and $|-2K_S|\ne\varnothing$.
- The intrinsic surface functor $\mathcal C$ of @def:coble-surface-family restricts to a unique smooth connected anti-bicanonical member and imposes its relative base-change condition in families. The cover functor $\mathcal K$ of @def:coble-moduli-functor adds an actual double cover and its involution.
- The classical locus further requires a plane presentation with ten distinct ordinary nodes. @def:coble-family-unpolarized owns the D2a presentation families on that locus, not the traditional definition. Choosing a plane model or an ordering of its nodes is additional data.

Both restrictions are strict. [@DZ99, Proposition 4.8] supplies traditional Coble surfaces with $h^0(-2K_S)\ge7$; [@DZ99, Theorem 4.7] proves that they admit no birational morphism to $\PP^2$. They are outside $\mathcal C$, whose geometric fibres have $h^0(-2K_S)=1$. The non-classical objects of $\mathcal C$ are exhibited in @thm:coble-classical-substack-is-open-dense-and-proper.

The elliptic/rational distinction of [@DZ99, §2.1 and Definition 2.9] uses the mobile part of $|-2K_S+2E|$ for a specified $(-1)$-curve $E$, or equivalently the anti-bicanonical system after contracting $E$. It is not a distinction using only the mobile part of $|-2K_S|$. The same surface may have different types for different $E$. Separately, [@DZ99, Example 6.10] gives a minimal Coble surface of Halphen type with infinitely many automorphism orbits of $(-1)$-curves.



*The log Enriques comparison.* By @thm:coble-log-enriques-resolution, with [@DZ99, Proposition 6.4], negative definiteness of the entire reduced anti-bicanonical boundary is equivalent to its path shape and to contraction to a rational log Enriques surface of exact global index two, with $2K\sim0$. The additional crepant ADE configurations are distinct from this boundary; the terminal specialization contracts its whole boundary to $1/4(1,1)$ points. The statement imposes neither one connected component nor exactly two intervening curves. For the surfaces of $\mathcal C$, the divisor is one smooth $(-4)$-curve, so contracting that curve gives the single-$\tfrac14(1,1)$ boundary surface constructed in @thm:coble-equivariant-one-node-boundary. This identifies a contraction, not a plane presentation. The latter is proved in @thm:coble-smooth-antibicanonical-is-a-plane-blowup, using [@DZ99, Theorem 4.3] after establishing elliptic type with respect to a $(-1)$-curve. Its ten double-point centres need not be distinct nodes (@ex:coble-sextics-with-an-a15-point).

:::

::: {.lemma #lem:every-object-of-the-functor-is-labellable title="Every object of the functor carries a marking of $M$, and $\iota$ preserves it"}
Let $(S,X\xrightarrow{\pi}S,\iota)$ be an object of @def:coble-moduli-functor; by definition its unique anti-bicanonical curve is smooth and connected. Then its invariant lattice $H^2(X,\ZZ)^\iota$ is isometric to $M=S_\Co=\generators{2}\oplus\generators{-2}^{\oplus10}$. Each invariant marking $\psi\colon M\iso H^2(X,\ZZ)^\iota$ is fixed by $\iota$. Such a marking does not specify a plane model. For a disconnected smooth branch divisor with $n$ components the rank would instead be $10+n$ by the fixed-locus formula, so the connectedness hypothesis in the defining functor is essential.
:::

::: {.proof}
The fixed locus of $\iota$ is the ramification curve on $X$, which maps isomorphically to the smooth rational branch curve $C\subset S$, so $\chi(\Fix\iota)=2$; the Lefschetz count $\chi(\Fix\iota)=2\rank H^2(X,\ZZ)^{\iota}-20$ gives rank $11$. The invariant lattice of a nonsymplectic involution is even and $2$-elementary, of signature $(1,10)$ here, and its discriminant form is that of the $(-1)$-eigenspace with the sign reversed; by Nikulin's classification of $2$-elementary lattices [@Nik80, Thm. 3.6.2] the invariants $(\delta;t_+,t_-,a)=(1;1,10,11)$ determine it, and the lattice with those invariants is $\generators{2}\oplus\generators{-2}^{\oplus10}=M$ (@prop:coble-invariant-lattice, @prop:coble-period-domain(1)). A marking is an isometry onto that lattice, and it exists because the two lattices are isometric. Finally $\iota$ acts as $+\id$ on its own invariant lattice, so it preserves every marking of it.
:::

::: {.theorem #thm:gamma-co-labelled-equality title="The invariant-marked monodromy on the Picard-general locus"}
Take the component of the invariant-marked stack containing the base object of @cor:coble-invariant-marking-monodromy. The same stable positive group $\widetilde\Orth^+(T_\Co)$ is realized by loops through Picard-general objects, also when the periods are required to have projective stabilizer trivial in $\Orth^+(T_\Co)$. The arithmetic period stack on that latter locus has inertia $\{\pm\id_T\}$.
:::

::: {.proof}
In the fixed-chamber construction of @thm:gamma-co-is-the-stack-monodromy, omit in addition the countably many fixed loci of the nonscalar elements of $\Orth^+(T_\Co)$ on projective periods. Each is proper analytic, since the irreducible period quadric spans $T_\CC$ and cannot be contained in the finite union of proper eigenspaces of a nonscalar linear map. The complement of these and the Picard-jump hyperplanes remains path connected by the two-segment measure-zero argument in that theorem. It is invariant under the orthogonal group. For any stable positive isometry use the lift acting as the identity on $M$; it preserves the selected chamber and hence gives the required endpoint marking change and loop. The upper inclusion follows from unimodular gluing and period orientation. At a Picard-general object an automorphism fixing $M$ and fixing the projective period has action $\pm\id_T$ on $T$, and both actions are realized (identity and deck). Since the full cohomology action is faithful, these are the only such automorphisms. The path-connected locus used here need not be open. The mixed-root counterexample in @thm:coble-chamber-stack-presentations(3) shows why invariant chamber data alone do not suffice for such an identification.
:::

::: {.proposition #prop:the-generic-locus-sees-the-whole-group title="Removing a positive-codimension analytic subset preserves surjectivity on stack fundamental groups"}
Let $\mathcal X$ be a connected analytic stack with an étale presentation by a smooth analytic manifold $N$, with locally biholomorphic source and target maps on its arrow space. Let $\mathcal V\subseteq\mathcal X$ be open and suppose that the complement in $N$ of its inverse image is a proper closed analytic subset of positive codimension on each component. For a basepoint in $\mathcal V$, $\pi_1(\mathcal V)\to\pi_1(\mathcal X)$ is surjective.
:::

::: {.proof}
Use the groupoid path description @lem:g-paths-exhaust-the-fundamental-groupoid. Represent a loop by finitely many paths in $N$ and arrows at the junctions; choose small coordinate neighborhoods of the path endpoints and local bisections through the arrows. Move each intermediate junction off the closed analytic subset, using the corresponding bisection to move its partner. This is possible because the inverse image of the open substack is saturated and dense in every such coordinate neighborhood. Keep the basepoint fixed. Subdivide the original paths into finitely many coordinate balls, move the subdivision points into the same dense open set, and join the moved points within the complements in those balls. These complements are path connected by the real-codimension-two argument of @thm:gamma-co-is-the-stack-monodromy. The original and replaced paths with the short endpoint motions are homotopic in the coordinate balls, which are contractible; the bisections give the compatible arrow motions at their ends. Concatenation gives a stack homotopy rel basepoint. The resulting loop lies entirely in $\mathcal V$, as required. Pullback of a local system along the inclusion therefore has the same monodromy image as the original.
:::

::: {.lemma #lem:the-special-isotropy-locus-is-proper title="The special projective period stabilizer locus is proper closed analytic"}
For $G=\Orth^+(T_\Co)$ or its stable positive subgroup acting on $D^+$, the locus
$$
Z_{\mathrm{sp}}=\bigcup_{g\in G\setminus\{\pm\id\}}\operatorname{Fix}(g)
$$
of periods whose stabilizer exceeds the scalar sign is a proper closed analytic subset of positive codimension.
:::

::: {.proof}
The fixed locus of each nonscalar element is proper analytic: the irreducible period quadric spans $T_\CC$, and cannot be contained in a finite union of proper eigenspaces. The integral orthogonal group acts properly discontinuously, since the domain is the homogeneous space of oriented positive two-planes with compact stabilizers; compact subsets meet only finitely many fixed loci. The union is locally finite, hence closed analytic and proper. This statement concerns the arithmetic stabilizer, not the automorphism group of an actual cover. The latter is determined by strong Torelli with its Kähler chamber and can have a kernel on $T$ (@thm:coble-chamber-stack-presentations).
:::

::: {.theorem #thm:gamma-co-is-the-stack-monodromy title="Universal monodromy of the K3 cover stacks"}

Let $\mathcal K^{\mathrm{an}}=\mcM_\Co$ be the K3 cover stack of @def:coble-moduli-functor and $\mathcal K_2^{\mathrm{an},\mathrm{cl}}=\mcM_{\Co,2}$ its classical degree-two version of @def:coble-family-degree-two. The latter retains a relative Picard section $h$ and its pullback $\tilde h$, equivalently the cohomology section by @prop:coble-relative-picard-cohomology(1). Use the universal anti-invariant integral local system $\bT$ and its geometric monodromy groups of @def:gamma-co-groups. Then, in compatible markings,
$$
\Gamma_\Co=\Orth^+(T_\Co),\qquad
\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co).
$$
The first equality also holds on the classical open substack. The chosen plane-model presentation has its smaller monodromy group described in @thm:gamma-co-is-stable.
:::

::: {.proof}

*Marked families.* Put $M=S_\Co$, $T=T_\Co$, and fix the involution $\rho=\id_M\oplus(-\id_T)$ of the unimodular K3 lattice $\Lambda$. Its two eigensublattices are primitive; the notation denotes the extension to $\Lambda$ through their discriminant gluing. By [@AEH24, Definition 2.2 and Lemmas 2.7--2.8, manuscript pp. 4--6] and [@AE25, Theorem 3.11], the fine analytic space $M_\rho$ represents marked K3 families with an actual automorphism over the base, its period map is locally an analytic isomorphism, and over a period $x$ its points correspond to the Kähler chambers meeting the invariant lattice. Here $\rho$ has order two, $M$ has signature $(1,10)$ and $T$ has signature $(2,9)$, so the relevant domain is the type IV domain with the anti-invariant root arrangement removed. The fibrewise quotient is the Coble surface by @thm:coble-period-surjectivity(1)--(4); its relative quotient, multiplication and deck involution over small analytic charts are constructed in @rmk:marked-coble-covers-after-huybrechts.

On a classical fibre the pullback identifies $\Pic(S)(2)$ integrally with $M$, by @lem:coble-invariant-lattice-in-families(1). On any sufficiently small marked chart about a classical object this identification persists: pullback is a morphism of the two integral cohomology local systems, constant in local frames, and is an isomorphism at the central fibre. For a general Coble fibre the same integral assertion follows from injectivity, equality of ranks and equality of the absolute determinants, since $\Pic(S)$ is the unimodular rank-eleven lattice of a rational surface with $K_S^2=-1$ and $M$ has determinant of absolute value $2^{11}$.

The local family of quotients is projective after shrinking about a fibre: an ample class of the rational central surface extends to a line bundle on the family. Indeed the higher structure-sheaf cohomology of each rational surface vanishes, and proper smooth base change for coherent cohomology, followed by Leray over a small contractible Stein chart, gives $H^2(S_{\rm chart},\mathcal O)=0$. The exponential sequence and the differentiable local trivialization lift the integral class to a line bundle. Relative ampleness is open and gives a local projective morphism. Thus the marked charts are allowed even for the projective-family definition of D2a. Over such a chart the branch half-line bundle is locally the anticanonical one, as in @rmk:marked-coble-covers-after-huybrechts. The resulting objects belong to the stackification of this local anticanonical-cover problem.

**A path-connected locus with fixed chamber.** Write $D^+$ for one period component and put
$$
U=\{x\in D^+:\Lambda\cap x^\perp=M\}.
$$
Its complement is a countable union of proper complex analytic hyperplanes intersected with $D^+$. Indeed for a lattice vector outside the primitive $M$, the rational projection to $T$ is nonzero, and the type IV domain spans $T_\CC$. Each such intersection has real codimension at least two. The complement is dense and path connected, even though it need not be open. For the path assertion, in a convex real coordinate ball in the complex manifold, each proper analytic subset is a countable union of smooth strata of dimension at most $2\dim_\CC D^+-2$. For a fixed endpoint outside those subsets, the possible second endpoints of a segment passing through one stratum lie in the radial cone over that stratum, of measure zero: it is covered by countably many images of locally Lipschitz parametrizations with at most $2\dim_\CC D^+-1$ real parameters. Thus two points outside the subsets in the ball can be joined by two segments through an intermediate point outside the two countable unions of bad cones. Chains of overlapping balls in the connected domain give the assertion globally, with intermediate points chosen in the dense complement.

Choose a chamber $C$ of the positive cone of $M_\RR$ cut by its roots of square $-2$, and choose an integral ample-side vector $a$ in its interior. At every $x\in U$, all algebraic roots belong to $M$. The Kähler chamber of the full real $(1,1)$ space containing $a$ is determined by the positive component and the signs on these roots. It intersects $M_\RR$ in $C$. The chamber description in [@AEH24, §2B, Lemma 2.7] gives precisely one marked point over $x$ with this chamber, and its involution is $\rho$ because $a$ is invariant. Write $s_C(x)$ for that point. This section over $U$ is continuous: at any of its points take a local fine-moduli chart on which the period map is an isomorphism and the fixed class $a$ stays ample. Such a chart exists by the local extension of the corresponding ample quotient class just proved, and openness of ampleness. Restricted to $U$, its inverse period map is $s_C$ by chamber uniqueness. All fibres over $U$ are classical by @thm:coble-classical-substack-is-open-dense-and-proper(1), since their anti-invariant Picard lattice vanishes. Its assertion (2) lets us shrink the local charts to actual classical objects.

**Realizing the unpolarized group.** Let $g\in\Orth^+(T)$. The discriminant gluing of $\Lambda$ identifies $A_M$ with $A_T$ by an anti-isometry. The reduction $\Orth(M)\to\Orth(q_M)$ is onto by [Nikulin, *Integral symmetric bilinear forms and some of their applications*, Theorem 3.6.3, printed p. 144](https://www.mathnet.ru/eng/im1677) ([@Nik80], @thm:two-elementary-surjectivity): $M$ is indefinite, even, and 2-elementary. Choose a compatible isometry of $M$, and extend it with $g$ through the gluing, obtaining $\gamma\in\Orth(\Lambda)$ commuting with $\rho$. We can make $\gamma C=C$ without changing $g$: negation on $M$ acts trivially on its exponent-two discriminant group, and each reflection in a root $r\in M$ of square $-2$ acts trivially there since $s_r(z)-z=(z,r)r$ for $z\in M^\vee$. Both operations extend with identity on $T$. After choosing the positive component, the root Weyl group acts transitively on its chambers, by the chamber description of [@AEH24, §2B]; hence these operations carry the image chamber back to $C$.

Fix a base object with period $x\in U$ and marking in the chamber $C$. A path in $U$ from $x$ to $gx$ lifts by $s_C$ to a path of genuine marked objects. The endpoint is the starting object with marking composed with $\gamma$: their periods and full Kähler chamber agree, since at both endpoints the only algebraic roots lie in $M$. The strong Torelli theorem [@AE25, Theorem 3.4 and Corollary 3.13] identifies these marked objects uniquely. The identification commutes with the involutions because both markings intertwine the same $\rho$ and the cohomology representation of automorphisms is faithful. In particular it identifies the quotient surfaces and their ramification curves. Forgetting the marking and using that endpoint isomorphism produces a loop of the actual moduli stack. Concretely, the path is covered by local analytic families and their marking-compatible comparison isomorphisms; the comparison at the endpoints is the isomorphism of the Coble covers induced by the marked K3 identification. The universal cohomology local system is trivial in the transported marking along the path, so its anti-invariant transport around this loop is $g$ or $g^{-1}$ according to the endpoint convention. Since $g$ was arbitrary, the image contains $\Orth^+(T)$. The opposite inclusion follows from continuity of the oriented real Hodge two-plane along any loop. The construction takes place in the classical substack, and therefore also gives the lower inclusion for the wider stack. Any special object can be joined to a Picard-general object in a local marked chart; the above chamber transitivity after forgetting the marking joins the general objects. This gives the same conclusion at any base object, up to conjugating by transport.

*The degree-two class.* Take a Picard-general classical object and a nef degree-two class on its quotient, for instance the sum of two of the half-fibre classes of @lem:d2b-family-over-the-labelled-base(1)--(2). These exist on the ten-nodal sextic blow-up. Let $\alpha$ denote its ramification root, so that $\alpha^2=-2$ and $\alpha=-\pi^*K_S$, and let $h_M=\pi^*h$ be the pullback of the numerical polarization, of square $4$. Under the identification of $\Pic(S)(2)$ with $M$, $\alpha^\perp$ is $E_{10}(2)$. The orthogonal splitting by the canonical class follows from $K_S^2=-1$ and unimodularity; its orthogonal complement before scaling is even by the characteristic property of the canonical class. Every square-two vector of the even unimodular lattice $E_{10}$ is primitive, and all such vectors form one orthogonal-group orbit by [Cossec--Dolgachev--Liedtke, *Enriques Surfaces I*, April 19, 2024, Corollary 1.5.4, equation (1.5.6), pp. 241--242](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf). Thus we may use the standard marking $M=\langle\alpha\rangle\perp U(2)\perp E_8(2)$, with $h_M=e+f$ for the standard hyperbolic basis. This normalization is of lattice classes, not a claim that a chosen geometric half-pencil decomposition stays nef everywhere. A change of marking on $M$ extends through the gluing using the corresponding surjectivity on $T$.

Now $h_M^\perp\cap M=\langle\alpha\rangle\perp\langle e-f\rangle\perp E_8(2)$, where the three summands have minimum absolute negative norms $2,4,4$. The only roots in this perpendicular are $\pm\alpha$. In the positive cone component containing $h_M$, there is exactly one chamber with $h_M$ in its closure and $\alpha$ on the effective side, that is, with $(a,\alpha)>0$ in its interior. To see uniqueness, the root hyperplanes in the hyperbolic cone are locally finite: on a compact neighborhood of a positive vector, a root perpendicular to any vector of the neighborhood lies in a negative definite orthogonal space, with a uniform bound on its Euclidean length since its square is $-2$. Only finitely many integral roots satisfy this bound. Near $h_M$ only $\alpha^\perp$ passes through $h_M$. All other root signs of a chamber with $h_M$ in its closure are prescribed by the nonzero pairings with $h_M$. Thus the chosen actual polarized base object determines this chamber $C$.

*The polarized restriction image.* Use the K3 model
$$
\Lambda=U_0\perp (U_1\perp E_8^{(1)})\perp(U_2\perp E_8^{(2)}),\quad
M=\ZZ(e_0-f_0)\perp\Delta(E_{10}),\quad
T=\ZZ(e_0+f_0)\perp\Delta^-(E_{10}),
$$
where $e_0,f_0$ is the basis of $U_0$, $E_{10}=U\perp E_8$, and the two diagonal maps are $v\mapsto(v,v)$ and $v\mapsto(v,-v)$ in the last two copies of $E_{10}$. These are primitive orthogonal sublattices: in the last two copies each diagonal quotient is free, and each indicated vector in $U_0$ is primitive. Their forms are respectively $\langle-2\rangle\perp E_{10}(2)$ and $\langle2\rangle\perp E_{10}(2)$. The full overlattice is obtained by adjoining the half-sums of $e_0-f_0,e_0+f_0$ and of corresponding diagonal and anti-diagonal vectors. These half-sums are precisely $e_0$ and $(v,0)$; together with the direct sum they recover the other basis vectors as well. Thus the discriminant anti-isometry sends $[\alpha/2]$ to $[(e_0+f_0)/2]$ and sends each class of $v/2$ in the diagonal to the corresponding class in the anti-diagonal, in both the $U(2)$ and $E_8(2)$ blocks. The half-sum glue has the required negative sign on the discriminant form: on the first factor the two values are $-1/2,1/2$, and on the even $E_{10}(2)$ the values are integral modulo $2$. Choose the isometry of $M$ sending the actual ramification and normalized polarization to $\alpha=e_0-f_0$ and $h_M=\Delta(e+f)$. The actual orthogonal complement is isometric to the displayed $T$ by the two-elementary classification, with signature $(2,9)$, length $11$ and nonintegral discriminant form. Adjust any isometry of that complement by a lift of the discrepancy of the two discriminant anti-isometries, using Nikulin Theorem 3.6.3 for $T$. The resulting pair of isometries respects the unimodular gluing and therefore identifies the actual K3 lattice and labels with this model (Nikulin Proposition 1.6.1, @thm:automorphism-lifting-criterion).

Inside $M$, a stabilizer of the two labels fixes $\alpha$ and acts on $E_{10}(2)=\alpha^\perp\cap M$. The orthogonal complement of $h_M$ there is $\ZZ(e-f)\perp E_8(2)$. The vectors of square $-4$ in this complement, with the form divided by $2$, are the roots of the orthogonal root system $A_1\perp E_8$. Its connected root components have different ranks, so every isometry of the complement preserves the $E_8(2)$ factor (the roots generate that factor integrally). Consequently an isometry fixing $h_M$ preserves the orthogonal $U(2)$ summand and the polarization there. In the hyperbolic basis the only isometries fixing $e+f$ are the identity and the exchange of $e,f$: the primitive isotropic generators are precisely $\pm e,\pm f$ and fixing their sum excludes the negative signs. The $E_8(2)$ factor is independent and can be acted on by all of $\Orth(E_8(2))$. Conversely these block actions fix both labels. The exchange induces the nonidentity member of $\Orth(q_{U(2)})$; the reduction of the Weyl group of $E_8$ surjects onto $\Orth(q_{E_8(2)})$ by @lem:weyl-E8-mod-two. Hence the discriminant image of the stabilizer of the two labels is exactly the block group $P_M$. The explicit anti-isometry just computed transports $P_M$ onto the group $P$ of @prop:gamma-co-images(3), with the displayed $T$ marking. The unimodular extension criterion says that a pair extends if and only if its two discriminant actions agree under this anti-isometry, so the image of the ambient two-label stabilizer is exactly $\bar\rho^{-1}(P)=R_{\gent}$. The restriction to the positive component is $H=R_{\gent}\cap\Orth^+(T)$.

In particular every $g\in H$ lifts to an ambient isometry preserving $M,\alpha,h_M$. Its restriction to $M$ preserves the unique chamber $C$ described above.

The ramification class remains $\alpha$ along the section $s_C$ over $U$: it is locally constant in marked families, and $U$ is path connected. The vector $h_M$ remains a nef class on every general fibre of this section. Use a small fine-moduli chart about one such point, with $a$ ample. For every period in a compact small neighborhood and every vector of the compact segment from $a$ to $h_M$, the orthogonal complement of the real period two-plane and that positive vector is negative definite. The positive three-planes vary in a compact family, so negative definiteness gives a uniform Euclidean length bound for square-minus-two integral vectors perpendicular to any one of them. There are finitely many such roots. Shrink the chart to avoid the hyperplanes of those not algebraic at its central point. At the central point all remaining roots have the signs determined by $a$ and $h_M$ in the chamber closure. No remaining root wall intersects the interior of the segment. Hence the open segment remains in the ample chamber on nearby fibres, and $h_M$ is nef. It is the pullback of an integral class on the quotient, perpendicular to $K_S$ and of square two there. Nefness descends through the finite cover by the projection formula on curves. This proves that the path in $s_C(U)$ is covered by D2b charts carrying the constant numerical polarization.

Consequently the same endpoint construction for every $g\in H$ is now a loop in the actual polarized stack: the re-marking fixes $h_M$, and the endpoint isomorphism respects the numerical polarization. Its transport is $g$ up to the inverse convention. Conversely any polarized stack loop preserves $M$, the ramification class and $h_M$. The restriction of such an ambient isometry is in $R_{\gent}$ by the two-label ambient-image calculation above, and preserves the period component. Thus its image lies in $H$.

A special polarized object in the given classical moduli problem can be joined to a Picard-general polarized one. Use the same local marked chart argument with its own ample invariant class $a$ and its actual nef positive class $h_M$. The compact segment bound still applies; roots algebraic centrally and vanishing at $h_M$ can meet the endpoint, not the open segment. All other potentially obstructing roots are avoided by shrinking, exactly as above. The classical locus is open, so the deformation to a general period stays in the original family. Normalize the resulting degree-two class by the norm-two orbit theorem and the ramification label; its general chamber is the unique one on the effective ramification side. Hence every such basepoint is connected after forgetting the marking to the general basepoint used above.


:::

Together with @thm:gamma-co-sextic-group(3), this establishes the strict containments of the two presentation monodromy groups in the universal monodromy group.


::: {.corollary #cor:coble-invariant-marking-monodromy title="The stable group is the monodromy of the invariant-marked stack"}

Fix the actual invariant lattice $M_0$ with an ample-side chamber $C_0$ and ramification label $\alpha_0$ taken from a Picard-general cover, and let the invariant-marked stack consist of the cover-retaining objects together with an isometry of their invariant integral cohomology local system to the constant $M_0$. At the component of the indicated basepoint its anti-invariant monodromy image is precisely $\widetilde\Orth^+(T_\Co)$. This holds on the classical locus of that component too. The analogous assertion holds if the degree-two numerical class is retained, with the basepoint carrying the corresponding nef class.
:::

::: {.proof}
A loop in the invariant-marked stack acts identically on $M_0$, so its discriminant action on $T_\Co$ is trivial by the unimodular gluing criterion. The oriented period component is preserved. Conversely let $g\in\widetilde\Orth^+(T_\Co)$. The pair $(\id_{M_0},g)$ respects the glue and extends integrally to the K3 lattice. The path from a general period $x$ to $gx$ in the fixed-chamber section of @thm:gamma-co-is-the-stack-monodromy uses actual families over analytic charts. Its invariant marking is constant and the endpoint re-marking is the identity on $M_0$, so this is a loop in the invariant-marked stack with anti-invariant transport $g$ up to inversion. In the polarized case the same lift fixes the actual polarization and the local nefness argument of that theorem supplies the required polarized charts. At any other basepoint in this component, conjugation by parallel transport identifies the images; the stable positive subgroup is normal in the positive orthogonal group.
:::


::: {.theorem #thm:coble-chamber-stack-presentations title="Actual analytic quotient presentations and a degree-two inertia kernel"}
Use $M,T,\Lambda,\rho,\Gamma_\rho,\Gamma_\rho^+$ of @def:coble-marking-change-group and the fine marked space $N_\Co=M_\rho$ of @thm:coble-atlas. Write $N_\Co^+$ for the preimage of the chosen period component $D^+$.

1. Over complex spaces the K3 cover stack is
$$
\mathcal K^{\mathrm{an}}=\mcM_\Co\simeq[N_\Co/\Gamma_\rho]\simeq[N_\Co^+/\Gamma_\rho^+].
$$
It is the type-$(11,11,1)$ K3 involution stack, with the covering involution retained. Its surface stack has the presentation
$$
\mathcal C^{\mathrm{an}}\simeq
[N_\Co^+/(\Gamma_\rho^+/\langle\rho\rangle)].
$$
The monodromy on the anti-invariant lattice is the restriction image of the ambient group, not the ambient group itself.
2. Normalize $\alpha,h_M$ as in @thm:gamma-co-is-the-stack-monodromy. Let $N_{\alpha,h}$ be the subspace of $N_\Co^+$ with ramification class $\alpha$ and with $h_M$ nef, and $N_{\alpha,h}^{\mathrm{cl}}$ its classical part. Write $J=\operatorname{Stab}_{\Gamma_\rho^+}(\alpha,h_M)$. The classical degree-two cover stack is $\mathcal K_2^{\mathrm{an},\mathrm{cl}}\simeq[N_{\alpha,h}^{\mathrm{cl}}/J]$; the wider cover stack is $\mathcal K_2^{\mathrm{an}}\simeq[N_{\alpha,h}/J]$. Their surface stacks are
$\mathcal C_2^{\mathrm{an},\mathrm{cl}}\simeq[N_{\alpha,h}^{\mathrm{cl}}/(J/\langle\rho\rangle)]$
and
$\mathcal C_2^{\mathrm{an}}\simeq[N_{\alpha,h}/(J/\langle\rho\rangle)]$,
by deck rigidification (@prop:coble-relative-picard-cohomology(3)). The period maps to $[D_{\mathrm{cl}}/H]$ and $[(D^+\setminus Z_T)/H]$, where $H=R_{\gent}\cap\Orth^+(T)$, have the point-level Torelli of @thm:coble-degree-two-torelli. Neither is an equivalence of stacks. In fact on the Picard-general locus with projective period stabilizer trivial, the automorphism group of the numerical degree-two object is $(\ZZ/2)^2$, whereas the arithmetic quotient stack has automorphism group $\{\pm\id_T\}$.
3. Even fixing a marking of $M$ and its invariant Weyl chamber does not in general determine the marked Kähler chamber. There are two Coble covers with the same fully marked period and the same invariant Weyl chamber, not isomorphic by an isomorphism preserving the invariant markings.
4. The analytic orbit quotient of the smooth-cover problem is $M_\rho/\Gamma_\rho$ [@AEH24, Theorem 2.10]. Its period map to the separated period space $(D^+\setminus Z_T)/\Orth^+(T)$ is bijective on points and gives its maximal separated orbit-space quotient. This is not a statement of existence of a coarse algebraic space over $\ZZ[1/2]$, nor a period-stack presentation by $\Orth(T)$. In particular the unmarked period quotient stack cannot recover the infinite inertia of actual unnodal Coble surfaces.
:::

::: {.proof}
*Marked families.* Alexeev--Engel--Han, Definition 2.2 and Lemmas 2.7--2.8 (manuscript pp. 4--6), give the marked space for the integral involution type, with a universal marked K3 family and its automorphism. The type classification gives a single smooth rational fixed curve, and the relative quotient construction of @rmk:marked-coble-covers-after-huybrechts gives the actual Coble family, including its intrinsic double cover. Conversely from a Coble family the K3 family and its specified involution determine the surface quotient, including in families. The cover is locally anticanonical on the flat proper algebraic-space stackification; its eigensummand can have a nontrivial twist from the base (@prop:coble-cover-fppf-stackification and @prop:coble-fppf-original-cover-descent-fails).

The central involution $\rho$ acts trivially on the marked moduli space: changing a marking $\varphi$ to $\rho\varphi$ gives the same marked isomorphism class via the deck automorphism, since $\varphi\iota^*=\rho\varphi$. Thus $\langle\rho\rangle$ is exactly the constant deck subgroup in each displayed quotient stack. Rigidifying that subgroup replaces $\Gamma_\rho^+$ and $J$ by their quotients by $\langle\rho\rangle$; the forgetful gerbes of @lem:coble-moduli-functor-stack and @prop:coble-relative-picard-cohomology identify the resulting stacks with the stated surface stacks.

For a family over a complex space $B$ the sheaf of integral markings intertwining its involution with $\rho$ is a covering torsor under $\Gamma_\rho$. Local triviality and the primitive embedding type are the marking and gluing arguments of @thm:coble-atlas and @thm:gamma-co-is-the-stack-monodromy. On this torsor the fine moduli property gives a uniquely determined equivariant map to $N_\Co$. Conversely an equivariant map from a torsor pulls back the universal family, whose marking changes by the torsor action; forgetting the marking gives the descent isomorphisms. The cocycle follows from uniqueness of isomorphisms inducing the specified full markings (faithfulness on K3 cohomology). Descent for the actual analytic cover-retaining functor produces the family over $B$. These operations recover each other on objects and arrows, establishing (1). The reflection in the positive norm-two generator of $T$ has trivial discriminant action and extends by the identity on $M$; it exchanges the period components. This proves the one-component equivalence.

For (2), the marked nef condition is local in the marked family: near a positive nef label $h_M$ the root bound and invariant ample segment of @thm:gamma-co-is-the-stack-monodromy preserve nefness. The ramification label is locally constant, and classicalness is open. The normalization of the pair of integral labels, by the primitive gluing and norm-two orbit calculation of that theorem, means that full markings carrying those labels to the specified ones form a $J$-torsor. The preceding construction now descends the labelled universal family with its nef section; it gives precisely the actual D2b objects of @def:coble-family-degree-two, without choosing a decomposition of their numerical class or a plane model. Restriction $J\to\Orth(T)$ has image $H$ by the two-label computation of @thm:gamma-co-is-the-stack-monodromy. The exact period loci and object-level Torelli are @lem:d2-degree-two-base and @thm:coble-degree-two-torelli. The equivariant period map and the restriction homomorphism give the two arithmetic stack maps.

**The nontrivial kernel on actual inertia.** Use a Picard-general polarized cover (so $\Pic(X)=M$), with
$$
M=\ZZ\alpha\perp U(2)\perp E_8(2),\qquad h_M=e+f.
$$
Its existence, with the original classical hypothesis, is the fixed-chamber construction of @thm:gamma-co-is-the-stack-monodromy. Choose the period also outside the fixed loci of all elements of $\Orth(T)$ acting nontrivially on projective periods. These are countably many proper analytic subsets: a linear isometry fixing every projective point of the smooth quadric is scalar (the eigenspaces of a nonscalar linear transformation are a finite union of proper linear spaces, none of which contains the irreducible spanning quadric). Thus the remaining stabilizer is exactly $\{\pm\id_T\}$, by Baire.

The only roots of $M$ orthogonal to $h_M$ are $\pm\alpha$: the orthogonal complement is $\langle-2\rangle\perp\langle-4\rangle\perp E_8(2)$. The ramification class is effective. Consequently there is a unique Kähler chamber on the positive side containing $h_M$ in its closure with the prescribed sign on $\alpha$: locally only that root mirror meets $h_M$, and every other root sign is determined by pairing with $h_M$. Local finiteness of the root mirrors at positive vectors is the compact negative-definite-perpendicular bound used in @lem:d2-degree-two-base. Every isometry of $M$ fixing these two labels preserves this chamber.

As in the two-label calculation of @thm:gamma-co-is-the-stack-monodromy, such an isometry splits as the identity on $\alpha$, the identity or interchange of $e,f$ on $U(2)$, and an element of $\Orth(E_8(2))$. Indeed the norm-minus-four roots in the complement of $h_M$ in $E_{10}(2)$ split as $A_1\perp E_8$, whose nonisomorphic components force the two factors to be preserved. The two possible period-fixing actions on $T$ have trivial discriminant action. For compatibility of the gluing the action on $U(2)$ must be the identity (the interchange permutes the two distinct isotropic discriminant generators); on $E_8(2)$ it must be in the kernel modulo two. That kernel is exactly $\{\pm\id\}$ by @lem:weyl-E8-mod-two: the full orthogonal group of $E_8$ is its Weyl group since the roots generate the lattice, Weyl chambers are transitive and the $E_8$ Dynkin diagram has no symmetry. The resulting four pairs extend uniquely and integrally, fix the Hodge line, preserve the actual chamber and commute with $\rho$. Strong Torelli gives the four corresponding automorphisms of the K3 cover, and hence of the polarized Coble triple. Conversely every automorphism of that triple has precisely these restrictions. In particular
$$
(\id_{\ZZ\alpha\perp U(2)}\oplus(-\id_{E_8(2)}),\ \id_T)
$$
is a nonidentity automorphism inducing the identity of the entire anti-invariant local system. The other independent involution is the deck automorphism. This proves the inertia claim, and refutes the arithmetic quotient-stack identification even generically on the original classical locus.

**A mixed-root chamber counterexample.** Use the integral K3 model
$$
\Lambda=U_0\perp E_{10}^{(1)}\perp E_{10}^{(2)},\quad
M=\ZZ(e_0-f_0)\perp\{(z,z)\},\quad
T=\ZZ(e_0+f_0)\perp\{(z,-z)\}
$$
of the same two-label computation; $\rho$ exchanges the last two factors and negates the $T$ direction in $U_0$. Choose a primitive $E_8$ root $b$ in $E_{10}$. Then $b_1=(b,0)$ and $b_2=(0,b)$ are orthogonal roots in $\Lambda$, exchanged by $\rho$, and
$$
\lambda=b_1+b_2\in M,\qquad \gamma=b_1-b_2\in T,\qquad
\lambda^2=\gamma^2=-4.
$$
The vector $\gamma$ is primitive in $T$. Choose a period $x$ in its mirror with $T\cap x^\perp=\ZZ\gamma$. Such periods exist by Baire, since the perpendicular has signature $(2,8)$ and its period quadric spans the perpendicular. There are no anti-invariant roots at $x$, but both $b_i$ are algebraic. In the positive cone of $M_\RR$ the mirror of $\lambda$ contains positive vectors and is distinct from every root mirror of $M$ (a root proportional to $\lambda$ over $\QQ$ would require a rational square root of $1/2$). Choose a positive vector on that mirror avoiding all $M$-root mirrors, possible by Baire, and a small ball there avoiding the $M$-root arrangement by local finiteness. The algebraic root mirrors in the full positive cone are likewise locally finite. None contains $M_\RR$, since there are no anti-invariant roots. Hence on each side of $\lambda^\perp$ in that ball choose a rational positive vector avoiding those mirrors. Both vectors belong to the same $M$-root chamber. They lie in two different full Kähler chambers, since $(a,b_i)=(a,\lambda)/2$ for $a\in M_\RR$.

By the marked-fibre description in [@AEH24, Lemma 2.7(2)] these chambers, each meeting $M_\RR$, give actual marked K3 surfaces with involution of the same type, hence Coble covers. Their Kähler cones intersect $M_\RR$ on opposite sides of $\lambda^\perp$. An isomorphism preserving the invariant marking must identify these intersections by the identity of $M$; it cannot do so. This proves (3). Equivalently the Weyl element $s_{b_1}s_{b_2}$ commutes with $\rho$, but acts nontrivially on $T$ (it negates $\gamma$). It is not in the Weyl group generated by the roots of $M$. This is also a concrete instance of the nonseparation criterion following Lemma 2.8 in the cited source.

**Separated quotient versus coarse orbit space.** Apply Theorem 2.10 and Remark 2.11 of Alexeev--Engel--Han to precisely this $\rho$, whose invariant lattice is hyperbolic and whose anti-invariant root arrangement is $Z_T$. The preceding calculation exhibits the mixed-root phenomenon to which their nonseparation distinction applies. The arithmetic restriction image of $\Gamma_\rho$ is $\Orth(T)$ by gluing and surjectivity on $A_M$. Thus the separated period quotient is the indicated one, not the chamber stack. The source describes the separated quotient stack using a quotient by Weyl groups in addition to the period map; the assertion here does not equate that separated stack with the actual stack. The stabilizer of a period in $\Orth(T)$ is finite, because it is a discrete integral subgroup preserving the decomposition into the positive real plane and its negative definite orthogonal complement, hence a subgroup of a compact group. On the unnodal locus the actual automorphism group is infinite by the Coble automorphism theorem cited in @prop:coble-automorphisms. It cannot be isomorphic to the stabilizer in a period quotient stack. This proves (4).
:::

::: {.proposition #prop:coble-cover-vhs-rigidification title="The integral cover VHS and the surface period data"}

Let $q:\mathcal K^{\mathrm{an}}\to\mathcal C^{\mathrm{an}}$ be the forgetful gerbe, or let $q=q_2$ be its degree-two version, and let $\bT$ be the universal anti-invariant integral local system of @def:gamma-co-groups.

1. The integral local system $\bT$ and the Hodge line bundle $F^2(R^2p_*\underline{\CC}\otimes\OO)$ do not descend along $q$. The cohomology local system $R^2f_*\underline{\ZZ}$ of the universal rational surface does exist on $\mathcal C^{\mathrm{an}}$, but is of type $(1,1)$.
2. The projective integral frame torsor of $\bT$, its associated projective flat bundle and its period section descend to the surface stack. The period section takes values in the projective bundle; it does not retain a chosen vector in the Hodge line. Their projective monodromy images are $\operatorname P\Gamma_\Co$ and $\operatorname P\Gamma_{\Co,2}$, respectively.
3. For either integral group $\Gamma$,
   $$
   \ker\bigl(\Gamma\longrightarrow\operatorname{PO}(T_\Co)\bigr)
   =\Gamma\cap\{\pm\id\}=\{\pm\id\}.
   $$
   Deck rigidification therefore preserves the period orbit space and removes the deck inertia, but it does not identify the surface stack with the effective arithmetic period quotient stack.
:::

::: {.proof}

The deck involution is an automorphism over the identity of the surface family and acts on $\bT$ as $-\id$. A local system pulled back from the surface stack would have trivial action of this relative inertia, so the integral system cannot descend. The same deck involution acts by $-1$ on the Hodge line bundle, which therefore cannot descend either. Rationality gives $H^{2,0}(S_b)=H^{0,2}(S_b)=0$, which proves the assertion about the surface system.

After projectivization the deck action is trivial. Local covers of a surface family are locally isomorphic, and any two lifts of a surface-family isomorphism differ by this deck action. Their induced projective identifications therefore agree and satisfy the descent cocycle; the resulting section of the projective flat bundle is preserved by the same descent. A loop in the surface stack lifts to the cover gerbe locally along its interval. Its two endpoint lifts are isomorphic, so an endpoint identification closes a stack loop; changing that identification by the deck involution does not change projective transport. Hence the descended image is exactly the projective image of the universal cover monodromy.

An isometry acting identically on all period lines is scalar: the irreducible type-IV quadric would otherwise be contained in a finite union of proper eigenspaces, although it spans $T_\CC$. A scalar isometry is $\pm\id$. The deck loop realizes $-\id$, proving (3). The orbit spaces are unchanged because these scalars already act trivially there. The failure of a stack equivalence remains after rigidification: the generic degree-two cover stabilizer in @thm:coble-chamber-stack-presentations(2) has order four; dividing by the deck subgroup leaves order two, while the effective projective arithmetic quotient has trivial stabilizer at the same projectively general period. In the unpolarized case the infinite automorphism groups at unnodal surface objects (@rmk:coble-automorphisms-infinite(1)) also preclude an equivalence with an arithmetic period stack, whose point stabilizers are finite.
:::

::: {.remark #rmk:coble-period-ade-stack-convention title="Weyl quotients and ADE moduli"}

For a primitive lattice polarization $j:L\hookrightarrow\Pic(\overline X)$ and an ample class in a specified small cone, the ADE K3 stack is $[\mathbb D_L:_{W}\Gamma]$, with $\Gamma$ fixing the lattice marking pointwise [@AE25, Definitions 5.1, 5.3 and Theorem 5.5]. Its local chart at $x$ is
$$
[\,U_x/W_x:\Gamma_x/W_x\,],
$$
where $W_x$ is generated by the reflections in the algebraic roots of $L^\perp$. This first takes the coarse reflection quotient and then the quotient stack. The inertia is $\Gamma_x/W_x$, whereas $[\mathbb D_L/\Gamma]$ has inertia $\Gamma_x$.

For an arbitrary positive class, the partial-resolution data of [@AE25, Definition 5.8 and Corollary 5.10] enter the moduli problem. That construction is distinct from forgetting the K3 cover of a Coble surface. It also cannot be replaced by taking separated charts of the smooth quasi-polarized stack: [@AE25, Remark 5.11] explicitly corrects [@AE23, Theorem 2.11] on this point. The actual smooth-cover presentations here remain the marked-family quotients of @thm:coble-chamber-stack-presentations.
:::

::: {.theorem #thm:coble-vhs-marking-cover title="The universal VHS pullback and its monodromy-kernel covering stack"}
Use the actual analytic stack presentations of @thm:coble-chamber-stack-presentations. Write $\mathcal X=[N/L]$ for the K3 cover stack $\mathcal K^{\mathrm{an}}$ or $\mathcal K_2^{\mathrm{an},\mathrm{cl}}$, with $N=N_\Co^+$ or $N=N_{\alpha,h}^{\mathrm{cl}}$ (also $N=N_{\alpha,h}$ for $\mathcal K_2^{\mathrm{an}}$), $L=\Gamma_\rho^+$ or $L=J$, respectively. Let $r:L\to G$ be restriction to $T=T_\Co$, where $G=\Orth^+(T)$ or $G=R_{\gent}\cap\Orth^+(T)$, respectively. Put $K=\ker r$, and write $D_0$ for the corresponding period locus.

1. The period morphism $p:\mathcal X\to[D_0/G]$ is induced by the marked period map and $r$. The actual universal anti-invariant integral VHS is canonically the pullback of the tautological integral VHS on $[D_0/G]$, including its transport along stack arrows.
2. The connected covering corresponding to the kernel of this actual VHS representation is $\mathcal Y=[N/K]\to[N/L]$. It is a representable $G$-torsor, and $\mathcal X\simeq[\mathcal Y/G]$. In particular there is an exact sequence
$$
1\to\pi_1(\mathcal Y)\to\pi_1(\mathcal X)\to G\to1
$$
with compatible basepoints.
3. This covering is not the simply connected universal covering stack. Its fundamental group is nontrivial in both problems, even when the basepoint is Picard-general and classical.
:::

::: {.proof}
By [@AEH24, Definition 2.2 and Lemmas 2.7--2.8] the fine marked family has its specified integral cohomology marking and its fibrewise involution. Thus over $N$ the anti-invariant system is $N\times T$, with $F^2$ at $x$ given by the marked Hodge line $\operatorname{per}(x)$ and $F^1=(F^2)^\perp$ for the K3 intersection form. On an arrow of the action groupoid $L\times N\rightrightarrows N$ the change of marking is the action of $\ell\in L$ on the K3 lattice, restricting to $r(\ell)$ on $T$; the tautological system on $[D_0/G]$ has that same action and Hodge line. The marking therefore identifies the two pullbacks on the atlas, with identical descent comparisons on every arrow. Descent of the equivariant system (@thm:quotient-local-system-descent) gives (1). In particular the period morphism need not be fully faithful for this pullback statement.

The restriction map is onto by the lattice extension computations in @thm:gamma-co-is-the-stack-monodromy, and the actual monodromy image is $G$ by its marked-path argument. For a map $B\to[N/L]$ represented by a principal $L$-bundle $P\to B$ and an equivariant map $P\to N$, the pullback of $[N/K]$ is the associated bundle $P/K\to B$ with fibre $L/K=G$. Indeed a section is a reduction of $P$ to $K$; the equivariant map to $N$ restricts to that reduction. This is a discrete covering over every $B$, not a quotient by the inertia of the period. It is precisely the torsor of orientation-compatible $T$-markings with the prescribed discriminant label orbit in the polarized case, since the $L$-action on those markings is through $r$. The lift of a stack loop closes in this cover exactly when its anti-invariant transport is the identity. The cover is connected: $\mathcal X$ is path connected by the special-to-general deformation and fixed-chamber paths of @thm:gamma-co-is-the-stack-monodromy, and the surjective monodromy acts transitively on the fibre $G$. Path lifting therefore joins any point of the cover to any chosen point above the basepoint. The quotient by the deck group recovers $\mathcal X$ by the same principal-bundle description. The exact sequence follows from the covering path-lifting theorem, equivalently [@Noo05, Theorem 18.19 and Corollary 18.20] as in @thm:monodromy-exact-sequence. Here the local charts of both stacks are open subsets of smooth marked analytic manifolds; arbitrarily small simply connected chart neighborhoods map étale to the stacks, supplying the local path connectedness and semilocal $1$-connectedness for this covering correspondence.

For (3), choose the Picard-general polarized object used in @thm:coble-chamber-stack-presentations(2). There the isometry which negates the $E_8(2)$ block of $M$, fixes its other blocks, and is the identity of $T$, is realized by a nonidentity automorphism of the actual cover (it commutes with the involution and preserves the Kähler chamber). This yields a based inertia loop of $\mathcal X$ with identity transport on $T$, so it lifts to a loop of $\mathcal Y$. Its transport on the full cohomology local system is the indicated nonidentity isometry. A nullhomotopic loop has identity transport in every local system; hence the lifted loop is not nullhomotopic. The same argument after forgetting the polarization proves the unpolarized assertion. Both coverings thus retain a nontrivial fundamental group, irrespective of whether their period domains are simply connected. The topological universal covering corresponds instead to the trivial subgroup in Noohi's Corollary 18.20.
:::

::: {.lemma #lem:pseudo-ample-injectivity-from-the-chamber title="Injectivity with a full Kähler chamber"}
Let $(X,j,\varphi)$ and $(X',j',\varphi')$ be two marked pseudo-ample $M$-polarized $\mathrm{K3}$ surfaces with the same period $\pi$ and the same full Kähler chamber $\Delta^+_\pi$. Then there is an isomorphism $f\colon X\iso X'$ with $f^*=\varphi^{-1}\circ\varphi'$, and it is unique.
:::

::: {.proof}
The markings identify both Hodge structures with the same Hodge structure on $L$, so $\phi=\varphi^{-1}\circ\varphi'\colon H^2(X',\ZZ)\to H^2(X,\ZZ)$ is a Hodge isometry. The Kähler cone is the chamber of the positive cone in $H^{1,1}(X,\RR)$ determined by the signs of the effective $(-2)$-classes. Equality of the full marked Kähler chambers therefore makes $\phi$ carry the Kähler cone of $X'$ onto that of $X$. If $\omega$ is a Kähler class on $X'$, then $\phi(\omega)$ is Kähler on $X$. Strong Torelli [@BHPV04, Chapter VIII, Theorem 11.1] gives an isomorphism $f\colon X\iso X'$ with $f^*=\phi$, unique by faithfulness of the action on $H^2$. The specified pseudo-ample class can remain nef without being ample, as the plane line class does in @lem:d2-arrangement-classes(2).
:::

The equality of full Kähler chambers is indispensable, as @thm:coble-chamber-stack-presentations(3) shows. It cannot be replaced by equality of marked periods or of invariant Weyl chambers.

::: {.remark #rmk:the-huybrechts-model title="Full markings, chamber fibres, and the anti-invariant monodromy"}
The full marked K3 family has a trivial integral cohomology local system by its defining marking. [@AE25, Theorems 3.4 and 3.11--3.12, Corollary 3.13] give the strong Torelli criterion, the fine smooth marked space, local and global period surjectivity, and the chamber fibres. For a fixed involution the corresponding marked space is $M_\rho$ of [@AEH24, Definition 2.2 and Lemmas 2.7--2.8], with the centralizer quotient of Theorem 2.10. Monodromy on the unmarked stack is obtained by comparing the endpoint markings of genuine paths; it is not monodromy of the trivial system on the full marked space.

For a primitive invariant sublattice $M$ of the unimodular K3 lattice and $T=M^\perp$, the extension condition on $(u,v)\in\Orth(M)\times\Orth(T)$ is $\bar v=\gamma\bar u\gamma^{-1}$ for the discriminant anti-isometry $\gamma\colon A_M\iso A_T$ (@cor:lifting-unimodular). The restriction image of the centralizer is full because the reduction map on $M$ is surjective, not stable because the reduction map on $T$ might be nontrivial. Fixing $M$ pointwise changes the image to the discriminant kernel. The separate gluing $T_\En=(T_\Co\perp\ZZ\delta)_H$ computes the restricted Enriques arithmetic stabilizers, not the monodromy of the unmarked Coble family (@prop:gamma-co-images). Actual endpoint paths prove the respective images in @thm:gamma-co-is-the-stack-monodromy and @cor:coble-invariant-marking-monodromy. The quotient of the marked space with its chambers, and not a quotient of the period domain alone, is required for the stack presentation.
:::

## Groups from the universal families

::: {.proposition #prop:gamma-co-from-the-universal-family title="Universal monodromy and restriction"}
1. The monodromy of a family pulled back from the actual stack is the image of the induced map on fundamental groups under the universal representation. Surjectivity on fundamental groups suffices for equality of images but is not necessary. In the chosen labelled plane presentation the image is contained in the proper stable positive subgroup, so it differs from the actual universal group computed by @thm:gamma-co-is-the-stack-monodromy.
2. *Arithmetic restriction of the stable Enriques group is not the universal boundary restriction.* The Coble locus is the image of the $(-2)$-Heegner divisor of the Enriques period domain (@prop:torelli-for-the-coble-lattice(3)), and $T_\Co=\delta^{\perp T_\En}$ is cut out of $T_\En$ (@prop:gamma-co-images). The image of the restricted stable arithmetic group is the image of $\Stab_{\Gamma_\En}(\delta)$, which is $\widetilde\Orth^+(T_\Co)$ (@prop:gamma-co-images(1)--(3)); it is *not* thereby $\Gamma_\Co$, because a loop of the Coble base does not give an element of that stabilizer without knowing that the Coble base is the divisor modulo it, which is not the actual stack presentation by @thm:coble-chamber-stack-presentations. The geometric comparison with the actual Enriques-cover family is instead the isomorphism $\mathbb T_\Co\simeq i^{-1}j_*\mathbb T_U$ of @thm:coble-boundary-integral-vhs; here the boundary groupoid and all its arrows are those of @thm:coble-equivariant-one-node-boundary. It is not a restriction of the stable arithmetic quotient groupoid.
3. The actual groups are computed by @thm:gamma-co-is-the-stack-monodromy: $\Gamma_\Co=\Orth^+(T_\Co)$ and $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$.
:::

::: {.proof}
1. is @def:gamma-co-groups(1) with @lem:coble-family-base-change, which computes the monodromy of a pullback as the image of the subgroup of $\pi_1$; the comparison with $B$ is @lem:d2-labelled-base-monodromy. 2. is @prop:gamma-co-images for the lattice and the stable arithmetic stabilizer, and @thm:coble-boundary-integral-vhs for the different, actual geometric boundary comparison. 3. is the definition and the two numbered statements named.
:::

For $F_S$ in @cor:monodromy-of-the-descended-local-system-on-f-s, the tautological local system has kernel $\pi_1(\bD(T_\Co)^+)$. The component $\bD(T_\Co)^+$ is a bounded symmetric domain and is contractible, hence
$$
\pi_1(F_S)\cong\widetilde\Orth^+(T_\Co).
$$
Its restriction to $D^+\setminus Z_T$ is the ample quotient of @prop:coble-quotient-presentation(2). The invariant-marked cover stack retains the Kähler chambers, with the monodromy of its specified component computed in @cor:coble-invariant-marking-monodromy. The boundary comparison with the degenerating Enriques-cover VHS is @thm:coble-boundary-integral-vhs.
