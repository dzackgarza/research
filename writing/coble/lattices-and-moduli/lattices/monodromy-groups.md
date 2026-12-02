# The actual and presentation monodromy groups {#sec-coble-monodromy-groups}

::: {.theorem #thm:gamma-co-is-full title="G1 on the universal-family reading: the descended local system has monodromy $\Orth^+(T_\Co)$"}

Let $M_\Co$ be base 1 of @def:coble-family-unpolarized, the coarse space of Coble surfaces, read with the orbifold structure for which the period map
$$\per\colon M_\Co\too\bD(T_\Co)/\Orth(T_\Co)$$
is an isomorphism of orbifolds onto an open substack of $\bD(T_\Co)/\Orth(T_\Co)$; the map is that of [@DK13, Prop. 3.2], whose coarse form is @lem:d2a-period-map, and this is the reading under which the descended local system is a local system of lattices with fibre $T_\Co$; it is the universal-family reading of G1, and it is not the local system of D2a, whose base carries a family of its own (@def:coble-family-unpolarized, @lem:d2-local-system). Two inputs remain open: (1) that the orbifold structure exists, which is the quotient-stack presentation of research#797, item 3; and (2) --- in the proof --- that the complement in the chosen component of the image of $\per$ is a proper closed *analytic* subset, which is finding (iii) of @rmk:findings-ii-iii-and-the-isotropy and reduces to the algebraicity of $\mcM_\Co$ (research#797, item 1), openness of the image giving only that the complement is closed and proper. The third input formerly listed here, descent along the $2$-morphisms, is proved by @thm:quotient-local-system-descent. The conclusion follows from @lem:orbifold-monodromy-of-a-nonfree-quotient and @lem:descended-local-system-pullbacks **given** the two remaining inputs, and is asserted under them and not unconditionally. Let $\bT$ be that local system, the pullback of the descended local system of the quotient along $\per$, and let
$$\rho\colon\pi_1^{\mathrm{orb}}(M_\Co)\to\Orth(T_\Co)$$
be its monodromy representation (@def:transport-and-monodromy), whose image we write $\Gamma^{\mathrm{desc}}_\Co$. Then
$$\Gamma^{\mathrm{desc}}_\Co=\Orth^+(T_\Co).$$
This is the monodromy of the descended local system and is not $\Gamma_\Co$ of @def:gamma-co-groups(1): the geometric family has its own local system over the labelled base, and its monodromy lies in $\widetilde\Orth^+(T_\Co)$ (@lem:coble-family-labelled-monodromy).
:::

::: {.proof}

*First inclusion: $\Gamma^{\mathrm{desc}}_\Co\subseteq\Orth^+(T_\Co)$.* The base $M_\Co$ is connected, so the period map is single-valued and its image lies in one of the two connected components of $\bD(T_\Co)$; write $\bD^+$ for that component (@prop:lifted-period-map). Transport is an isometry (@prop:local-system-of-lattices-monodromy), so every $\rho(\gamma)$ preserves $\bD^+$ (@cor:vhs-monodromy-stabilizes-component). The lattice $T_\Co$ carries the weight-$2$ Hodge structure of its K3 double cover; a holomorphic $2$-form is anti-invariant under the non-symplectic involution, so $h^{2,0}=1$, and the signature is $(2,9)$ (@prop:coble-transcendental), hence $h^{1,1}=9>0$. So the case $h^{m,m}>0$ of @thm:period-domain-component-stabilizer applies with $m=1$ and $\epsilon=1$, and
$$\Stab_{\Orth(T_\Co)}(\bD^+)=\Theta_\bR(T_\Co)=\Orth^+(T_\Co)$$
by @conv:spinor-positive-subgroup. Hence $\Gamma^{\mathrm{desc}}_\Co\subseteq\Orth^+(T_\Co)$.

*Second inclusion: $\Orth^+(T_\Co)\subseteq\Gamma^{\mathrm{desc}}_\Co$.* The quotient $\bD^+/\Gamma$ is an orbifold and not a manifold --- it is singular along the image of every fixed locus of codimension $\ge2$ [@Dim92, Ch. 4, Rem. (1.2)] --- so the argument is made on the smooth domain $\bD^+$. Put $\Gamma\definedas\Orth^+(T_\Co)$ and let $U\subseteq\bD^+/\Gamma$ be the image of the period map. By the choice of the orbifold structure, $M_\Co\to U$ is an isomorphism of orbifolds. Let $\widetilde U\subseteq\bD^+$ be the inverse image of $U$. The domain $\bD^+$ is a bounded symmetric domain, hence connected. The image $U$ of the period map is nonempty, and it is open by the hypothesis that $\per$ is an isomorphism of orbifolds onto an open substack; so $\widetilde U$ is a nonempty $\Gamma$-invariant open subset of $\bD^+$, and its complement $Z$ is closed and proper. That $Z$ is *analytic* is not a consequence of these two properties and is the second input named in the statement: it is finding (iii) of @rmk:findings-ii-iii-and-the-isotropy, where the step from a constructible period image to a proper closed analytic complement is recorded as needing a theorem and as reducing to the algebraicity of $\mcM_\Co$ (research#797, item 1). Given it, $Z$ is a proper closed analytic subset (@def:closed-analytic-subset) of $\bD^+$. It is connected: if $\bD^+\sm Z=A\sqcup B$ with $A,B$ nonempty open, take $a\in A$, $b\in B$ and a path (@def:path-connectedness) $\gamma$ in $\bD^+$ from $a$ to $b$; at the first point $t$ with $\gamma(t)\notin A$ one has $\gamma(t)\in Z$, and a ball $V\ni\gamma(t)$ has $V\sm Z$ connected --- a ball minus a proper analytic subset (@def:closed-analytic-subset) is connected --- and meeting both $A$ and $B$, a contradiction. So $\widetilde U$ is connected.

By its definition in D2a, the local system $\bT$ with its Hodge filtration is the pullback of the descended local system $(\bD^+\times T_\Co)/\Gamma$ along the period map --- that is what it means for the period map to classify the variation (@prop:lifted-period-map(3)) --- so over $\widetilde U$ it is $(\widetilde U\times T_\Co)/\Gamma$; @thm:quotient-local-system-descent(1) makes that equivariant system a local system on the quotient, and @lem:descended-local-system-pullbacks computes its pullbacks along maps from spaces. In that quotient $\Gamma=\Orth^+(T_\Co)$ acts on $T_\Co$ through its defining action, which is injective, so by @lem:orbifold-monodromy-of-a-nonfree-quotient(2) its monodromy representation is
$$\pi_1^{\mathrm{orb}}(U,\tilde x)\too\Aut(T_\Co),\qquad (g,[\widetilde\gamma])\longmapsto\varphi(g)^{-1},$$
with image $\varphi(\Gamma)=\Gamma$, where $\varphi\colon\Gamma\injects\Aut(T_\Co)$ is the defining inclusion; in particular it is onto. Hence $\Gamma\subseteq\Gamma^{\mathrm{desc}}_\Co$, and the two inclusions give $\Gamma^{\mathrm{desc}}_\Co=\Orth^+(T_\Co)$.
:::


::: {.lemma #lem:gamma-co-labelled-index title="The principal $S_{10}$-bundle $B\to\bar B$ and the index $10!$"}

Let $B=V/\PGL_3$ and $\bar B=[V/(\SL_3\times S_{10})]$ be the labelled and unlabelled bases of @not:d2-plane-sextic-base, with the local system $\bT$ of @lem:d2-local-system and the monodromy groups
$$\Gamma_\Co(B)=\rho\qty{\pi_1(B,s)},\qquad \Gamma_\Co(\bar B)=\rho\qty{\pi_1(\bar B,s)}$$
of @lem:d2-labelled-base-monodromy and @lem:d2-local-system(4), the base point of $B$ lying over that of $\bar B$. Then
1. $\Gamma_\Co(B)=\Gamma_\Co(\bar B)\cap\ker\bar\rho$.
2. $[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=\abs{\bar\rho\qty{\Gamma_\Co(\bar B)}}$, and $\bar\rho(\Gamma_\Co(\bar B))=\Theta$; so this index is $\abs{\Theta}=10!=3\,628\,800$ (@prop:gamma-co-geometric-bound(2), @lem:relabelling-discriminant-action(3)).
:::

::: {.proof}

The map $B\to\bar B$ is a principal $S_{10}$-bundle of stacks (@lem:d2-labelling-cover), so $\pi_1(B,s)$ is the kernel of the surjection $\pi_1(\bar B,s)\to S_{10}$; the classes $\varepsilon_i$ are permuted by the elements of $S_{10}$ and fixed by no other generator (@lem:d2-local-system(4)).

*First inclusion.* A loop of $\pi_1(B,s)$ acts trivially on the labels; hence it fixes each of the classes $\varepsilon_1,\dots,\varepsilon_{10}$ of @lem:d2-local-system(2), and it fixes $\varepsilon_0$ on every base. Its monodromy therefore acts trivially on $M$ and on $A_M$, hence, by @lem:coble-discriminant-actions-conjugate, trivially on $A_{T_\Co}$. So $\Gamma_\Co(B)\subseteq\Gamma_\Co(\bar B)\cap\ker\bar\rho$.

*Second inclusion.* Let $\gamma\in\pi_1(\bar B,s)$ with $\rho(\gamma)\in\ker\bar\rho$. Its monodromy acts trivially on $A_{T_\Co}$, hence, by @lem:coble-discriminant-actions-conjugate, trivially on $A_M$. The action of the label permutations on $A_M$ is faithful: $[h/2],[e_1/2],\dots,[e_{10}/2]$ is a $\ZZ/2$-basis of $A_M$, and a permutation $\sigma$ carries $[e_i/2]$ to $[e_{\sigma(i)}/2]$ and fixes $[h/2]$, so distinct permutations give distinct matrices (the same statement is [@YZZ25, Lemma 6.7 and its proof]). Hence $\gamma$ acts trivially on the labels, that is $\gamma\in\pi_1(B,s)$. Hence $\Gamma_\Co(\bar B)\cap\ker\bar\rho\subseteq\Gamma_\Co(B)$.

*The index.* The map $\bar\rho$ carries $\Gamma_\Co(\bar B)$ onto its image, with kernel $\Gamma_\Co(\bar B)\cap\ker\bar\rho=\Gamma_\Co(B)$ by the two inclusions, so
$$[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=\abs{\bar\rho\qty{\Gamma_\Co(\bar B)}}.$$
That image is a subgroup of $\Theta$ (@prop:gamma-co-geometric-bound(2)) and it is $\Theta$: the relabelling arrows act on $T_\Co$ by the discriminant classes $\gamma\bar\rho_M(\sigma)\gamma^{-1}$ over all $\sigma\in\mathfrak S_{10}$, and that is $\Theta$ (@lem:relabelling-discriminant-action(3)); equivalently the label permutations are all realized by the monodromy of the unlabelled family. So the index is $\abs{\Theta}=10!$.
:::

::: {.lemma #lem:d2-monodromy-in-discriminant-kernel title="The labelled family has trivial discriminant action"}

For the actual family on $B$ of @lem:d2-unpolarised-family, the monodromy is contained in $K^+=\widetilde\Orth^+(T_\Co)$. Its projective image is $K^+/\{\pm\id\}$; its integral image is not determined merely by the coarse or effective orbifold period map.

:::

::: {.proof}
The eleven classes in @lem:d2-local-system(2) are global flat sections, span the primitive invariant lattice, and are fixed by transport. The discriminant actions on the two primitive orthogonal lattices in the unimodular K3 lattice agree through their anti-isometry, so the action on $A_{T_\Co}$ is trivial. The Hodge two-plane orientation gives the positive condition. The projective equality is @thm:gamma-co-is-stable, which uses the actual effective nodal-sextic orbifold theorem rather than a classification of unmarked Coble objects.
:::
::: {.lemma #lem:d2-arrangement-classes title="The projected roots cutting the nodal-sextic arrangement"}

Use the primitive invariant lattice $M=\ZZ H\perp L$, $L=A_1^{\oplus10}$ and $Q=T_\Co$ inside the unimodular K3 lattice, with $H^2=2$. The arrangement $\mathcal H_{10A_1}$ of [Yu--Zheng--Zhong, *Moduli spaces of sextic curves with simple singularities and their compactifications*, arXiv:2505.16727, Theorem 3.4 and preceding definition, p. 8](https://arxiv.org/pdf/2505.16727) is the union of the restrictions of the mirrors of roots $r\perp H$, $r\notin L$. Write $r=(\lambda+\gamma)/2$ by projection to $L_\QQ\oplus Q_\QQ$. Then $\lambda\in L$, $\gamma\in Q$, and the gluing condition is that the divided classes agree via the anti-isometry from $A_M$ to $A_Q$. In particular
$$
\gamma^2=-8+2\sum_{i=1}^{10} n_i^2,\qquad \lambda=\sum_i n_i\ell_i.
$$
A nonempty intersection with the type IV domain requires $\gamma^2<0$. Thus only the projected norms $-8,-6,-4,-2$ can give hyperplanes there. The arrangement contains, but is strictly larger than, the short-root arrangement of $Q$.

:::

::: {.proof}
The two projections have denominator dividing two because the discriminant groups of the primitive invariant and anti-invariant lattices have exponent two. The $H$-coefficient is zero by orthogonality, and $\gamma\ne0$ by primitivity of $L$ (it is a direct summand of the primitive $M$). The equation follows by taking squares. A nonzero vector in a real space of signature $(2,n)$ can be perpendicular to a positive-definite two-plane if and only if its square is negative: the orthogonal complement of such a plane is negative definite, and conversely the complement of a negative vector has positive index two. In particular the formerly exhibited isotropic projected vector does **not** cut a hyperplane inside the period domain.

Every short root $\delta\in Q$ itself is an allowed $r$, with $\lambda=0$, $\gamma=2\delta$. For an additional mirror take $\lambda=\ell_1+\ell_2$, of square $-4$. The anti-isometric image of $[\lambda/2]$ lies in the characteristic element's perpendicular of $A_Q$, is nonzero and has quadratic value $1$ modulo $2$. The hyperbolic-plane vector $u=e'-f'\in U(2)\subset Q$ is primitive of square $-4$, and $[u/2]$ is another such nonsingular class. The quadratic form on the characteristic perpendicular is nondegenerate over $\mathbb F_2$ (@lem:coble-discriminant-blocks); Witt extension gives an isometry carrying one nonsingular class to the other, and extend it by the identity on the characteristic line. By Nikulin's surjectivity theorem (@thm:two-elementary-surjectivity, Theorem 3.6.3 of [@Nik80], p. 144), this finite isometry lifts to $\Orth(Q)$. Thus there is a primitive $\gamma$ of square $-4$ with the required glued class. The vector $r=(\lambda+\gamma)/2$ lies in the unimodular lattice, is perpendicular to $H$, and has square $-2$. Its mirror meets the domain and is not a short-root mirror: proportional rational vectors of squares $-4$ and $-2$ would have squared ratio $2$ or $1/2$, impossible for a rational ratio. This proves strictness using a genuine glued root.
:::
::: {.lemma #lem:d2-vanishing-reflections title="Short-root mirrors and the sign of local monodromy"}

1. A vector $ah+v$ of $Q=\langle h\rangle\perp E_{10}(2)$ has square $-2$ precisely when $a$ is odd and $v^2=-2(a^2+1)$.
2. Each such root defines a mirror in $\mathcal H_{10A_1}$, and the additional mirrors are as in @lem:d2-arrangement-classes.
3. The short-root reflection $s_\delta$ belongs to the stable positive group, and its projective action is realized by a loop of the labelled presentation.
4. The full short-root group $W(Q)$ is contained in the integral monodromy of the equation-marked cover family of @prop:sign-is-a-loop-of-the-labelled-base, but no such containment on $B$ follows merely from the mirror description.

:::

::: {.proof}
Squares in $E_{10}(2)$ are multiples of four, which gives (1), and (2) is the preceding lattice lemma. A reflection in a square-minus-two vector is integral and fixes every discriminant class, because its difference on a dual vector is an integral multiple of the root. It preserves the period component by fixing a positive plane pointwise. Its projective image is realized by (the actual projective surjectivity of) @thm:gamma-co-is-stable. A genuine one-parameter ordinary-double-point smoothing with its cover specified has the Picard--Lefschetz reflection as monodromy, but it requires a family across the puncture with that multiplication and smoothing parameter. The mirror description alone does not supply such a lift for every mirror, or identify its central deck sign on the chosen base. Part (4) follows from the full equation-marked image, independently of a generation claim about these meridians.
:::
::: {.theorem #thm:gamma-co-is-stable title="The exact projective monodromy of the labelled sextic presentation"}

Let $B=V/\PGL_3$ and $\bar B=[B/S_{10}]$ with the genuine cover family of @lem:d2-unpolarised-family. Put $K^+=\widetilde\Orth^+(T_\Co)$ and $Z=\{\pm\id\}$. Then

1. $\Gamma_\Co(B)\leq K^+$ and $\Gamma_\Co(\bar B)\leq\Gamma_{10A_1}$.
2. Their projective images are exactly $K^+/Z$ and $\Gamma_{10A_1}/Z$, respectively. In particular the index of $\Gamma_\Co(B)$ in $K^+$ is either one or two, with equality of the groups if and only if $-\id\in\Gamma_\Co(B)$. The analogous conclusion holds on $\bar B$.
3. On the cover-retaining plane-presentation stacks (labelled and unlabelled) the integral monodromy images are $K^+$ and $\Gamma_{10A_1}$, respectively. A different integral lift of the same projective system on an effective presentation can change the central character; it is not determined by the period map. The particular resultant choice is specified by @lem:d2-unpolarised-family.

:::

::: {.proof}
The two upper bounds follow from the actual labelled lattice classes and unimodular gluing: the labelled group fixes them, and the unlabelled group permutes the ten exceptional classes, hence has discriminant action in $\Theta$. Orientation of the period plane is preserved. The arithmetic image of the marked $H,\Delta$ stabilizer is $\Gamma_{10A_1}=\Orth^+(Q)\cap\bar\rho^{-1}(\Theta)$ by @thm:gamma-co-sextic-group(2).

The effective unlabelled nodal-sextic quotient is the orbifold of the irreducible type $10A_1$ in [Yu--Zheng--Zhong, arXiv:2505.16727, Theorem 3.4, p. 8, Proposition 6.5(i), Proposition 6.6, p. 24, and Lemma 6.7, p. 25](https://arxiv.org/pdf/2505.16727). Its irreducible nodal hypothesis holds by the definition of $V$; the lattice $P=\langle H\rangle\oplus A_1^{10}$ and the $S_{10}$ action on its discriminant are exactly those of @lem:d2-local-system. The cited statements prove an isomorphism of effective orbifolds
$$
\bar B\cong[(D^+\setminus\mathcal H_{10A_1})/(\Gamma_{10A_1}/Z)].
$$
The stack quotient on the right has a connected manifold as its covering atlas: a locally finite union of proper complex hyperplanes has path-connected complement in the domain. For example one can join two points in coordinate balls by a two-segment path avoiding the measure-zero cones over the real codimension-two strata, as in @thm:gamma-co-is-the-stack-monodromy. Given any group element, choose such a path between a base period and its translate; using the corresponding endpoint group arrow defines an orbifold loop. Thus the map from the orbifold fundamental group onto the effective arithmetic group is surjective.

This is precisely the projective transport of the actual family, not a new local system defined on the quotient: locally mark the cohomology of the genuine family and lift its period to the domain. The actual period maps are the ones of Theorem 3.4 by the minimal resolution of the double plane; on overlaps the lifts differ by the change-of-marking isometries. Projectively these are exactly the transition elements in the effective orbifold period map of Proposition 6.5(i). At a special fibre the comparison of isotropy is the one in Proposition 6.1 and Proposition 6.5, where the cover's deck transformation is divided out on both sides. Equivalently, a loop lifts in the projective marking cover to its period path with the same endpoints, so the arithmetic quotient's endpoint element is the projective class of actual transport. This establishes the asserted surjectivity without trying to descend the unprojectivized $T$ local system to a quotient in which its central sign was discarded.

The $S_{10}$-cover $B\to\bar B$ has kernel on fundamental groups precisely the loops preserving the labels. Under the projective representation that permutation is the discriminant action in $\Theta$, since the invariant classes are permuted faithfully on $A_M$ (Lemma 6.7), and the discriminant gluing agrees with the action on $Q$. The kernel of the map $\Gamma_{10A_1}/Z\to\Theta$ is $K^+/Z$, because $Z$ acts trivially on the exponent-two discriminant group. Projective surjectivity on $\bar B$ therefore gives projective surjectivity on $B$. If $L$ is either integral image inside its asserted ambient group $G$, the equality of projective images means $LZ=G$, so $[G:L]=[Z:L\cap Z]$, either one or two.

The cover-retaining plane-presentation stack is the $\mu_2$-gerbe of @lem:d2a-moduli-stack. Its actual cohomology transport includes the projective image just computed and the deck inertia acting by $-\id$ on $Q$. It also satisfies the same integral upper bound. Hence its image is the entire specified ambient group. This proves (3). In fact if a cover on the effective base has representation $\rho$, twist that cover by the $\mu_2$-torsor defined by the character $\det\circ\rho$; the new representation is $\gamma\mapsto(\det\rho(\gamma))\rho(\gamma)$. Since $\rank Q=11$ is odd, this lift has determinant $+1$ and cannot contain $-\id$. It still has the same full projective image. The torsor is an ordinary two-sheeted topological cover with its induced holomorphic structure on the analytic base (or a finite étale cover by the Riemann existence theorem on the complex algebraic base); descent of the double-cover algebra gives the twisted genuine family. In the unlabelled case perform the twist on the effective stack. Thus a full integral image is not a consequence of the projective image, even when the cover has been constructed globally.
:::
::: {.remark #rmk:gamma-co-is-stable-context title="The remaining integral question on the effective presentation"}

The actual square-root family is constructed in @lem:d2-unpolarised-family. The effective orbifold theorem now proves full projective monodromy by @thm:gamma-co-is-stable. The remaining index is one or two, and only the central sign of this specified family is undecided. On the cover-retaining presentation and on the equation-marked base the integral image is already the full stable group. Neither presentation is the unmarked universal stack.
:::
::: {.remark #rmk:d2-marked-moduli-and-the-sign title="Marked moduli, projective transport and deck inertia"}

The marked-family path theorem @thm:gamma-co-is-the-stack-monodromy computes the monodromy of the actual unmarked Coble stack; @cor:coble-invariant-marking-monodromy computes the invariant-marked image. The effective plane-presentation orbifold is a different moduli problem, but its projective holonomy is precisely the one in @thm:gamma-co-is-stable. The cover-retaining presentation has deck inertia acting as $-\id$; the effective quotient does not. The construction and descent of a genuine chosen cover on the effective base, including its square-root line, are in @lem:d2-unpolarised-family. A projective period quotient alone cannot determine the sign of the integral transport of that chosen family.
:::
::: {.remark #rmk:d2-routes-for-the-equality title="The effective orbifold route and the central sign"}

The orbifold route now succeeds projectively, as proved in @thm:gamma-co-is-stable. The previously proposed meridian route did not verify that every integral local monodromy is the asserted reflection for the chosen lift of the cover, and cannot determine its central character. The projected-root arrangement is strictly larger than the short-root arrangement by @lem:d2-arrangement-classes; the extra mirror there has negative norm, not isotropic norm. Restriction of an Enriques arithmetic stabilizer is not a computation of the integral monodromy of a specified sextic family. The equation-marked scalar loop supplies the missing deck sign on that base by @prop:sign-is-a-loop-of-the-labelled-base, not on the effective projective base.
:::
::: {.remark #rmk:gamma-co-orbifold-obstruction title="What the effective orbifold theorem computes"}

The effective nodal-sextic orbifold theorem of [@YZZ25, Proposition 6.5 and Proposition 6.6, p. 24] supplies the full **projective** monodromy, as proved in @thm:gamma-co-is-stable. The source explicitly divides out $\{\pm\id\}$. Its use is therefore legitimate for the projectivized lattice local system but does not fix an integral lift's central character. The actual family over the effective bases is constructed with its tautological square root in @lem:d2-unpolarised-family; the actual cover-retaining presentation stack and the nonzero-equation family have the full integral images.
:::
::: {.question #qst:gamma-co-sign-is-realised title="The remaining sign for the particular resultant cover on the effective presentation"}

By @thm:gamma-co-is-stable, the only remaining integral-image question on $B$ is whether the specified resultant-square-root family of @lem:d2-unpolarised-family realizes $-\id$ on a loop. Its index in $\widetilde\Orth^+(T_\Co)$ is one if so, two otherwise. The effective period theorem does not decide it. The cover-retaining presentation stack and the equation-marked base both have full stable integral image, proved independently below. The unmarked universal stack has the full positive group, not the stable group, by @thm:gamma-co-is-the-stack-monodromy.
:::

::: {.proposition #prop:sign-is-a-loop-of-the-labelled-base title="The equation-marked family realizes the full stable positive group"}

Let $\widehat V\to V$ be the $\mathbb C^*$-torsor of nonzero sextic equations in the tautological line, retaining the node labels. Define its actual K3 family by the blow-up of the ten nodes and the double-cover multiplication given by the pulled-back tautological equation. Its integral monodromy on $Q$ is $\widetilde\Orth^+(Q)$, including $-\id$.

:::

::: {.proof}
The tautological section trivializes the base line on $\widehat V$, so the half-line is the relative anticanonical line and the family is globally defined. The invariant labelled classes are fixed and transport preserves orientation, giving the stable positive upper bound. The maps $\widehat V\to V\to B$ are locally trivial with connected fibres $\mathbb C^*$ and $\PGL_3$. Thus their maps on fundamental groups are onto: lift a base loop and close it by a path in the fibre. All genuine cover lifts of this plane family have identical projective transport, since they differ locally by the central deck sign, and their quotient and branch are the same. Therefore @thm:gamma-co-is-stable(2) gives the full projective image on $\widehat V$.

For a fixed sextic equation $F$, the loop of equations $tF$ with $|t|=1$ is a loop of $\widehat V$ fixing the labelled nodes. Over the double cover $t=u^2$ it trivializes by scaling the covering coordinate by $u$; the path from $u=1$ to $u=-1$ therefore has monodromy the deck involution, which acts as $-\id$ on $Q$. Together with projective surjectivity this proves full integral image. The loop is constant after projecting to $V$ or $B$, and is not a proof of the sign for the resultant family on either effective base.
:::
::: {.remark #rmk:the-sign-is-a-loop-not-a-missing-sign title="The sign distinguishes a chosen lift from its effective period quotient"}

The sign on the cover-retaining stack and equation-marked base is established by @thm:gamma-co-is-stable and @prop:sign-is-a-loop-of-the-labelled-base. On the effective labelled base the index is at most two, not bounded only by an unknown reflection index: the projective image is already the full stable projective group. Its integral equality is equivalent to the sign question for the specified cover. The arithmetic fact $-\id\in W(T_\Co)$ in @thm:coble-block-sign-in-w is unchanged; it does not prove that every short-root reflection is a loop with the asserted integral sign in that effective family.
:::
::: {.remark #rmk:no-loop-carries-the-sign-is-another-base title="Different bases and the projective period map"}

The projective action of $-\id$ is trivial. An effective arithmetic quotient therefore does not detect this sign, whereas an actual cover-retaining family may realize it. The concrete scalar loop over the nonzero-equation base realizes it, and the cover-retaining presentation has it as inertia. The chosen cover on the effective labelled space requires a separate integral sign calculation; the direct construction's coarse period quotient does not perform that calculation.
:::
::: {.proposition #prop:gamma-co-geometric-bound title="The discriminant image on each base"}

Let $\Gamma_\Co(B)$ and $\Gamma_\Co(\bar B)$ be the monodromy groups of the labelled and unlabelled bases of @def:coble-family-unpolarized, and $\Gamma_\Co$ that of the moduli stack (@def:gamma-co-groups(1)).

1. On the labelled base $B$, $\Gamma_\Co(B)\subseteq\widetilde\Orth^+(T_\Co)$, so $\bar\rho(\Gamma_\Co(B))=\theset{1}$ (@thm:gamma-co-is-stable(1)); the equality $\Gamma_\Co(B)=\widetilde\Orth^+(T_\Co)$ is @qst:gamma-co-sign-is-realised and is not proved.
2. On the unlabelled base $\bar B$, $\bar\rho(\Gamma_\Co(\bar B))\subseteq\Theta\definedas\gamma\,\bar\rho_M(\mathfrak S_{10})\,\gamma^{-1}$, where $\gamma\colon A_M\to A_N(-1)$ is the gluing isometry of @lem:coble-discriminant-actions-conjugate and $\mathfrak S_{10}$ permutes $e_1,\dots,e_{10}$ and fixes $e_0$. The group $\Theta$ is isomorphic to $\mathfrak S_{10}$, of order $10!$, and is a proper subgroup of $\Orth(q_{T_\Co})$ of index $2^{13}\cdot3\cdot17\cdot31=12\,951\,552$.
:::

::: {.proof}

(1) is @thm:gamma-co-is-stable. For (2), a point of $\bar B$ is a sextic together with its ten nodes as a set (@not:d2-plane-sextic-base), so the class $e_0=f^*H$ of the pullback of a line is the value of a global section of $\bV|_{\bar B}$, while the ten classes $e_1,\dots,e_{10}$ are permuted. A monodromy operator therefore fixes $e_0$ and acts on $M$ by an element of $\mathfrak S_{10}$, and @lem:coble-discriminant-actions-conjugate gives $\bar\rho(\Gamma_\Co(\bar B))\subseteq\gamma\bar\rho_M(\mathfrak S_{10})\gamma^{-1}$. That $\Theta\cong\mathfrak S_{10}$, and its index, is the computation of the same paragraph: the classes $[e_i/2]$, $i\ge1$, are permuted among themselves and $[e_0/2]$ is fixed, so $\mathfrak S_{10}\to\Orth(q_M)$ is injective (@def:injective-map), $|\Theta|=10!$, and $[\Orth(q_{T_\Co}):\Theta]=\abs{\Orth(q_{T_\Co})}/10!=2^{13}\cdot3\cdot17\cdot31$ by @prop:coble-discriminant-group.
:::

::: {.remark #rmk:gamma-co-coarse-space title="The coarse space carries no family"}

On the coarse space $M_\Co$ there is no family (@rmk:d2-what-is-open(1)); given its two inputs, @thm:gamma-co-is-full gives the descended local system monodromy $\Orth^+(T_\Co)$, which is not $\Gamma_\Co(B)$.
:::

::: {.lemma #lem:d2a-family-is-yzz title="The D2a family is the family $X_F$ of Yu--Zheng--Zhong"}

Let $\bar B$ be the unlabelled base of @def:coble-family-unpolarized(2), let $\mcx\to\mcs\to\bar B$ be the family of @lem:d2-unpolarised-family(3), and let $\bT$ be the local system of @lem:d2-local-system. Let $T=10A_1$, let $\mcv_T$ be the space of sextics of type $T$ and $\mcm_T=\mcv_T/\PGL_3$ [@YZZ25, §2.1], and let $Q_F=P_F^{\perp\Lambda_F}$ be the local system of [@YZZ25, §3.1]. Then the family $\mcx\to\mcs\to\bar B$ and the family $X_F\to\mcv_T$ of [@YZZ25, §2.3] have the same base up to labelling, the same fibres, and stalkwise the same lattice with the same generators; the local system $\bT$ has stalk (@def:stalk) $Q_F$ and the generating classes $H_F,\ell_1,\dots,\ell_{10}$ of [@YZZ25, §3.1]. What is *not* asserted is an identification of the two as equivariant local systems over the orbifold points; that is @rmk:gamma-co-orbifold-obstruction, and it is what the next theorem would need.
:::

::: {.proof}

*The bases.* A point of $\bar B$ is an irreducible plane sextic with its ten nodes as a set (@not:d2-plane-sextic-base), that is a sextic of the irreducible type $T=10A_1$; a sextic of type $T$ determines its singular set, so forgetting the labelling is a surjection $V\to\mcv_T$ whose fibres are the $10!$ orderings of the nodes, and quotienting by $S_{10}$ and $\PGL_3$ identifies $\bar B$ with $\mcm_T$.

*The fibres.* For a sextic $Z$ of type $T$, [@YZZ25, §2.3] defines $X_F$ as the minimal resolution (@def:minimal-resolution-of-surface-singularity) of the double cover of $\PP^2$ branched along $Z$. The fibre of @lem:d2-unpolarised-family(1) is the double cover of $\Bl_{p_1,\dots,p_{10}}\PP^2$ branched along the proper transform (@def:strict-transform) $C_b$ of $Z$. At a node of $Z$ the double cover has local equation $z^2=xy$, an $A_1$ singularity; blowing up the node replaces it by the exceptional curve, along which the proper transform of $Z$ is smooth of self-intersection $-4$, and the double cover branched along it is smooth there, the exceptional curve lifting to a $(-2)$-curve. That is the minimal resolution of the $A_1$ point, and the minimal resolution is unique, so the two constructions give the same K3 surface with the same covering involution and the same proper transform of $Z$.

*The local systems.* [@YZZ25, §3.1] puts $P_F=\generators{H_F}\oplus L_F$, with $L_F=A_1^{\oplus10}$ generated by the classes of the ten exceptional curves of the resolution and $H_F$ the class of the pullback of a line, and $Q_F=P_F^{\perp\Lambda_F}$. The span $\bM$ of @lem:d2-local-system(2) is generated by the class $\varepsilon_0$ of the pullback of a line and the classes $\varepsilon_1,\dots,\varepsilon_{10}$ of the ten exceptional curves, and $\bT=\bM^{\perp}$. By the identification of the fibres the two generating sets are the same classes of $H^2(X_F)$, so $P_F=\bM$ and $Q_F=\bT$.

The proof stops at the stalk, and that is all that is used. Two remarks on why the remaining comparisons are not needed for what this book proves.

*The labelled base has no isotropy to compare.* $\PGL_3$ acts freely on $V$ and $B=V/\PGL_3$ is a space (@lem:d2-plane-sextic-freeness(2)--(3)); on $B$ the local system $\bT$ is an ordinary local system of lattices, its monodromy is $\rho(\pi_1(B,s))$, and there is no stabilizer (@def:group-orbit) acting on a fibre to identify. Every statement in this comparison of presentation groups is a statement about the base named in it (@def:coble-family-unpolarized(3), @lem:d2a-family-is-yzz).

*On the unlabelled base the comparison is not made, and nothing below needs it.* At a sextic carrying a projectivity that permutes its nodes, the image of that projectivity is an orbifold point of $\bar B$, and comparing the two families there would require the isotropy actions on the stalk to agree — the comparison that @rmk:gamma-co-orbifold-obstruction shows is obstructed.
:::

::: {.theorem #thm:gamma-co-sextic-group title="The sextic base: $\Gamma_{10A_1}=\Orth^+(T_\Co)\intersect\bar\rho^{-1}(\Theta)$, and the two indices"}

Let $T=10A_1$, so that $P=\generators{H}\oplus L$ with $L=A_1^{\oplus10}$ and $Q=P^{\perp\Lkt}=T_\Co$ (@thm:occult-period-map-sextics, @lem:ten-a1-permutation-forces-strictness), and let $\Gamma_{10A_1}\le\Orth(T_\Co)$ be the group of [@YZZ25, §3.1] for that type: the image of $\Orth(\Lkt,\Delta,H)\to\Orth(Q)$, restricted to the subgroup preserving the component $\bD(Q)$. Let $\Theta\le\Orth(q_{T_\Co})$ be the image of the permutations of $e_1,\dots,e_{10}$ fixing $e_0$ (@prop:gamma-co-geometric-bound(2)). Then:

0. The unlabelled base $\bar B$ of @def:coble-family-unpolarized is the moduli stack of sextics of irreducible type $T=10A_1$, with coarse space $\mathcal M_T$, and the stalk (@def:stalk) of the local system $\bT$ of @lem:d2-local-system is the lattice $Q_F$ of [@YZZ25, §3.1] (@lem:d2a-family-is-yzz). The integral *group* identity $\Gamma_\Co(\bar B)=\Gamma_{10A_1}$ on the effective presentation is not a consequence of the stalk comparison; its projective version is proved by @thm:gamma-co-is-stable, for the reason recorded in @rmk:gamma-co-orbifold-obstruction; what holds is $\Gamma_\Co(\bar B)\subseteq\Gamma_{10A_1}$ (@prop:gamma-co-geometric-bound(2)), with the index of $\Gamma_\Co(B)$ in $\Gamma_\Co(\bar B)$ equal to $\abs{\bar\rho(\Gamma_\Co(\bar B))}$ (@lem:gamma-co-labelled-index).
1. $\Theta\cong\mathfrak S_{10}$ and $|\Theta|=10!=3\,628\,800$.
2. $\Gamma_{10A_1}=\Orth^+(T_\Co)\intersect\bar\rho^{-1}(\Theta)$.
3. $[\Gamma_{10A_1}:\widetilde\Orth^+(T_\Co)]=|\Theta|=10!$ and
$$[\Orth^+(T_\Co):\Gamma_{10A_1}]=\frac{\abs{\Orth(q_{T_\Co})}}{10!}=2^{13}\cdot3\cdot17\cdot31=12\,951\,552 .$$
4. $\widetilde\Orth^+(T_\Co)\subsetneq\Gamma_{10A_1}\subsetneq\Orth^+(T_\Co)$. The actual effective-family images satisfy $\Gamma_\Co(B)\subseteq\Gamma_\Co(\bar B)\subseteq\Gamma_{10A_1}$ and $[\Gamma_\Co(\bar B):\Gamma_\Co(B)]=10!$ by @lem:gamma-co-labelled-index. Both projective images are the entire corresponding projective groups, by @thm:gamma-co-is-stable. Both integral indices in the corresponding ambient group are equal and at most two. The unmarked stack has the full positive group, and is not the unlabelled presentation.
:::

::: {.proof}

(0). A point of $\bar B$ is an irreducible plane sextic with its ten nodes as a set (@not:d2-plane-sextic-base), which is the datum of a sextic of the irreducible type $T=10A_1$ in the sense of [@YZZ25, §2.1]; reducible sextics with ten nodes form a different type and are not points of $\bar B$. By @lem:d2a-family-is-yzz the two families have the same base, the same fibres and stalkwise the same lattice.

*What the period theorem does give.* By [@YZZ25, Thm. 3.4] the period map induces an isomorphism $\mathcal M_T\cong\Gamma_T\backslash(\bD_T-\mathcal H_T)$ of *coarse spaces*, and by [@YZZ25, Prop. 6.6] with [@YZZ25, Prop. 6.5] the period map preserves orbifold structures on the quotient $P\Gamma_T\backslash(\bD_T-\mathcal H_T)$ of [@YZZ25, Thm. 1.1].

*What it does not give, and why.* $P\Gamma_T=\Gamma_T/\{\pm\id\}$, and [@YZZ25, §6.1] states that $P\Gamma_T\backslash(\bD_T-\mathcal H_T)$ is a *different orbifold* from $\Gamma_T\backslash(\bD_T-\mathcal H_T)$: $-\id$ acts trivially on $\bD_T$, so it lies in every point stabilizer (@def:group-orbit) of the second and in none of the first. The lattice local system cannot be carried across that comparison either, because $-\id$ acts on the fibre $Q_F=T_\Co$ as $-\id$ (@prop:coble-discriminant-group) and not as the identity; an orbifold local system with fibre $Q_F$ therefore does not descend to $P\Gamma_T\backslash(\bD_T-\mathcal H_T)$. So the cited orbifold statement is a statement about the *period*, and it does not identify the monodromy group of $\bT$ with $\Gamma_T$. This is the one step of the labelled-base determination that is not available from the sources at hand, and it is recorded as @qst:gamma-co-sign-is-realised.

(1) is @prop:gamma-co-geometric-bound(2).

(2), *the inclusion $\subseteq$.* By [@YZZ25, §3.1] an element of $\Orth(\Lkt,\Delta,H)$ preserves $H$ and the set $\Delta=\theset{r_1,\dots,r_{10}}$ of the ten classes of the resolution. Hence its restriction to $P$ lies in $\Orth(P,H,\Delta)$, which is $\operatorname{Aut}(\Delta)\cong\mathfrak S_{10}$ and acts on $A_P\cong\ZZ/2\times(\ZZ/2)^{10}$ by permuting the ten generators $[r_i/2]$ and fixing $[H/2]$ [@YZZ25, Lemma 6.7]. By @lem:coble-discriminant-actions-conjugate the discriminant action on $Q=T_\Co$ is $\gamma\bar\rho_P(\psi)\gamma^{-1}$ for $\psi$ the restriction to $P$, so it lies in $\Theta$. That gives the inclusion into $\bar\rho^{-1}(\Theta)$; the inclusion into $\Orth^+(T_\Co)$ is the restriction to the component in the definition of $\Gamma_{10A_1}$ [@YZZ25, §3.1].

(2), *the inclusion $\supseteq$.* Let $\varphi\in\Orth^+(T_\Co)$ with $\bar\rho(\varphi)\in\Theta$. By [@YZZ25, Lemma 6.7] the map $\Orth(P,H,\Delta)\to\Orth(A_P)$ has image $\gamma^{-1}\Theta\gamma$, so there is $\psi\in\Orth(P,H,\Delta)$ with $\bar\rho_P(\psi)=\gamma^{-1}\bar\rho(\varphi)\gamma$; equivalently $\bar\rho(\varphi)=\gamma\bar\rho_P(\psi)\gamma^{-1}$, which by @lem:coble-discriminant-actions-conjugate is the condition that the pair $(\psi,\varphi)$ preserve the gluing subgroup of $P\oplus Q$ in $\Lkt$. By Nikulin's criterion [@Nik80, Cor. 1.5.2], which is @thm:automorphism-lifting-criterion, the pair then extends to an isometry $g\in\Orth(\Lkt)$ with $g|_P=\psi$ and $g|_Q=\varphi$. Since $\psi$ preserves $H$ and permutes $\Delta$, so does $g$; hence $\varphi$ is the restriction of an element of $\Orth(\Lkt,\Delta,H)$, and $\varphi\in\Gamma_{10A_1}$ because the restriction map $\Orth(\Lkt,H,\Delta)\to\Gamma_{10A_1}$ is an isomorphism: condition (ii) of [@YZZ25, Prop. 6.5], which holds for the irreducible nodal type $10A_1$ by [@YZZ25, Prop. 6.6].

(3). By @thm:two-elementary-surjectivity the map $\bar\rho\colon\Orth(T_\Co)\to\Orth(q_{T_\Co})$ is onto, its hypotheses being that $T_\Co$ is even, indefinite and $2$-elementary, which it is: $T_\Co=\generators{2}\oplus E_{10}(2)$ of signature $(2,9)$ (@prop:coble-period-domain(2)). The kernel $\ker\bar\rho$ contains the reflection $s_\zeta$ in a primitive vector $\zeta$ of square $2$, and $s_\zeta\notin\Orth^+(T_\Co)$ (@prop:gamma-co-reflective-set(2)); so of the two cosets of $\ker\bar\rho$ over a class $g\in\Orth(q_{T_\Co})$ one lies in $\Orth^+$, and $\bar\rho$ maps $\Orth^+(T_\Co)$ onto $\Orth(q_{T_\Co})$. Hence $\Orth^+(T_\Co)\intersect\bar\rho^{-1}(\Theta)\to\Theta$ is onto with kernel $\Orth^+(T_\Co)\intersect\ker\bar\rho=\widetilde\Orth^+(T_\Co)$, so the first index is $|\Theta|=10!$, and the second is $|\Orth(q_{T_\Co})|/10!$ with $|\Orth(q_{T_\Co})|$ from @prop:coble-discriminant-group.

(4). The relative index of the presentation groups is $10!$ by @lem:gamma-co-labelled-index, which follows from the faithful permutation action on the invariant discriminant and the connected label cover. The arithmetic index of $\Gamma_{10A_1}$ over the stable group is also $10!$ by (3). Hence the two remaining indices are equal by multiplicativity of subgroup indices. Their bound and projective equality are @thm:gamma-co-is-stable. The distinction from the unmarked stack is @thm:gamma-co-is-the-stack-monodromy.
:::

::: {.corollary #cor:gamma-co-inclusions title="The actual and presentation monodromy groups"}

1. The effective labelled family has full stable projective image, integral index at most two in $\widetilde\Orth^+(T_\Co)$; the cover-retaining labelled presentation and the nonzero-equation family have that entire integral group (@thm:gamma-co-is-stable, @prop:sign-is-a-loop-of-the-labelled-base).
2. The effective unlabelled family has full projective image in $\Gamma_{10A_1}/\{\pm\id\}$ and integral index at most two; its actual cover-retaining presentation stack has integral image $\Gamma_{10A_1}$. The two chosen effective-family images have relative index $10!$ by the discriminant action and the label cover.
3. The universal unmarked stack has $\Gamma_\Co=\Orth^+(T_\Co)$ and the actual degree-two stack has $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$, by @thm:gamma-co-is-the-stack-monodromy. The stable quotient is associated instead to the invariant-marked stack (@cor:coble-invariant-marking-monodromy).
:::
::: {.remark #rmk:gamma-co-stable-quotient-counts title="Which quotient the stable counts describe"}
The stable arithmetic quotient has $527$ line orbits and $189\,720$ plane orbits by the integral lifting results @thm:coble-zero-cusp-count(2) and @thm:plane-fibre(3). These describe the arithmetic quotient of the invariant-marked stack image; the unmarked universal image is the full positive group. Since the deck sign is trivial on isotropic sublattices, either integral lift of the full projective image on the effective labelled base gives the same arithmetic subspace-orbit counts, but this does not identify that presentation with the unmarked moduli problem.
:::
::: {.remark #rmk:gamma-co-d2a title="The presentation groups and the actual stack group"}
The labelled presentation group lies in $\widetilde\Orth^+(T_\Co)$ and the unlabelled presentation group lies in $\Gamma_{10A_1}$; their relative index is $10!$ (@lem:gamma-co-labelled-index, @thm:gamma-co-sextic-group). The equality of the former with the stable group is a separate question. Neither presentation is the actual universal stack: its monodromy is $\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy, even on the classical open substack. The arithmetic quotient by the full orthogonal group identifies the two period components and gives the same arithmetic space as the quotient of one component by the positive group. This statement does not construct a universal family over the coarse arithmetic space.
:::

::: {.remark #rmk:gamma-co-status title="The established actual group and the presentation sign"}
The universal unmarked group is $\Orth^+(T_\Co)$; the actual numerical degree-two group is the positive restricted Enriques stabilizer (@thm:gamma-co-is-the-stack-monodromy). The effective labelled and unlabelled presentation groups have their full projective images by @thm:gamma-co-is-stable, with integral index at most two in the corresponding arithmetic group. Their cover-retaining presentation stacks, and the nonzero-equation labelled family for the first, have the full integral images. The central sign for the specific resultant cover on the effective labelled base is the remaining question @qst:gamma-co-sign-is-realised, not a reflection-index bound.
:::
