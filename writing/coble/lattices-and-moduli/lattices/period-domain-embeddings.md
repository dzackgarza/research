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

::: {.definition #def:gamma-co-groups title="The groups of the Coble lattice" defines="$\delta$; $\Gamma_\En$; $\Gamma^K_\En$; $\gent$; $\Gamma_\Co$; $\fco$; $\Gamma^{\mathrm{un}}_\Co$; $F^{\mathrm{un}}_\Co$; $\widetilde\Orth^+(T_\Co)$; $R_\Gamma$; $\Gamma_{\Co,2}$; $F_{\Co,2}$"}
$T_\Co$ is the lattice $N$ of [@DK13, (3.6)], $N = \generators{2}\oplus E(2)$ with $E(2) = U(2)\oplus E_8(2)$; in the notation of @lem:primitive_embedding_eta it is $\generators{h}\oplus E_{10}(2)$. Let $\delta\definedas\tilde e-\tilde f$, a $(-2)$-vector of $T_\En$ with $\delta^{\perp T_\En} = \eta(T_\Co)$; then $T_\En = (T_\Co\perp\ZZ\delta)_H$ is the overlattice glued along $H = \generators{(h/2,\,\delta/2)}$ (@lem:primitive_embedding_eta, @def:gluing-datum-of-a-pair).

Three groups act on $\bD(T_\En)$: the stable group $\Gamma_\En\definedas\widetilde\Orth^+(T_\En) = \Orth^+(T_\En)\intersect\discriminantkernel{T_\En}$; the group $\Gamma^K_\En\definedas\Orth(T_\En)$, which is the group that [@AEGS25, Def. 2.6] writes $\Gamma_\En$; and $\gent = \rho^{-1}(M)$, with $M$ the summand-preserving subgroup of $\Orth(A_{T_\En},q)$ [@AEGS25, Def. 2.6; @Ste91, Prop. 2.7].

1. $\Gamma_\Co\leq\Orth(T_\Co)$ is the monodromy group of the variation of Hodge structure on the universal family over the moduli stack $\mcM_\Co$ of Coble surfaces (@def:coble-moduli-functor, @lem:coble-moduli-functor-stack): the image of the monodromy representation (@def:transport-and-monodromy) of the local system of lattices with fibre $T_\Co$ (@def:local-system-of-lattices) of that variation under $\pi_1(\mcM_\Co)$. A monodromy group is a property of the VHS on the universal family over the stack; it is not the monodromy of a chosen family, and no chosen family replaces it. A parameter space $B'$ carrying a family, with its map to $\mcM_\Co$, pulls the system back, and the monodromy of the pulled-back system is the image of $\pi_1(B')$ under the composite (@lem:coble-family-base-change); that image equals $\Gamma_\Co$ precisely when the composite has full image; surjectivity on the fundamental group is sufficient but not necessary. The presentation used for the computations of this section is @def:coble-family-unpolarized: its labelled base $B$ carries the family and the local system of @lem:d2-unpolarised-family and @lem:d2-local-system, over which the eleven classes are global sections (@lem:d2-local-system(2)); write
$$\Gamma_\Co(B)\definedas\rho\qty{\pi_1(B,s)}$$
for the monodromy of that presentation, and $\Gamma_\Co(\bar B)$ for that of the unlabelled base, which carries the same family and a larger group, base 1. being a coarse space with no family (@lem:d2-local-system(4), @rmk:d2-what-is-open(1)). The two groups are compared by the map $\pi_1(B)\to\pi_1(\mcM_\Co)$ induced by the presentation, and they have distinct images by @thm:gamma-co-is-the-stack-monodromy and @thm:gamma-co-is-stable. Put $\fco\definedas\bD(T_\Co)/\Gamma_\Co$.
2. $\Gamma^{\mathrm{un}}_\Co\definedas\Orth(T_\Co)$, with $F^{\mathrm{un}}_\Co\definedas\bD(T_\Co)/\Orth(T_\Co)$: the moduli space $M_\Co$ of Coble surfaces is isomorphic to an open subset of $\bD(N)/\Orth(N)$ [@DK13, Prop. 3.2].
3. The stable group
$$
\widetilde\Orth^+(T_\Co) = \Orth^+(T_\Co)\intersect\ker\bar\rho,
$$
$\bar\rho$ being the discriminant representation (@def:discriminant-rep) of $T_\Co$ and $\ker\bar\rho$ the group $\ker\bigl(\Orth(L)\to\Orth(A_L)\bigr)$ of [@DK13, (2.1)].
4. For $\Gamma$ one of $\Gamma_\En$, $\Gamma^K_\En$, $\gent$, the restricted stabilizer (@def:group-orbit)
$$
R_\Gamma\definedas \text{the image of } \Stab_{\Gamma}(\delta) \text{ in } \Orth(\delta^{\perp T_\En}) = \Orth(T_\Co).
$$
5. $\Gamma_{\Co,2}\leq\Orth(T_\Co)$ is the monodromy group of the VHS of the universal classical numerical degree-$2$ Coble stack $\mcM_{\Co,2}$ of @thm:coble-chamber-stack-presentations(2): the image of the monodromy representation (@def:transport-and-monodromy) of the local system of lattices with fibre $T_\Co$ (@def:local-system-of-lattices) of the family of Coble surfaces carrying a degree-$2$ numerical polarization (@def:coble-polarization-classes); the family, with its objects, its base and its period map, is @def:coble-family-degree-two. It is defined from the universal stack and equals $R_{\gent}\cap\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy; this does not identify the stack with the period quotient stack. Put $F_{\Co,2}\definedas\bD(T_\Co)/\Gamma_{\Co,2}$.

A statement about a quotient of $\bD(T_\Co)$ names the group it uses; in particular every count of cusps names its group.
:::

::: {.remark #rmk:gamma-co-groups-comparisons title="How the arithmetic restrictions and the actual VHS groups compare"}
The Enriques root embedding induces the arithmetic mirror restriction of @prop:coble-enriques-maps-and-the-vhs. It does not restrict the universal smooth Enriques family to a boundary of smooth Coble covers. The actual universal Coble VHS pulls back K3 cohomology from the K3 stack and takes the integral anti-invariant subsystem. Its unmarked image is $\Orth^+(T_\Co)$, and its numerical degree-two image is $R_{\gent}\cap\Orth^+(T_\Co)$, by @thm:gamma-co-is-the-stack-monodromy. The stable positive group is the invariant-marked image in the stated component of @cor:coble-invariant-marking-monodromy. The projective images of the chosen plane-model families and the independent integral sign question are @thm:gamma-co-is-stable. None of these images identifies the actual stack with a separated period quotient stack, by @thm:coble-chamber-stack-presentations.
:::

::: {.remark #conj:gamma-co-stable title="The stable-group conjecture for the unmarked stack is false"}
The conjecture was $\Gamma_\Co=\widetilde\Orth^+(T_\Co)$ (research#780). The monodromy of the universal anti-invariant local system over the actual cover-retaining stack is instead $\Gamma_\Co=\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy, proved by fixed-chamber paths in the genuine marked moduli. The positive group maps onto the discriminant group (@thm:two-elementary-surjectivity and the component-reversing reflection in the discriminant kernel of @prop:gamma-co-reflective-set(2)), whose order is $46\,998\,591\,897\,600$ (@prop:coble-discriminant-group). In particular the two groups are unequal. The separate question $\Gamma_\Co(B)=\widetilde\Orth^+(T_\Co)$ for a chosen labelled plane-model presentation is not settled by this result.
:::

::: {.remark #rmk:gamma-co-nodal-pair-proposal title="The $(-4)$-reflection: what is computed, and the three inputs that are missing"}

The lattice half of a refutation of @conj:gamma-co-stable is computed and stands, and by @thm:gamma-co-is-stable its hypothesis does not hold on the labelled base: if the nodal-pair element $w_\delta w_{\delta'}$ were a monodromy element of the family, then its action on $T_\Co$ would be the reflection $s_e$ in the class $e=\delta-\delta'$ of square $-4$ (`computations/reports/smwo_direct-period.md`, Theorem E, and the re-derivation in `computations/reports/coble_658-nodal-pair-refutation-probe-run.txt`), and every such reflection is an integral isometry of $T_\Co$ lying in $\Orth^+(T_\Co)$ and outside $\discriminantkernel{T_\Co}$ (@prop:gamma-co-reflective-set(3)). If that element is in $\Gamma_\Co$, then $\Gamma_\Co\not\subseteq\widetilde\Orth^+(T_\Co)$, the $\Gamma_\Co$ form of @prop:gamma-co-strong-lifting fails, and the cusp counts of $\fco$ are not those of the stable quotient.

Three inputs are missing, and none of them is a proved statement of this book:

1. the local monodromy of a degeneration acquiring two ordinary nodes at once as the product of the two commuting Picard--Lefschetz reflections: no printed statement in `tmp/sources` supplies it, and the record's citation of `.ultramath/smw0o7jbf/m5/A20-direct-period-theorem.md` §6.1(b) points outside main;
2. that the one-node family is a family of Coble surfaces *in the moduli space whose monodromy is $\Gamma_\Co$*. The members themselves are not the difficulty: a one-node member is a singular Coble quotient in the book's sense, a K3 with one $A_1$ point quotiented by an involution that fixes that point and is otherwise free in codimension one, and its resolution is the resolved Coble surface of @def:resolved-coble, "the object traditionally called a classical Coble surface". What is missing is the moduli identification: [@DK13, Prop. 3.2] is about the *classical* ten-node construction --- "In this note we will restrict ourselves to these classical examples" --- so it places that construction in $\bD(N)/\Orth(N)$ and says nothing about whether the one-node members lie in the same open subset;
3. that the monodromy of the family over that base is contained in $\Gamma_\Co$, which is functorial once 2 holds and is not otherwise known.

There is a reason, not only a gap, behind the second of these, and it points at where a witness would have to live. In the classical model of [@DK13, §3] the Coble surface is the blow-up of $\PP^2$ at the ten nodes of a sextic, the double cover $X$ carries the divisors $E_0,\dots,E_{10}$, and their classes $e_0,\dots,e_{10}$ generate $M_X\cong\generators{2}\oplus\generators{-2}^{\oplus10}$, with $T_\Co = M_X^\perp$ (@prop:coble-transcendental). A class of $M_X$ is orthogonal to $T_\Co$, so its reflection acts as the identity on $T_\Co$. That does not settle the question, and the reason is worth stating, because the first reading of it is wrong: the classes $e_0,\dots,e_{10}$ are algebraic on every member, so they are not vanishing classes. A vanishing class must be orthogonal to $\Pic(\widehat X_b)$, hence lies in $T_\Co$ --- which is why the discriminant of the period map is described by classes of $T_\Co$ (@prop:monodromy-contains-root-reflections), not by the $e_i$. What the computation above says is therefore only that the $M_X$-part of the monodromy is invisible on $T_\Co$; it does not say that a $(-4)$-class of $T_\Co$ fails to arise, and a witness for $\Gamma_\Co\not\subseteq\widetilde\Orth^+(T_\Co)$ is neither produced nor excluded by it.

On the reading using the descended local system of base 1 the conclusion of this paragraph follows from @thm:gamma-co-is-full, given the two inputs that theorem names, because $\Gamma^{\mathrm{desc}}_\Co=\Orth^+(T_\Co)$ contains $s_e$ for every primitive $e$ of square $-4$; the three inputs below are what a proof needs for a base whose monodromy is not already the full group. What would settle that case is a loop of the Coble moduli, or a degeneration of it, whose monodromy is computed to be $s_e$; no such computation exists in this repository on main.

The question can be put without either model, and then it is a question about divisors. The period domain is $\bD(T_\Co)$ and the Picard rank of a member jumps exactly on the Heegner divisors $\delta^\perp$ of $T_\Co$. The local monodromy of a loop around such a divisor is the reflection $s_\delta$, and that identification is an input, not a result of this book: @prop:monodromy-contains-root-reflections takes it as its hypothesis ("suppose that for every class $\delta$ of square $-2$ the meridian of $\delta^\perp$ [is $s_\delta$]"), and the only statement of the phenomenon here is @cons:lefschetz-periods, a construction with no printed source. Everything below is conditional on it. By @prop:gamma-co-reflective-set, $s_\delta$ lies in $\widetilde\Orth^+(T_\Co)$ exactly when $\delta^2 = -2$: for $\delta^2 = -4$ it lies in $\Orth^+$ and outside the discriminant kernel, and for $\delta^2 = 2$ or $4$ it lies outside $\Orth^+$ altogether. Two hypotheses make that an equivalence, and neither is proved here; where each stands is worth stating, because they are not equally close.

*(PL)* is cited, not assumed: [@Voi07, Thm. 3.16] states the Picard--Lefschetz formula $T(\alpha)=\alpha+\epsilon_n\langle\alpha,\delta\rangle\delta$, which for a surface is the reflection in the vanishing class $\delta$. The unipotent Kulikov transform $T=\exp(N)$ of a semistable degeneration (Alexeev--Engel, arXiv:2208.10383v2, §6) is a different statement and is not what this step uses.

*(MG)* is where the work is, and it splits cleanly into a part that follows from the published statement and a part that does not. [@DK13, Prop. 3.2] gives exactly one thing about the image: $\mathcal M_{Co}$ is isomorphic to an open subset of $\bD(N)/\Orth(N)$ with $N=T_\Co$, the isomorphism being the period map, hence open and injective (Torelli). It says nothing about the complement.


The argument using the descended local system of @thm:gamma-co-is-full below uses neither (PL) nor (MG), but has its own two inputs. What remains of the two-way form is the one direction that route does not cover --- a met divisor of square $-4$ would give an element outside $\widetilde\Orth^+(T_\Co)$ even if the moduli identification failed. Neither model decides this from what is printed. [@DK13, Prop. 3.2] says that the moduli space is an open subset of $\bD(N)/\Orth(N)$ with $N=T_\Co$, which constrains no Heegner divisor; the sentence after it says that the quotient of the $(-2)$-Heegner divisor of the Enriques period domain is birationally the same moduli space, which places it inside one. The two are consistent because both are birational statements about a $9$-dimensional space; what they do not say is which Heegner divisors of $T_\Co$ its boundary meets. That is the question item 1e reduces to.
:::
