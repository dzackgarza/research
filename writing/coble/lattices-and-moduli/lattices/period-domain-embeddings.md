# Period domain embeddings and the groups of the Coble lattice {#sec-lattices}

::: {#not:lattices-of-chapter .notation title="The lattices of this chapter" defines="$\lkt$; $E_{10}$; $S_\En$; $T_\En$; $S_\Co$; $T_\Co$; $\sdp$; $\tdp$"}

$$
\begin{aligned}
    \lkt &= (22, 0, 0)_3 = U^3 \oplus E_8^2 = \latII_{3, 19} &
    E_{10} &= (10, 0, 0)_1 = U \oplus E_8 = \latII_{1, 9} \\
    S_\En &= \EnriquesInvariants_1 = E_{10}(2) &
    T_\En &= (12, 10, 0)_2 = U \oplus E_{10}(2) \\
    S_\Co &= (11, 11, 1)_1 = \generators{-2} \oplus E_{10}(2) &
    T_\Co &= (11,11,1)_2 = \generators{2} \oplus E_{10}(2) \\
    \sdp &= (2,2,0)_1 = U(2) &
    \tdp &= (20, 2, 0)_2 = U \oplus U(2) \oplus E_8^2
\end{aligned}
$$

:::

The geometric lattice $S_\Co$ and its complement $T_\Co$ occur on the explicit double plane of @ex:explicit-ten-nodal-sextic, with a basis of $S_\Co$ supplied by the eleven geometric pullbacks.

::: {.lemma #lem:primitive_embedding_eta}

Writing

$$
\begin{aligned}
T_\Co = \generators{2} \oplus E_{10}(2) &= \generators{h, e', f',\alpha_1,\cdots, \alpha_8} \\
T_\En = U \oplus E_{10}(2) &= \generators{\tilde e,\tilde f,\tilde e',\tilde f',\tilde \alpha_1,\cdots,\tilde \alpha_8},
\end{aligned}
$$

there is an embedding of lattices $T_\Co \injects T_\En$:

$$
\begin{aligned}
\eta: \generators{2} \oplus E_{10}(2) &\to U \oplus E_{10}(2) \\
(h, x) &\mapsto (\tilde e + \tilde f, x)
\end{aligned}
$$

which sends the basis vector $h$ of $\generators{2}$ to $\tilde e+\tilde f\in U$ and is the identity on the $E_{10}(2)$ summand.
Since $\coker \eta$ is torsionfree, $\eta$ is a primitive embedding.
:::

::: {.proof}

The map is well defined and isometric: $h$ has square $2$ and $\tilde e+\tilde f$ has square $2$, since $\tilde e,\tilde f$ are the isotropic (@def:orthogonal-complement) basis of $U$ with $\tilde e\cdot\tilde f=1$; and $\eta$ is the identity on $E_{10}(2)$, which is an orthogonal summand of both sides.
So $\eta$ is a morphism of lattices of $\mathbf{Lat}_{\bZ}$, and it is injective (@def:injective-map) because it is injective on each summand.

For primitivity, $\eta(T_{\Co})=\bZ(\tilde e+\tilde f)\oplus E_{10}(2)$, so
$$
T_\En/\eta(T_\Co)\;\cong\;U/\bZ(\tilde e+\tilde f).
$$
The homomorphism $U\to\bZ$, $a\tilde e+b\tilde f\mapsto a-b$, is surjective with kernel $\bZ(\tilde e+\tilde f)$, so $\coker\eta\cong\bZ$ is torsion-free, and $\eta$ is primitive by @prop:primitive-characterization.
:::

::: {.lemma #lem:sequence_of_embeddings}

There is a sequence of primitive embeddings

$$
T_{\Co} \injects \ten \injects \tdp \injects \lkt
$$

which is unique up to $\Orth(\lkt)$.
In particular, this yields an embedding

$$
\begin{aligned}
\generators{2} \oplus U(2) \oplus E_8(2) &\injects U \oplus U(2) \oplus E_8^2 \\
(h,x,y) & \mapsto (\tilde e + \tilde f, x, y, y)
\end{aligned}
$$

and thus an inclusion of type IV period domains $\bD(T_\Co)\injects\bD(\tdp)$.
The three matrices, in the standard basis of the marking of @thm:theta-co-coordinates, are displayed later in the book.
:::

::: {.proof}

The displayed map is isometric on each summand: on $\generators{2}$ as in @lem:primitive_embedding_eta, on $U(2)$ as the identity, and on $E_8(2)$ because $(y,y)^2 = 2y^2$ in $E_8\oplus E_8$.
Its cokernel is $U/\bZ(\tilde e+\tilde f)\oplus(E_8\oplus E_8)/\theset{(y,y)}$.
The first summand is $\bZ$ by @lem:primitive_embedding_eta, and $(a,b)\mapsto a-b$ identifies the second with $E_8$.
The cokernel is torsion-free, so the map is primitive by @prop:primitive-characterization.

For uniqueness, by [@AEGS25 Lem. 2.4] it suffices to show uniqueness of $\sen \injects S_{\Co}$, i.e.

$$
E_{10}(2) \injects \generators{-2}\oplus E_{10}(2)
,
$$

or equivalently by untwisting,

$$
E_{10} \injects \generators{-1}\oplus E_{10}
.
$$

This embedding is unique because $E_{10} = U \oplus E_8$ is unimodular.
For a primitive embedding $\iota\colon E_{10}\injects L$, @prop:unimodular-splits gives $L\isoto E_{10}\perp E_{10}^{\perp L}$.
By @cons:embedding-gluing-data, its gluing datum is the graph of an isometry between a subgroup of $A_{E_{10}}$ and a subgroup of $A_{E_{10}^{\perp L}}$; since $A_{E_{10}}=0$, the datum is trivial and the embedding is determined by the isometry class of the complement.
Similarly, by [@Nik80 Cor. 1.5.2, Thm. 3.6.3], the homomorphism $\Orth(\lkt)\to \Orth(T_\Co)$ is surjective.
:::

::: {.lemma #lem:locally_closed_embedding_BB title="Extension of an equivariant period-domain map"}

Let an isometric lattice inclusion induce a holomorphic map of connected type IV domains. If the map is equivariant for the chosen arithmetic groups, the induced map of quotients extends uniquely to a morphism of their Baily--Borel compactifications.
:::

::: {.proof}

The map on quotients has a holomorphic lift, namely the given inclusion of domains. Apply [@KK72, §5, Thm. 2] on the identity components of the transformation groups. For a finite extension of the arithmetic groups preserving the chosen domains, pass first to compatible normal subgroups in the identity components. Uniqueness on the dense interior makes the extension equivariant under the finite quotient, so it descends. The compactifications are projective, hence the holomorphic extension is algebraic.
:::

## The groups of the Coble lattice

::: {.definition #def:gamma-co-groups title="Arithmetic and universal monodromy groups" defines="$\delta$; $\Gamma_\En$; $\Gamma^K_\En$; $\gent$; $\Gamma_\Co$; $\fco$; $\Gamma^{\mathrm{un}}_\Co$; $F^{\mathrm{un}}_\Co$; $\widetilde\Orth^+(T_\Co)$; $R_\Gamma$; $\Gamma_{\Co,2}$; $F_{\Co,2}$"}

Use $T_\Co=\generators{h}\perp E_{10}(2)$ and $T_\En=U\perp E_{10}(2)$ from @lem:primitive_embedding_eta. Put $\delta=\tilde e-\tilde f$, so $\delta^{\perp T_\En}=\eta(T_\Co)$ and
$T_\En=(T_\Co\perp\ZZ\delta)_H$ with
$H=\generators{(h/2,\delta/2)}$.
For either lattice $T$, let $\Omega_T$ be the full type-IV domain and $D_T^+=\bD(T)$ the chosen component. The group $\Orth^+(T)$ is its stabilizer in $\Orth(T)$; $\widetilde\Orth(T)=\ker(\Orth(T)\to\Orth(q_T))$, and
$\widetilde\Orth^+(T)=\widetilde\Orth(T)\cap\Orth^+(T)$.

The Enriques arithmetic groups used here are
$$
\Gamma_\En=\widetilde\Orth^+(T_\En),\qquad
\Gamma^K_\En=\Orth(T_\En),\qquad
\gent=\rho_{T_\En}^{-1}\bigl(\Orth(q_{U(2)})\times\Orth(q_{E_8(2)})\bigr),
$$
where the two factors preserve the displayed discriminant summands of $T_\En$. The first notation is the book's stable-group convention. The second is the group denoted $\Gamma_\En$ in [@AEGS25, Definition 2.6]; the third is that source's degree-two group, with its description in [@Ste91, Proposition 2.7]. On a single period component their acting groups are $\Gamma_\En$, $\Orth^+(T_\En)$ and $\gent^+=\gent\cap\Orth^+(T_\En)$, respectively.

1. Let $p:\mathcal X\to\mathcal K^{\mathrm{an}}$ be the universal K3 family of @def:coble-moduli-functor, with its universal deck involution $\iota$. Set
   $$
   \bT=\ker\bigl(\iota^*+\id:R^2p_*\underline{\ZZ}\to R^2p_*\underline{\ZZ}\bigr).
   $$
   Choose a base object and an isometry of its stalk with $T_\Co$ carrying its period into $D_{T_\Co}^+$. The universal geometric group is
   $$
   \Gamma_\Co=\operatorname{im}\bigl(\pi_1(\mathcal K^{\mathrm{an}})
   \longrightarrow\Orth(T_\Co)\bigr).
   $$
   A change of base marking conjugates this subgroup. For a specified family $B\to\mathcal K^{\mathrm{an}}$, $\Gamma_\Co(B)$ is the image of $\pi_1(B)$ under the induced representation. The symbols $B,\bar B$ in the plane-model computations refer to the presentations of @def:coble-family-unpolarized. Put $F_\Co=\fco=D_{T_\Co}^+/\Gamma_\Co$.
2. Put $\Gamma_\Co^{\mathrm{un}}=\Orth(T_\Co)$ and
   $$
   F_\Co^{\mathrm{un}}=\Omega_{T_\Co}/\Orth(T_\Co).
   $$
   These symbols specify an arithmetic quotient; they do not define a surface or cover stack.
3. The stable positive Coble group is
   $$
   \widetilde\Orth^+(T_\Co)=\Orth^+(T_\Co)\cap\ker\bar\rho,
   \qquad \bar\rho:\Orth(T_\Co)\to\Orth(q_{T_\Co}).
   $$
4. For a subgroup $\Gamma\leq\Orth(T_\En)$, restriction to $\delta^\perp$ defines the image
   $$
   R_\Gamma=\operatorname{im}\bigl(
   \operatorname{Stab}_\Gamma(\delta)
   \xrightarrow{\ \mathrm{res}_{\delta^\perp}\ }\Orth(T_\Co)\bigr).
   $$
   This is an arithmetic restriction group when $\Gamma$ is one of the three Enriques groups above; it is not a definition of geometric Coble monodromy.
5. On the classical degree-two cover stack
   $\mathcal K_2^{\mathrm{an},\mathrm{cl}}=\mcM_{\Co,2}$
   of @def:coble-family-degree-two, pull back $\bT$ and define
   $$
   \Gamma_{\Co,2}=\operatorname{im}\bigl(
   \pi_1(\mathcal K_2^{\mathrm{an},\mathrm{cl}})
   \longrightarrow\Orth(T_\Co)\bigr),\qquad
   F_{\Co,2}=D_{T_\Co}^+/\Gamma_{\Co,2}.
   $$

For any of these groups acting on the chosen component, its projective image is
$\operatorname P\Gamma=\operatorname{im}(\Gamma\to\operatorname{PO}(T))$.
The image, rather than the integral group, acts effectively on period lines.
:::

::: {.definition #def:coble-marking-change-group title="Changes of a K3 involution marking" defines="Coble marking-change group; $\Gamma_\rho$; $\Gamma_\rho^+$"}

Fix the primitive eigensublattices $M=S_\Co$ and $T=T_\Co$ in the unimodular K3 lattice $\Lambda$, and the involution $\rho$ restricting to $\id_M$ and $-\id_T$. The @term:def:coble-marking-change-group is
$$
\Gamma_\rho=\operatorname{Cent}_{\Orth(\Lambda)}(\rho),\qquad
\Gamma_\rho^+=\{g\in\Gamma_\rho:g|_T(D_T^+)=D_T^+\}.
$$
For fixed ramification and quasi-polarization labels $\alpha,h_M\in M$ of @thm:gamma-co-is-the-stack-monodromy, the corresponding marking-change group is
$\operatorname{Stab}_{\Gamma_\rho^+}(\alpha,h_M)$.
Fixing an invariant marking instead means requiring $g|_M=\id_M$. These are groups of changes of markings on the fine marked family of @thm:coble-atlas; their restriction images on $T$ and their actual monodromy images are compared in @thm:gamma-co-is-the-stack-monodromy and @cor:coble-invariant-marking-monodromy.
:::

::: {.remark #rmk:gamma-co-groups-comparisons title="How arithmetic restrictions and universal VHS groups compare"}

The Enriques root embedding induces the arithmetic mirror restriction of @prop:coble-enriques-maps-and-the-vhs. It does not restrict the universal smooth Enriques family to a boundary of smooth Coble covers. The universal integral anti-invariant VHS is defined on the cover stack $\mathcal K^{\mathrm{an}}$, and its unmarked image is $\Orth^+(T_\Co)$; the relative-Picard degree-two cover stack has image $R_{\gent}\cap\Orth^+(T_\Co)$ (@thm:gamma-co-is-the-stack-monodromy). Only the projective period data descend to the bare surface stacks, since the deck involution acts as $-\id$ on this integral local system (@prop:coble-cover-vhs-rigidification). The stable positive group is the image with an invariant-lattice marking in the stated component of @cor:coble-invariant-marking-monodromy. The projective images of the chosen plane-model families and their independent integral sign question are @thm:gamma-co-is-stable.

Full and component-preserving arithmetic groups are related by their domain actions:
$$
\Omega_{T_\Co}/\Orth(T_\Co)\cong
D_{T_\Co}^+/\Orth^+(T_\Co)
$$
(@lem:period-quotient-full-domain). This does not assert an isomorphism $\Orth(T_\Co)\cong\Orth^+(T_\Co)$; the latter is the index-two subgroup preserving the chosen component. A tilde imposes the separate condition of trivial discriminant action. The unmarked polarized denominators of [@GH15, §3, (5) and Theorem 3.2] are inverse images of the allowed action on the polarization lattice under discriminant gluing, followed by intersection with the positive group; they need not be the stable group. The same distinction is essential here. No equality of the groups above identifies an actual Coble stack with its separated arithmetic period quotient (@thm:coble-chamber-stack-presentations).
:::

::: {.remark #rmk:gamma-co-stable title="The stable-group conjecture for the unmarked stack is false"}
The conjecture was $\Gamma_\Co=\widetilde\Orth^+(T_\Co)$ (research#780). The monodromy of the universal anti-invariant local system over the actual cover-retaining stack is instead $\Gamma_\Co=\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy, proved by fixed-chamber paths in the genuine marked moduli. The positive group maps onto the discriminant group (@thm:two-elementary-surjectivity and the component-reversing reflection in the discriminant kernel of @prop:gamma-co-reflective-set(2)), whose order is $46\,998\,591\,897\,600$ (@prop:coble-discriminant-group). In particular the two groups are unequal. The separate question $\Gamma_\Co(B)=\widetilde\Orth^+(T_\Co)$ for a chosen labelled plane-model presentation is not settled by this result.
:::

::: {.remark #rmk:gamma-co-nodal-pair-proposal title="The $(-4)$-reflection: what is computed, and the three inputs that are missing"}

The lattice half of a refutation of @rmk:gamma-co-stable is computed and stands, and by @thm:gamma-co-is-stable its hypothesis does not hold on the labelled base: if the nodal-pair element $w_\delta w_{\delta'}$ were a monodromy element of the family, then its action on $T_\Co$ would be the reflection $s_e$ in the class $e=\delta-\delta'$ of square $-4$ (`computations/reports/smwo_direct-period.md`, Theorem E, and the re-derivation in `computations/reports/coble_658-nodal-pair-refutation-probe-run.txt`), and every such reflection is an integral isometry of $T_\Co$ lying in $\Orth^+(T_\Co)$ and outside $\discriminantkernel{T_\Co}$ (@prop:gamma-co-reflective-set(3)). If that element is in $\Gamma_\Co$, then $\Gamma_\Co\not\subseteq\widetilde\Orth^+(T_\Co)$, the $\Gamma_\Co$ form of @prop:gamma-co-strong-lifting fails, and the cusp counts of $\fco$ are not those of the stable quotient.

Three inputs are missing, and none of them is a proved statement of this book:

1. the local monodromy of a degeneration acquiring two ordinary nodes at once as the product of the two commuting Picard--Lefschetz reflections: no printed statement in `tmp/sources` supplies it, and the record's citation of `.ultramath/smw0o7jbf/m5/A20-direct-period-theorem.md` §6.1(b) points outside main;
2. that the one-node family is a family of Coble surfaces *in the moduli space whose monodromy is $\Gamma_\Co$*. The members themselves are not the difficulty: a one-node member is a singular Coble quotient in the book's sense, a K3 with one $A_1$ point quotiented by an involution that fixes that point and is otherwise free in codimension one, and its resolution is the resolved Coble surface of @def:resolved-coble, "the object traditionally called a classical Coble surface". What is missing is the moduli identification: [@DK13, Prop. 3.2] is about the *classical* ten-node construction --- "In this note we will restrict ourselves to these classical examples" --- so it places that construction in $\bD(N)/\Orth(N)$ and says nothing about whether the one-node members lie in the same open subset;
3. that the monodromy of the family over that base is contained in $\Gamma_\Co$, which is functorial once 2 holds and is not otherwise known.

There is a reason, not only a gap, behind the second of these, and it points at where a witness would have to live. In the classical model of [@DK13, §3] the Coble surface is the blow-up of $\PP^2$ at the ten nodes of a sextic, the double cover $X$ carries the divisors $E_0,\dots,E_{10}$, and their classes $e_0,\dots,e_{10}$ generate $M_X\cong\generators{2}\oplus\generators{-2}^{\oplus10}$, with $T_\Co = M_X^\perp$ (@prop:coble-transcendental). A class of $M_X$ is orthogonal to $T_\Co$, so its reflection acts as the identity on $T_\Co$. That does not settle the question, and the reason is worth stating, because the first reading of it is wrong: the classes $e_0,\dots,e_{10}$ are algebraic on every member, so they are not vanishing classes. A vanishing class must be orthogonal to $\Pic(\widehat X_b)$, hence lies in $T_\Co$ --- which is why the discriminant of the period map is described by classes of $T_\Co$ (@prop:monodromy-contains-root-reflections), not by the $e_i$. What the computation above says is therefore only that the $M_X$-part of the monodromy is invisible on $T_\Co$; it does not say that a $(-4)$-class of $T_\Co$ fails to arise, and a witness for $\Gamma_\Co\not\subseteq\widetilde\Orth^+(T_\Co)$ is neither produced nor excluded by it.

The actual universal group is now computed by @thm:gamma-co-is-the-stack-monodromy: in particular each integral negative-norm reflection of $T_\Co$ is realized by a stack loop because it preserves the positive period component. This does not identify that loop with a local meridian of a chosen one- or two-node degeneration. Such an identification requires an actual family, its smoothing parameters and its integral transport; [@Voi07, Theorem 3.16] computes transport for a specified ordinary-double-point smoothing. The meridian question for a specified effective presentation, including its central sign, remains distinct (@lem:d2-vanishing-reflections and @qst:gamma-co-sign-is-realised). In particular a $(-4)$ reflection with nontrivial discriminant action cannot occur in the labelled plane-family image, independently of the existence of such a degeneration. [@DK13, Prop. 3.2] supplies the classical coarse period assignment, not this integral transport. The stable-group conjecture for the unmarked stack is refuted without requiring any of these meridian hypotheses.
:::
