# Direct moduli functors, arithmetic groups, and period spaces {#sec-moduli-groups}

## The resolved-cover moduli problem {#sec-cover-moduli}

The autonomous strategy should begin with a stack of labeled K3-cover data.
The following definition is a mathematical specification; representability and equivalence with the singular pair moduli are required theorems.

::: {.definition #def:resolved-coble-cover-tuple title="The tuple $(\widetilde{\mcx}/S,\mce,\iota_{\Co},\iota_{\mathrm{dP}},\mch,\mcc)$" defines="$\widetilde{\mcx}/S$; $\mce$; $\iota_{\Co}$; $\iota_{\mathrm{dP}}$; $\mch$; $\mcc$"}
Over a scheme (@def:scheme-as-lrs) $S$, consider the tuple

\[
(\widetilde{\mcx}/S,
 \mce,
 \iota_{\Co},
 \iota_{\mathrm{dP}},
 \mch,
 \mcc)
\]

with the following properties.

1. $\widetilde{\mcx}/S$ is a family of K3 surfaces, or a family with the controlled ADE singularities allowed by the period problem.

2. $\mce$ is a relative Cartier divisor whose geometric fibers (@def:fiber-cofiber) are smooth $(-2)$-curves.

3. $\iota_{\Co}$ is a nonsymplectic involution whose divisorial fixed locus is $\mce$.

4. $\iota_{\mathrm{dP}}$ is a commuting nonsymplectic involution whose divisorial fixed locus is the ramification divisor $\mcr$; this is a requirement on the tuples of the moduli problem, and the representative that the polarization $U(2)$ supplies on a classical Coble cover is not an automorphism but a lattice isometry (@cor:no-del-pezzo-involution-coble-cover), so the requirement is part of what the problem imposes and not a property read off those covers.

5. $\mch$ is a relatively nef and big line bundle with $\mch_s^2=4$ and $\mch_s\cdot\mce_s=0$.

6. $\mcc$ specifies the positive/nef chamber in which $\mce$ is effective and $\mch$ gives the desired contraction.

7. Fiberwise contraction of $\mce$ gives an $A_1$-surface on which the Coble involution descends and fixes the node.
:::

The chamber and the effective root are part of the data because an abstract lattice marking does not determine which root is represented by the exceptional curve or which degree-$4$ class gives the projective model.

## The singular-pair moduli problem {#sec-singular-moduli}

::: {.definition #def:singular-coble-pair-tuple title="The tuple $(\mcv^\sharp/S,\mcl^\sharp,\tau_{\mathrm{dP}},\mcr^\sharp)$" defines="$\mcv^\sharp/S$; $\mcl^\sharp$; $\tau_{\mathrm{dP}}$; $\mcr^\sharp$"}
Over $S$, consider the tuple

\[
(\mcv^\sharp/S,
 \mcl^\sharp,
 \tau_{\mathrm{dP}},
 \mcr^\sharp)
\]

such that each geometric fiber (@def:fiber-cofiber) has the following properties.

1. $V^\sharp$ is a normal rational surface with one $\frac{1}{4}(1,1)$ singularity.

2. $K_{V^\sharp}\sim_{\bQ}0$.

3. $L^\sharp$ is an ample degree-$2$ class.

4. $\tau_{\mathrm{dP}}$ is an involution whose divisorial fixed locus is $R^\sharp$.

5. $R^\sharp$ is ample, $\bQ$-Cartier, and $(R^\sharp)^2=8$.

6. The canonical index-one cover is a K3 surface with one $A_1$ singularity.
:::

::: {.problem #prob:cover-singular-equivalence title="Required theorem (equivalence of the two open moduli problems)"}
After accounting for the Weyl ambiguity of the exceptional root, contraction, canonical cover, and quotient define inverse equivalences between the direct resolved-cover stack and the direct singular-pair stack.
The equivalence is compatible with base change and automorphisms.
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

The corresponding geometric monodromy group is defined from the direct unpolarized Coble moduli stack.
The expected equality $\Gamma_{\Co}^{\mathrm{dir}}=O^+(T_{\Co})$ is compatible with the full stabilizer (@def:group-orbit) lemma below, but it remains a geometric monodromy statement until the direct period theorem is proved.
The group $\Gamma_\Co$ of @def:gamma-co-groups, the monodromy group of the VHS on the universal family over the moduli stack of Coble surfaces, has $\Gamma_\Co(B)\subseteq\widetilde\Orth^+(T_\Co)$ on the labelled presentation (@thm:gamma-co-is-stable(1)), the reverse inclusion and the equality being @qst:gamma-co-sign-is-realised; no relation between $\Gamma_{\Co}^{\mathrm{dir}}$ and $\Gamma_\Co$ is established.
:::

::: {.definition #def:heegner-stabilizer-image title="The image of the Heegner stabilizer in $O^+(T_{\Co})$" defines="$\Gamma_{\Co,2}^{\mathrm{Hdg}}$"}

\[
\Gamma_{\Co,2}^{\mathrm{Hdg}}
 :=\im\left(
   \Stab_{\Gamma_{\mathrm{En},2}}(\bZ\alpha)
   \too O^+(T_{\Co})
  \right).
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

The chamber $\mcc$ is part of the datum of @def:labeled-centralizer-image. It is not an extra label at a member whose Picard lattice is the invariant lattice $S_{\Co,b}$: there the chamber is a function of $H$ and $\alpha$, so every element of the centralizer $Z_{O(L_{K3})}(I_{\Co},I_{\mathrm{dP}})_{H,\alpha}$ preserves it and the group above is the one @prop:direct-eq-heegner computes, $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$. At a member whose Picard lattice is larger the chamber is cut finer and the subscript is a genuine condition on the centralizer (@rmk:chamber-pinned-scope, and @thm:chamber-subscript-is-a-condition for the element that witnesses it); it is not one on the elements that preserve the member's period, which preserve its chamber at every member (@lem:chamber-preserved-on-period). So the group below is the group of a member and not of the labels, and @qst:chamber-subscript-image proves that it changes the full image at $b_\star$: the restriction image is the Heegner group intersected with the stabilizer of $\Pic(\widehat X_b)\cap T_\Co$.
:::

This is the arithmetic group naturally attached to the autonomous lattice datum, provided the labeled rigidity theorem holds.

::: {.definition #def:geometric-monodromy title="geometric monodromy group" defines="geometric monodromy group; $\Gamma_{\Co,2}^{\mathrm{geom}}$"}
$\Gamma_{\Co,2}^{\mathrm{geom}}$ is the image of the orbifold monodromy representation (@def:transport-and-monodromy) of the connected direct moduli stack of polarized Coble data on the local system of lattices (@def:local-system-of-lattices) $T_{\Co}$ of the universal family (@def:classifying-object) on that stack, that is, on the fundamental groupoid of the stack (@def:transport-and-monodromy).
:::

Finally, the degree-$2$ marking gives an orthogonal decomposition $A_{T_{\mathrm{En}}} \cong A_{U(2)}\perp A_{E_8(2)}$, and hence the finite subgroup $P:=O(q_{U(2)})\cross O(q_{E_8(2)})$.

Using the characteristic class $\eta/2$ to identify the remaining finite quadratic space with the Enriques discriminant space, discriminant gluing suggests the congruence subgroup

\[
\Gamma_{\Co,2}^{\mathrm{cong}}
 :=\rho_{T_{\Co}}^{-1}(P).
\]

::: {.problem #prob:group-identification title="Required theorem (arithmetic and monodromy identification)"}
Prove

\[
\Gamma_{\Co,2}^{\mathrm{geom}}
 =\Gamma_{\Co,2}^{\mathrm{dir}}
 =\Gamma_{\Co,2}^{\mathrm{Hdg}}
 =\Gamma_{\Co,2}^{\mathrm{cong}}.
\]

Each equality requires a separate argument: global Torelli and parallel transport for the first, labeled embedding comparison for the second, and discriminant-form gluing for the third.
The third is now settled in the form it can hold in: the block condition on the two gluings is decided affirmatively, so $\Gamma^{\mathrm{Hdg}}_\Co = \Gamma^\theta_\Co = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ (@cor:gamma-hdg-is-congruence, with @prop:coble-block-compatibility), the congruence group exceeding that by the spinor sign of $s_\zeta$ alone.
The second is decided at both its readings: the four-label image without the chamber is the Heegner group, by @thm:reflected-pair-integral-gluing; at a member with $\Pic(\widehat X_b)=S_{\Co,b}$ the chamber adds no condition, by @prop:direct-eq-heegner. For the actual chamber at the explicit special member, @qst:chamber-subscript-image gives a strict inclusion, so the memberwise equality in the displayed target is false. The monodromy calculation of @prob:B25 uses the arithmetic deck group, equivalently the four-label image or the chamber-preserving image at a generic basepoint. It must not identify that constant (up to conjugacy) monodromy group with the chamber stabilizer of every special member. The Heegner and $\theta$ groups are the component-preserving half of the congruence group, the latter being the union of this half with its $s_\zeta$-coset.

With $\alpha$ the vector $\delta$ of @lem:coble-heegner-vector, $\Gamma^{\mathrm{Hdg}}_{\Co,2}$ is the group $\Gamma^{\mathrm{Hdg}}_\Co$ of @prop:gamma-co-in-heegner-group.
The images of $\Gamma^{\mathrm{Hdg}}_{\Co,2}$ and $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ in $\Orth(q_{T_\Co})$, their indices over $\widetilde\Orth^+(T_\Co)$, and the condition under which the two groups coincide are @prop:gamma-cong-eq-heegner.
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
