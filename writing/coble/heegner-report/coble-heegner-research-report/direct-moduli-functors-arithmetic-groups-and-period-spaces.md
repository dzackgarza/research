# Direct moduli functors, arithmetic groups, and period spaces {#sec-moduli-groups}

## The resolved-cover moduli problem {#sec-cover-moduli}

The surface target is the functor of @def:coble-surface-family, with the chosen degree-two variant of @def:coble-family-degree-two where stated. The auxiliary direct construction retains further cover and involution data. The next two definitions fix those data on the one-node open locus over locally Noetherian complex schemes; they do not define all smooth Coble surfaces, and their relationship is @prob:cover-singular-equivalence.

::: {.definition #def:resolved-coble-cover-tuple title="Coble K3 covers with a second involution and a contraction" defines="$\mathfrak R_2$"}
Consider the groupoid over $B$ whose objects consist of an object $(q:X\to S,h_S)$ of $\mathcal K_2(B)$, a second involution $j\in\operatorname{Aut}_B(X)$, and a projective contraction $c:X\to X^\sharp$ over $B$ with the following properties. Write $\iota=\iota_{\Co}$ for the cover involution, $E$ for its ramification divisor and $h=q^*h_S$.

1. $X\to B$ is a smooth proper K3 family. The involutions $j$ and $\iota$ commute, $j^*$ is $-1$ on each fibre's holomorphic two-form, and $j^*h=h$. The divisorial fixed locus $R_X$ of $j$ is a relative effective Cartier divisor flat over $B$.
2. $X^\sharp\to B$ is flat and projective. On every geometric fibre, $c$ is the contraction of $E$ to one $A_1$ point and is an isomorphism elsewhere; no other ADE singularities are included in this definition.
3. The morphism $c$ is equivariant for both involutions, and $h$ is the pullback of a relatively ample class in $\operatorname{Pic}_{X^\sharp/B}(B)$. Thus the prescribed contraction exists in the family, rather than being inferred from fibrewise intersection numbers.
4. The induced involution on $S=X/\langle\iota\rangle$ preserves $h_S$ and its branch divisor.

Arrows are Cartesian isomorphisms of the families commuting with $q$, $c$, $\iota$ and $j$ and carrying $h_S$ and the indicated divisors to their counterparts. Pullback gives the functor on bases. A relative Picard class is the chosen polarization datum; a representing line bundle is additional data. Let $\mathfrak R_2$ denote the fppf stackification of this groupoid.
:::

The symbols $\iota_{\mathrm{dP}}$ and $\mch$ in the calculations below refer to $j$ and $h$. A marked object's chamber $\mcc$ is the image of its actual ample cone under that marking; its closure is the marked nef cone. This chamber is determined by the surface and the marking. Extra markings are defined in @def:coble-marking-change-group. Forgetting $j$, $c$ and a marking gives maps to the corresponding cover problem, whose essential images must be determined. In particular, an integral lattice involution need not be induced by an automorphism of a given surface (@cor:no-del-pezzo-involution-coble-cover).

## The singular-pair moduli problem {#sec-singular-moduli}

::: {.definition #def:coble-contracted-polarized-family title="Contracted Coble surfaces with an ample relative class" defines="$\mathcal V_2$; $\mathcal V_2^{\mathrm{one}}$"}

Over locally Noetherian complex schemes, let $\mathcal V_2$ be the fppf stackification of the following groupoid. An object over $B$ is $(g:Z\to B,a^\sharp)$, where $g$ is flat and projective with normal rational geometric fibres. Each fibre has exactly one singularity of type $\frac14(1,1)$, may have additional Du Val singularities, and is smooth elsewhere. Require the relative reflexive canonical powers to be flat over $B$ and to commute with arbitrary base change, require $\omega_{Z/B}^{[2]}$ to be invertible, and require $\omega_{Z_b}^{[2]}\simeq\mathcal O_{Z_b}$ for every geometric $b$. The datum
$$
a^\sharp\in\operatorname{Pic}_{Z/B}(B)
$$
is relatively ample, in the sense of @def:coble-ample-family, and has square two on every geometric fibre. Arrows are Cartesian isomorphisms preserving the relative Picard class; pullback is base change.

The subfunctor $\mathcal V_2^{\mathrm{one}}$ permits no additional Du Val singularities. Neither functor retains an involution, a fixed-locus divisor, a canonical cover, a simultaneous resolution, a marking, a line-bundle representative, or a trivialization of $\omega^{[2]}$. These are the bare polarized targets underlying the next pair definition. The global canonical-power and family conditions are imposed explicitly; they are not consequences of the local $\frac14(1,1)$ singularity (research#841).
:::

::: {.definition #def:singular-coble-pair-tuple title="Polarized log Enriques pairs with an involution" defines="$\mathfrak S_2$"}
Consider the groupoid over $B$ whose objects are $(g:V^\sharp\to B,h^\sharp,\tau,R^\sharp)$ with the following properties.

1. The polarized family $(g,h^\sharp)$ is an object of $\mathcal V_2^{\mathrm{one}}$ of @def:coble-contracted-polarized-family.
2. In particular $h^\sharp$ is a relatively ample relative Picard section of square two. It need not have a chosen representative on the total space.
3. The element $\tau\in\operatorname{Aut}_B(V^\sharp)$ is an involution preserving $h^\sharp$. Its divisorial fixed locus $R^\sharp$ is a relative effective $\mathbb Q$-Cartier divisor, flat over $B$, relatively ample, with $(R_b^\sharp)^2=8$.
4. For a fixed sufficiently small rational $\epsilon>0$, the pair $(V^\sharp,\epsilon R^\sharp)$ is a family of KSBA stable pairs: the geometric fibres are klt and $K_{V^\sharp/B}+\epsilon R^\sharp$ is relatively ample, with the reflexive log-canonical powers satisfying the Kollár base-change condition.

Arrows are Cartesian isomorphisms preserving the class, involution and divisor. Let $\mathfrak S_2$ denote the fppf stackification. A global canonical cover, its deck automorphism, a simultaneous resolution, a marking and a trivialization of $\omega^{[2]}$ are not part of this datum.

Forgetting $\tau$ and $R^\sharp$ defines $\mathfrak S_2\to\mathcal V_2^{\mathrm{one}}$. Its image and fibres are part of @prob:cover-singular-equivalence; the extra data are not presumed to exist or to be recoverable on every bare polarized surface.
:::

::: {.definition #def:coble-resolution-correspondence title="The smooth and contracted polarization correspondence" defines="$\mathfrak{Res}_2$"}

Let $\mathfrak{Res}_2$ be the fppf stackification of the groupoid whose objects over $B$ are $(S,h)\in\mathcal C_2(B)$, $(Z,a^\sharp)\in\mathcal V_2(B)$, and a projective $B$-morphism $\mu:S\to Z$ whose geometric fibres are minimal resolutions and for which $h=\mu^*a^\sharp$ in $\operatorname{Pic}_{S/B}(B)$. Arrows are pairs of isomorphisms preserving both relative classes and commuting with $\mu$; pullback is Cartesian base change. Forgetting one side gives
$$
\mathcal C_2\longleftarrow\mathfrak{Res}_2\longrightarrow\mathcal V_2.
$$
Here $\mu$ contracts the entire noncrepant anti-bicanonical boundary; any other components it contracts are crepant ADE configurations, retained separately by @thm:coble-log-enriques-resolution. Existence of an object above either prescribed endpoint is not built into the endpoint's definition. It is the relative semiampleness, descent and simultaneous-resolution question of @qst:coble-relative-degree-two-polarization and @prob:cover-singular-equivalence. The global relation $\omega_{Z_b}^{[2]}\simeq\mathcal O_{Z_b}$ remains essential even after the local singularity types are imposed.
:::

::: {.problem #prob:cover-singular-equivalence title="The resolved-cover and contracted-pair comparison in families"}
Construct the contraction-and-quotient map on the locus of $\mathfrak R_2$ whose quotient has the properties of $\mathfrak S_2$. Determine its essential image, prove the required relative contraction and canonical-cover statements, and identify the inverse construction with its precise gerbe and simultaneous-resolution data. In particular, determine whether deck rigidification of this locus is equivalent to $\mathfrak S_2$, or what additional data and locus restrictions are necessary. The comparison must respect arbitrary base change and isomorphism sheaves, including stabilizers.

Then compare these functors with $\mathcal C_2$ and $\mathcal K_2$: characterize exactly when the auxiliary involution and contraction exist, and determine their forgetting maps. The fibrewise local $\frac14(1,1)$ calculation supplies none of these family assertions. A raw equivalence that forgets the cover's deck subgroup cannot be fully faithful, since that nontrivial automorphism maps to the identity; @prop:coble-cover-root-gerbe gives the corresponding rigidification for the smooth branch-pair problem. These are the original geometric comparison obligations of research#666, with the necessary inertia correction made explicit.

For the bare contracted target, determine the images and fibres of both projections of $\mathfrak{Res}_2$, including the existence and uniqueness of the relative contraction and simultaneous resolution, the necessary base changes, and the maps on isomorphism sheaves. Determine separately the image and fibres of $\mathfrak S_2\to\mathcal V_2^{\mathrm{one}}$: when do the extra involution and fixed divisor exist, and when can they be recovered from $(Z,a^\sharp)$? Compare the one-node locus with the wider $\mathcal V_2$ admitting additional Du Val points, and determine their actual geometric period images. Neither the direct one-node construction nor its arithmetic group may be used to redefine the full contraction target.
:::

## Four arithmetic groups that must not be conflated {#sec-four-groups}

Fix an embedded root $\alpha\in T_{\mathrm{En}}$ and put $T_{\Co}=\alpha^\perp$.
There are at least four natural groups.

::: {.definition #def:unpolarized-centralizer-image title="The image of the unpolarized centralizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co}^{\mathrm{dir}}$"}
Dropping the degree-$4$ polarization (@def:numerical-polarization) and the del Pezzo involution from the labeled datum gives the image

\[
\Gamma_{\Co}^{\mathrm{dir}}
 :=\im\left(
 Z_{O(L_{K3})}(I_{\Co})_{\alpha,\mcc}
 \too O^+(T_{\Co})
 \right).
\]

The chamber in this displayed group belongs to a specified marked member. The universal group $\Gamma_\Co$ is instead the monodromy of the anti-invariant integral VHS on the universal K3 family over the cover stack $\mathcal K^{\mathrm{an}}$ (@def:gamma-co-groups(1)); it equals $\Orth^+(T_\Co)$ by @thm:gamma-co-is-the-stack-monodromy. That theorem realizes the full ambient restriction image by paths of actual marked families. It does not identify a chamber stabilizer at every special member with the universal image.

The labelled plane-presentation group $\Gamma_\Co(B)$ is separately defined in @def:coble-family-unpolarized(3) and lies in $\widetilde\Orth^+(T_\Co)$; its specified integral lift has the residual central-sign question @qst:gamma-co-sign-is-realised. Neither this presentation group nor the memberwise group in the display is a definition of $\Gamma_\Co$. The integral anti-invariant VHS does not descend to the surface stack (@prop:coble-cover-vhs-rigidification).
:::

::: {.definition #def:heegner-stabilizer-image title="The image of the Heegner stabilizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co,2}^{\mathrm{Hdg}}$"}

\[
\Gamma_{\Co,2}^{\mathrm{Hdg}}
 :=\im\left(
   \Stab_{\Gamma_{\mathrm{En},2}}(\bZ\alpha)
   \too O(T_{\Co})
  \right)\cap O^+(T_{\Co}).
\]
:::

This image is the natural group of a fixed normalized Heegner component once the Enriques construction has been fixed.

::: {.definition #def:labeled-centralizer-image title="The image of the labeled centralizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co,2}^{\mathrm{dir}}$"}

\[
\Gamma_{\Co,2}^{\mathrm{dir}}
 :=\im\left(
 Z_{O(L_{K3})}(I_{\Co},I_{\mathrm{dP}})_{H,\alpha,\mcc}
 \too O^+(T_{\Co})
 \right).
\]
:::

::: {.remark #rmk:labeled-centralizer-chamber title="The chamber in the datum of the labeled centralizer"}

The chamber $\mcc$ is part of the datum of @def:labeled-centralizer-image. It is not an extra label at a member whose Picard lattice is the invariant lattice $S_{\Co,b}$: there the chamber is a function of $H$ and $\alpha$, so every element of the centralizer $Z_{O(L_{K3})}(I_{\Co},I_{\mathrm{dP}})_{H,\alpha}$ preserves it and the group above is the one @prop:direct-eq-heegner computes, $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$. At a member whose Picard lattice is larger the chamber is cut finer and the subscript is a genuine condition on the centralizer (@rmk:chamber-pinned-scope, and @thm:chamber-subscript-is-a-condition for the element that witnesses it); it is not one on the elements that preserve the member's period, which preserve its chamber at every member (@lem:chamber-preserved-on-period). So the group below is the group of a member and not of the labels, and @thm:chamber-subscript-image proves that it changes the full image at $b_\star$: the restriction image is the Heegner group intersected with the stabilizer of $\Pic(\widehat X_b)\cap T_\Co$.
:::

This is the arithmetic group naturally attached to the autonomous lattice datum, provided the labeled rigidity theorem holds.

::: {.definition #def:geometric-monodromy title="geometric monodromy group" defines="geometric monodromy group; $\Gamma_{\Co,2}^{\mathrm{geom}}$"}
Let $\mathfrak R_2^{\mathrm{node}}$ be the full analytic substack of $\mathfrak R_2$ whose geometric objects are the one-node Horikawa cover tuples of @prop:one-node-family and @prop:tuple-of-the-construction, with the labelled conjugacy type of @thm:reflected-pair-integral-gluing and a chosen period component. Its arrows are all isomorphisms of those tuples, not only changes of plane coordinates. It retains the actual cover, both involutions, the relative Picard class and the contraction. The local marked families and connectedness are proved in @thm:B25.

Define $\Gamma_{\Co,2}^{\mathrm{geom}}$ to be the image of the fundamental group of this analytic stack on the universal anti-invariant integral local system $\mathbf T$. A base object and marking identify the image with a subgroup of $\Orth(T_\Co)$, determined up to conjugacy. This is universal monodromy for this specified auxiliary cover-tuple problem. It is distinct by definition from the image of a particular parameter family, from a member's chamber stabilizer, and from the universal image on the intrinsic $\mathcal K_2$ before their comparisons are proved.
:::

Finally, the degree-$2$ marking gives an orthogonal decomposition $A_{T_{\mathrm{En}}} \cong A_{U(2)}\perp A_{E_8(2)}$, and hence the finite subgroup $P:=O(q_{U(2)})\cross O(q_{E_8(2)})$.

Using the characteristic class $\eta/2$ to identify the remaining finite quadratic space with the Enriques discriminant space, discriminant gluing suggests the congruence subgroup

\[
\Gamma_{\Co,2}^{\mathrm{cong}}
 :=\rho_{T_{\Co}}^{-1}(P).
\]

::: {.problem #prob:group-identification title="Arithmetic comparisons and their geometric consequences"}

The universal image of @def:geometric-monodromy, the chamber-preserving image of @def:labeled-centralizer-image, the Heegner image of @def:heegner-stabilizer-image and the preceding congruence group have different definitions. Their established comparison on the one-node cover-tuple stack is
\[
\Gamma_{\Co,2}^{\mathrm{geom}}
 =\Gamma_{\mathrm{lab}}
 =\Gamma_{\Co,2}^{\mathrm{Hdg}}
 =\Gamma_{\Co,2}^{\mathrm{cong}}\cap\Orth^+(T_{\Co}),
\]
where $\Gamma_{\mathrm{lab}}$ is the four-label restriction image of @thm:B25. The universal geometric equality is @thm:B25; the labelled embedding and discriminant-gluing equalities are @thm:reflected-pair-integral-gluing and @cor:gamma-hdg-is-congruence.

Write $\Gamma_{\Co,2}^{\mathrm{dir}}(b)$ for the chamber-preserving group of @def:labeled-centralizer-image at a specified marked member $b$. It equals the Heegner group when $\Pic(\widehat X_b)=S_{\Co,b}$ (@prop:direct-eq-heegner), but is strictly smaller at the member of @thm:chamber-subscript-image. The full congruence group also contains the component-reversing $s_\zeta$-coset. Thus the former unconditional four-group equality is false: neither the chamber condition nor component preservation can be suppressed.

The remaining geometric comparison is to determine the consequences of these independently defined groups for the actual functors. Under the forgetful, contraction and quotient constructions of @prob:cover-singular-equivalence, determine the essential images, allowed marking changes and induced period maps for $\mathfrak R_2^{\mathrm{node}}$, $\mathcal K_2$, $\mathcal C_2$, $\mathcal V_2$ and $\mathfrak S_2$. Compare the universal integral local systems on the cover stacks, their projective systems after deck rigidification, and the resulting stack and coarse period maps. Prove their compatibility with the Enriques restriction in @prob:comparison-theorem. Equality of restriction images on $T_{\Co}$ does not establish any of these equivalences of functors, descent statements or identifications of geometric period loci.

With $\alpha=\delta$ of @lem:coble-heegner-vector, the Heegner group here is the positive restriction group of @prop:gamma-co-in-heegner-group. Its discriminant image and index over $\widetilde\Orth^+(T_{\Co})$ are computed in @prop:gamma-cong-eq-heegner.
:::

## A lattice-theoretic stabilizer sequence {#sec-stabilizer-sequence}

There is a useful pure lattice calculation.
Let $L_0=\bZ\alpha\oplus T_{\Co}$.

The lattice $T_{\mathrm{En}}$ is an index-$2$ overlattice of $L_0$, obtained by adjoining $(\alpha+\eta)/2$.
The gluing subgroup in $A_{\bZ\alpha}\oplus A_{T_{\Co}}$ is generated by

\[
\left(\frac\alpha2,\frac\eta2\right).
\]

The class $\eta/2$ is the characteristic element of the discriminant form of $T_{\Co}\cong I_{2,9}(2)$ and is fixed by every isometry.

::: {.lemma #lem:full-stabilizer title="full orthogonal stabilizer"}
Restriction gives an exact sequence

\[
1\too\langle w_\alpha\rangle
\too
\Stab_{O^+(T_{\mathrm{En}})}(\bZ\alpha)
\too
O^+(T_{\Co})
\too1.
\]
:::

::: {.proof}

The exact sequence is the one relating the two orthogonal groups through the index-$2$ overlattice: $T_{\En}$ contains $T_{\Co}=\alpha^{\perp}_{T_{\En}}$ as a sublattice of index $2$, so restriction of an isometry of $T_{\En}$ preserving $\bZ\alpha$ gives one of $T_{\Co}$.

*Surjectivity.*
An isometry $g\in O^+(T_{\Co})$ preserves the discriminant form $q_{T_{\Co}}$, since $A_{T_{\Co}}$ is computed from $T_{\Co}$ alone.
To extend it must also fix the gluing class $[\eta/2]$, and it does: by @prop:coble-discriminant-group the discriminant representation (@def:discriminant-rep) of $\Orth(T_{\Co})$ factors through the isomorphism $\Orth(A_{T_{\Co}}, q_{T_{\Co}})\iso\Orth(A^0, q_{T_{\Co}}|_{A^0})$, where $A^0$ is the index-$2$ subgroup carrying the classes of integral $q$-value, and injectivity of that restriction together with the orthogonality of the decomposition $A_{T_{\Co}} = \ZZ\overline{h}\perp A^0$ forces the image of $\overline{h} = [\eta/2]$ to be $\overline{h}$ itself.
The classes of $q$-value $\tfrac12$ modulo $\ZZ$ form the coset $\overline{h} + A^0$, of order $2^{10}$, so the value of $q$ alone does not determine $\overline{h}$.
So $g$ preserves the gluing subgroup $H$ of @thm:nikulin-gluing determined by the primitive (@def:primitive-embedding) vector $\eta$, and hence extends to the overlattice: by the gluing criterion, isometries of the two summands preserving $H$ glue to an isometry of the overlattice.
The two choices of sign of the action on the line $\ZZ\alpha$ are the two extensions, and both lie in $O^+(T_{\En})$ because $\alpha$ is negative and the positive plane is untouched.

*The kernel.*
The kernel of the restriction is the subgroup of $\Stab_{O^+(T_{\En})}(\bZ\alpha)$ acting trivially on $\alpha^{\perp}$.
Such an isometry preserves $\alpha$ (the stabilizer (@def:group-orbit) condition) and the whole of $T_{\Co}$, and acts trivially there; it therefore acts by a scalar on the rank-one complement $\bZ\alpha$, and being an isometry with $\alpha^2=-2$ the only scalars are $\pm1$.
The scalar $+1$ is the identity, and the scalar $-1$ is the reflection $w_\alpha$ in the root $\alpha$.
So the kernel is $\langle w_\alpha\rangle$, of order $2$.
:::

## Period domains {#sec-coble-period-domains}

Define $\bD_{\Co}:=\bD(T_{\Co})$.

The unpolarized Hodge quotient is naturally

\[
\mcf_{\Co}^{\mathrm{Hdg}}
 :=O^+(T_{\Co})\backslash\bD_{\Co}.
\]

The direct and polarized quotients are, provisionally,

\[
\mcf_{\Co,2}^{\mathrm{dir}}
 :=\Gamma_{\Co,2}^{\mathrm{dir}}
   \backslash\bD_{\Co},
\]

and

\[
\mcf_{\Co,2}^{\mathrm{Hdg}}
 :=\Gamma_{\Co,2}^{\mathrm{Hdg}}
   \backslash\bD_{\Co}.
\]

The period theorem for classical Coble surfaces identifies an open subset of an orthogonal modular variety of this lattice type [@DK13, Prop. 3.2].
The direct polarized period theorem and the equality of the two polarized quotients are required results, not consequences of the abstract lattice isomorphism.

## The required diagram of period quotients {#sec-period-diagram}

At the level of fixed embedded period domains, one has inclusions

\[
\bD(T_{\Co})
 \subset\bD(T_{\mathrm{En}})
 \subset\bD(T_{\mathrm{dP}}).
\]

The desired quotient diagram is

\[
\begin{tikzcd}[column sep=large,row sep=large]
\mcf_{\Co,2}
  \arrow[r]
  \arrow[d]
& \mcf_{\mathrm{En},2}
  \arrow[r]
  \arrow[d]
& \mcf_{(2,2,0)}
  \arrow[r]
& \mcf_4\\
\mcf_{\Co}
  \arrow[r]
& \mcf_{\mathrm{En}}.
\end{tikzcd}
\]

A diagram of rational domains is not automatically a diagram of arithmetic quotients.
To construct each arrow, one must prove that the relevant group acts through a compatible subgroup of a common $O(L_{K3})$, and one must identify the image group.
The direct arrow to $\mcf_{(2,2,0)}$ must later be shown to factor through the Enriques Heegner component.

::: {.problem #prob:period-diagram title="Required theorem (commuting period diagram)"}
The direct and Heegner arithmetic groups are compatible with the common labeled embedding chain; all arrows in the displayed diagram are well defined on quotients; and the direct Coble construction factors through the normalized $(-2)$-Heegner divisor in $\mcf_{\mathrm{En},2}$.
:::
