# Proof strategies and research programs {#sec-strategies}

## Strategy A: normalize the Heegner closure inside the AEGS compactification {#sec-strategy-heegner}

### Outline {#sec-strategy-heegner-outline}

Fix a root $\alpha\in T_{\mathrm{En}}$ and let $\discriminant_\alpha$ be the corresponding degree-$2$ Heegner component.
Let

\[
\nu_{\mathrm{En}}:
\mcf_{\mathrm{En},2}^{\torfan_{\mathrm{En}}}
\too
\overline{\mcf}_{\mathrm{En},2}\uksba
\]

be the AEGS normalization map.
Take the normalization $H_\alpha$ of the closure of $\discriminant_\alpha$ in the source.
The strategy is to identify $H_\alpha$ with the normalization of the Coble KSBA closure and compute its local semitoroidal structure.

### Required chain of results {#sec-strategy-heegner-chain}

The strategy requires the following sequence.

::: {.problem #prob:A1 title="A1. Root-orbit and embedded-component lemma"}
The relevant roots form one orbit under the actual degree-$2$ Enriques group, or the chosen component is otherwise specified intrinsically.
The stabilizer image on $T_{\Co}$ is computed.

Both clauses stand, and they stand differently. The first is settled affirmatively: the relevant roots are the $(-2)$ vectors of $T_\En$ with Coble complement, and they are one $\gent$-orbit, by [@Ste91, 2.10 and 3.6] (@thm:coble-root-orbit-uniqueness-published), so the alternative of specifying a component intrinsically is not needed. The second is @def:gamma-co-en, and for $\gent$ it is evaluated in @prop:gamma-co-images(3) as $R_{\gent} = \bar\rho^{-1}(P)$; items (1) and (2) there are the images for the other two Enriques-side groups, and the image for the monodromy group $\Gamma_\Co$ is not among the three.
:::

::: {.problem #prob:A2 title="A2. Root-marked universal-family lemma"}
Over the stack-theoretic normalization of the Heegner component, there is a universal family in which the fixed $A_1$ point, its simultaneous resolution after the required Weyl cover, the exceptional root, and the ramification divisor of the del Pezzo involution are compatible with base change.
:::

::: {.problem #prob:A3 title="A3. Coble-pair identification lemma"}
The restriction of the AEGS stable pair to the generic Heegner point is precisely $(V^\sharp,\epsilon R^\sharp)$ of @sec-canonical-contraction, with the same universal divisor.
:::

::: {.problem #prob:A4 title="A4. Generic reconstruction lemma"}
A general stable Coble pair recovers its canonical K3 cover, the distinguished $A_1$ point, the degree-$4$ class, the del Pezzo lattice isometry, and the Heegner period point; the del Pezzo slot is recovered as a lattice isometry, at least for the representative carried by the two isotropic summands, which no automorphism realizes (@cor:no-del-pezzo-involution-coble-cover); whether another admissible choice is geometric is open.
Consequently the restricted finite map is generically injective.
:::

::: {.problem #prob:A5 title="A5. Arithmetic cusp-lifting theorem"}
The Coble cusp orbits, stabilizers, and maps to Enriques cusps are computed integrally.
:::

::: {.problem #prob:A6 title="A6. Local toroidal normalization theorem"}
In every cusp chart, the normalized Heegner closure is the saturated toric subvariety associated with the actual Coble unipotent-center lattice and the induced arithmetic action.
:::

::: {.problem #prob:A7 title="A7. Semitoroidal compatibility theorem"}
The local normalized toric closures glue along the Type II boundary and are compatible with the AEGS semitoroidal contractions.
:::

::: {.problem #prob:A8 title="A8. No-further-coarsening theorem"}
Every wall retained by the induced Coble semifan changes the Coble stable pair; equivalently, the classifying map from the normalized Heegner closure to the Coble KSBA closure is finite and has no positive-dimensional fibers.
:::

With A1--A8, the conclusion follows by normality and finite birationality.

### Available ingredients {#sec-strategy-heegner-worked}

The following ingredients are available.

- The root complement $T_{\Co}$ and the composite involution are explicit.

- The open local Coble quotient and stable divisor are explicit.

- The parent AEGS normalization is already finite.

- The normalization of a saturated subtorus closure in an ordinary toric chart is understood.

- Parent charts that are honest fans remain rational polyhedral after intersection with a rational subspace.

### Invalid inferences {#sec-strategy-heegner-failed}

A restriction argument must not make the following inferences.

1. The stabilizer-image group equals geometric monodromy.

2. An inclusion of rational domains gives a quotient map, without a proof of group compatibility.

3. Generic index-one-cover reconstruction recovers the degree-$4$ projective model and the labeled lattice tuple, without a proof.

4. An $O(A)$ computation solves the integral cusp problem.

5. Hyperplane slices are Coxeter diagrams, without a root-completeness theorem.

6. Normalization of a toric subtorus closure survives arithmetic quotienting and semitoroidal contraction.

Each of these steps requires a proof; the chain A1--A8 states the required lemmas.

## Strategy B: autonomous Coble theory in the style of AEGS {#sec-strategy-autonomous}

### Autonomous outline {#sec-strategy-autonomous-outline}

This strategy never defines the direct Coble objects as a locus in Enriques moduli.
It begins with the tuple of K3-cover data of @def:resolved-coble-cover-tuple, computes its period theory, and reproduces Coble analogues of the AEGS constructions.
Only after the autonomous compactification theorem is proved does one compare it with the Heegner divisor.

### Open moduli and periods {#sec-strategy-B-section2}

The following results are required in order.

::: {.problem #prob:B21 title="B2.1. Direct projective-model theorem"}
The nodal invariant $(4,4)$ construction defines the complete generic direct Coble family and its universal divisors.
:::

::: {.problem #prob:B22 title="B2.2. Intrinsic reconstruction theorem"}
The singular Coble pair recovers the quartic del Pezzo quotient, the two double-cover algebras, the nodal K3 cover, both involutions, and the degree-$4$ class.
:::

::: {.problem #prob:B23 title="B2.3. Labeled lattice classification theorem"}
Compute the simultaneous eigenspaces of the Klein-four action, their primitive closures and discriminant forms, and prove the labeled rigidity theorem of @sec-labeled-lattice-data.
:::

::: {.theorem #prob:B24 title="B2.4. Direct global Torelli theorem — the period image, decided"}
Let $p$ be the period map of the direct one-node construction into the component of $\bD(T_\Co)$ modulo $\Gamma_{\mathrm{lab}}$, the image in $\Orth(T_\Co)$ of the stabilizer (@def:group-orbit) in $\Orth(\lkt)$ of the labels $(I_\Co,I_{\mathrm{dP}},H,\alpha)$. Then the complement of $\mathrm{im}(p)$ is a union of Heegner divisors of $T_\Co$:
1. no period of the construction lies on a wall (@not:coxeter-polytope-faces) $\delta^\perp$ with $\delta\in T_\Co$ of square $-2$;
2. each of the $121$ classes whose glued image is the level $\set{q_{T_\Co} = 1}$ carries a wall that the image misses, and the single class $\eta_0$ of the other level $\set{q_{T_\Co} = 1/2}$ that the pinned gluing $\gamma_\Co$ could charge (@def:charge) carries no vector of norm $-2$, $-4$, $-6$ or $-8$, so no divisor of that level is excluded.

So the marked direct Coble moduli stack is the complement of that subarrangement of walls — the ample/nef chamber and the exceptional root are encoded by the labels and the chamber, as @thm:chamber-pinned-by-labels makes explicit — and the reading of B2.4 that identifies it with the complement of the whole divisorial locus $\bD_\Co^\circ = \bD\setminus\mathrm{NL}_2$ is **false**: the excluded divisors are proper and nonempty on both sides.
:::

::: {.proof}

*The image.* This is the content of `computations/reports/smwo_direct-period.md`, Theorem D and the (T-mixed) block, at passes 7 and 8 there. The two inclusions are decided member by member rather than by a dominance argument: every member of the construction lies in the locus $O$ of the statement, because $\alpha$ is by construction the class of the node's exceptional curve and $A = 2H-\alpha$ is ample; and conversely every point of $O$ is reconstructed as the period of a member, by the realization of the $S_\Co$-polarized structure, the geometric realization of the two involutions at $A$ ample, and the reconstruction of the member from its period. Part 1 is no longer the record's: it is @thm:direct-period-misses-root-walls, which proves it from the Riemann–Roch effectivity of [@AN06, (11)] and the Nakai–Moishezon criterion [@AN06], without the record and without the programme's own constructions; part 2 is (X-TM), decided negatively there: the level-set identity $\set{z\in A_{T_\Co} : q_{T_\Co}(z) = 1} = \mathrm{BAD}_T(-4)$ has no slack on either side, and every class of $\mathrm{BAD}_S$ has $q_{S_\Co} = -1$, so the isotropy of the even lattice $\lkt$ forces the glue to carry all $121$ of them through to that level; the single class of the other level is carried by the corpus's own $\gamma_\Co$, so its wall is empty of members.

*The refutation.* With both parts, the excluded and the included divisors are both nonempty: no $(-2)$-wall of $T_\Co$ is met, and each of the $121$ walls of part 2 is missed, while the complement of the whole divisorial locus is dense. So the image is neither $\bD^\circ_\Co$ nor the whole domain, and the arrangement-complement form of B2.4 fails on the side of the $121$ divisors.
:::

::: {.lemma #lem:chamber-from-marked-period title="The chamber is a function of the marked period"}

In the situation of @prop:one-node-family, let $(X_b,\psi_b)$ and $(X_{b'},\psi_{b'})$ be marked tuples of the construction whose periods agree as points of $\bD(T_\Co)$ after transport by the markings. Then the two marked tuples are isomorphic, and their chambers — the nef cones (@def:nef-cone) of the two surfaces, transported by the markings — coincide.
:::

::: {.proof}

The transition isometry $g = \psi_{b'}^{-1}\psi_b\colon H^2(X_b,\ZZ)\iso H^2(X_{b'},\ZZ)$ is a Hodge isometry, the periods agreeing. The class $A = 2H-\alpha\in\lkt$ is ample on every member of the construction: $H$ is nef and big and $\alpha$ is effective by @prop:tuple-of-the-construction, part 3, and in the model $2H_b-\alpha_b = \widehat\pi_b^*(-K_{\widehat Y})$ with $-K_{\widehat Y}$ ample and $\widehat\pi_b$ finite, as in the proof of @prop:one-node-period-image. So $g$ carries the ample class $\psi_b^{-1}A$ to the ample class $\psi_{b'}^{-1}A$, and the strong Torelli theorem [@BHPV04, Ch. VIII, Thm. 11.1] makes $g$ the pullback of an isomorphism $\varphi\colon X_{b'}\to X_b$, that is $g = \varphi^*$. Hence $\psi_{b'}^{-1}\psi_b = \varphi^*$ and $\psi_{b'} = \psi_b(\varphi^*)^{-1}$, so the two marked tuples agree and their chambers correspond.

This is not in conflict with @thm:chamber-clause-fails: that theorem compares two members with different periods that share their labels, and shows that the labels alone do not determine the chamber. The chamber is a function of the marked period — the datum the moduli stack carries — and not of the labels alone.
:::

::: {.lemma #lem:minus-id-in-labeled-centralizer title="the label centralizer contains $-\id_{T_\Co}$, and its image lies in $\Orth^+$"}

Let $b$ be a one-node member of @prop:one-node-family with $\Pic(\widehat X_b) = S_{\Co,b}$, and let $Z=Z_{\Orth(\lkt)}(I_\Co,I_{\mathrm{dP}})_{H,\alpha,\mcc}$ be the centralizer of @def:labeled-centralizer-image at that member.
Then

1. $g\definedas\id_{S_\Co}\oplus(-\id_{T_\Co})$ is an isometry of $\lkt$ lying in $Z$, so its image $-\id_{T_\Co}$ lies in $\Gamma^{\mathrm{dir}}_{\Co,2}$;

2. $-\id_{T_\Co}\in\Orth^+(T_\Co)$, so the image of $Z$ lies in $\rho_{T_\Co}^{-1}(P)\intersect\Orth^+(T_\Co)$, which is $\Gamma^{\mathrm{dir}}_{\Co,2}$ by @prop:direct-eq-heegner, and the target $O^+(T_\Co)$ of @def:labeled-centralizer-image is the correct one.
:::

::: {.proof}
*The isometry.*
$g$ preserves $S_\Co$ and $T_\Co$ and is an isometry of each.
The lattice $\lkt$ is an overlattice of $S_\Co\oplus T_\Co$ glued along a subgroup of $A_{S_\Co}\oplus A_{T_\Co}$, and an isometry of the two summands extends to the overlattice exactly when it preserves that subgroup (@thm:nikulin-gluing; [@Nik80, Prop. 1.4.1]).
Both discriminant groups are $2$-torsion: $A_{T_\Co}\cong(\bZ/2)^{11}$ by @prop:coble-transcendental, and $A_{S_\Co}\cong(\bZ/2)^{11}$ because $S_\Co\cong\latI_{1,10}(2)$ (@prop:coble-invariant-lattice) is the lattice of [@DK13, §3], whose discriminant group is stated there to be $(\bZ/2\bZ)^{11}$.
So $g$ acts on $A_{S_\Co}\oplus A_{T_\Co}$ as $(-\id,\id)=(\id,\id)$, that is trivially, and hence preserves every subgroup; so $g\in\Orth(\lkt)$.

*The labels.*
$I_\Co$ acts by $+\id$ on $S_\Co$ and by $-\id$ on $T_\Co$ (@cons:coble-involution, @prop:coble-transcendental), and $g$ acts by the same two scalars, so $gI_\Co=I_\Co g$.
$I_{\mathrm{dP}}$ commutes (@def:commutative-diagram) with $I_\Co$, hence preserves each of the two lattices, and $g$ is a scalar on each, so $gI_{\mathrm{dP}}=I_{\mathrm{dP}}g$.
$H$ and $\alpha$ lie in $S_\Co$, both being fixed by $I_\Co$ (@sec-labeled-lattice-data), and $g$ is the identity on $S_\Co$, so $gH=H$ and $g\alpha=\alpha$.
For the chamber: at this member $\Delta_b\subseteq S_{\Co,b}$ and $\mcc_b$ is cut out of $\mathcal C_b$ by the sign conditions of @thm:chamber-pinned-by-labels, parts (1) and (2), and $g$ is the identity on $S_{\Co,b}$, hence on $\mathcal C_b\subseteq\Pic(\widehat X_b)\otimes\RR$, so it preserves $\mcc_b$; that is part (3) of the same theorem applied to $\id\in\Orth(S_{\Co,b})$, whose hypothesis at $H_b$ and $\alpha_b$ it meets.
So $g\in Z$, and its image in $\Orth(T_\Co)$ is $-\id_{T_\Co}$.

*The spinor sign.*
By @lem:minus-identity-spinor-norm, $\spinornorm_\bR(-\id_L) = [(-1)^p]$ for a lattice of signature $(p,q)$, so $-\id_L\in\Orth^+(L)$ exactly when $p$ is even.
Here $T_\Co$ has signature $(2,9)$ (@prop:coble-transcendental), so $p = 2$ and $-\id_{T_\Co}\in\Theta_\bR(T_\Co) = \Orth^+(T_\Co)$ (@def:lattice-spinor-kernels).
The same conclusion reads off the orientation (@def:orientation-classes) classes, without the spinor norm: on a positive definite $2$-plane $W$ the isometry $-\id$ has $\det(-\id|_W) = (-1)^2 = 1 > 0$, so it preserves the positive orientation classes (@def:orientation-classes), which is $\Orth^+$ by @prop:spinor-norm-orientation-classes(4).
The criterion by cone (@def:closed-cone) components must not be transported here: [@AEGS25, §5.1] defines $O^+(\Lambda)$ for a hyperbolic lattice of rank $r$ and signature $(1,r-1)$, where $C$ is one of the two halves of $\set{v\in\Lambda_\RR: v^2>0}$, and @prop:spinor-plus-cone-components proves the agreement of that reading with $\Theta_\bR$ for signature $(1,n)$ only.
For signature $(2,9)$ the set $\set{v: v^2>0}$ is connected — $t\mapsto(\cos t,\sin t,0,\dots,0)$ joins a vector of square $1$ to its negative inside it — so there are no two halves for $-\id$ to exchange, and the cone reading has no content here.
:::

::: {.warning #warn:labeled-centralizer-orth-plus title="withdrawn: the group of @def:labeled-centralizer-image is inside $\Orth^+$, and the coset recorded at @cor:four-groups-decided stands"}
This warning recorded three landed statements as unable to stand, on the ground that $-\id_{T_\Co}$ lies outside $\Orth^+(T_\Co)$. It does not, and the ground is a definition read outside its hypothesis.

$\Orth^+(L)$ is $\Theta_\bR(L)$, the kernel of the real spinor norm (@def:lattice-spinor-kernels), and $\spinornorm_\bR(-\id_L) = [(-1)^p]$ on a lattice of signature $(p,q)$, so $-\id_L\in\Orth^+(L)$ exactly when $p$ is even (@lem:minus-identity-spinor-norm). Here $p = 2$. The reading the warning used is [@AEGS25, §5.1], which defines $O^+(\Lambda)$ for a hyperbolic lattice of signature $(1,r-1)$, where the positive cone is one of the two halves of $\set{v: v^2>0}$; for signature $(2,9)$ that set is connected, and the corpus's identification of the two readings is @prop:spinor-plus-cone-components, stated for signature $(1,n)$. The element $s_\zeta$, on the other hand, is outside $\Orth^+(T_\Co)$ under the corpus's definition, $\spinornorm_\bR(s_\zeta) = [-\tfrac12\cdot 2] = [-1]$, which is what carries the $s_\zeta$-coset of @cor:four-groups-decided.

So the three statements stand as written:

1. The target of @def:labeled-centralizer-image, $O^+(T_\Co)$, is the correct one, and the image of the centralizer lies in it (@lem:minus-id-in-labeled-centralizer(2)).

2. @prop:direct-eq-heegner, the paragraph resolving @prob:group-identification, and @cor:four-groups-decided: $\Gamma^{\mathrm{dir}}_{\Co,2} = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ holds at a generic member with $\Pic=S_\Co$, and not memberwise (@qst:chamber-subscript-image).

3. $-\id_{T_\Co}$ lies in $\Gamma^{\mathrm{cong}}_{\Co,2}$ and in its $\Orth^+$-half, so it forces no identification of the two halves and no equality $\Gamma^{\mathrm{dir}}_{\Co,2} = \Gamma^{\mathrm{cong}}_{\Co,2}$; the excess is the $s_\zeta$-coset, and whether $s_\zeta$ equals $-\id$ modulo $\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ remains the joint spinor computation of research#751.

What that unit owed was @qst:b25-sign-holonomy, since answered by @thm:no-loop-carries-the-sign and @thm:sign-is-isotropy; the three statements above are not repaired by that answer.
:::

::: {.lemma #lem:b25-O-connected title="The arrangement complement is connected"}

The arrangement complement $O$ of @prob:B24 is connected, dense in its component of $\bD(T_\Co)$, and $\Gamma_{\mathrm{lab}}$-invariant.
:::

::: {.proof}

By @prob:B24 the complement of $\mathrm{im}(p)$ is a union of Heegner divisors, so $O$ is the complement in the component of $\bD(T_\Co)$ of a union of walls (@not:coxeter-polytope-faces); that union is locally finite, each compact subset of the domain meeting only the walls of the classes whose periods satisfy a bound, and the complement of a locally finite union of proper closed analytic subsets (@def:closed-analytic-subset) of a connected complex manifold is connected and dense. It is $\Gamma_{\mathrm{lab}}$-invariant as a preimage.
:::

::: {.theorem #prob:B25 title="B2.5. Direct monodromy theorem — proved"}

The deck group of the cover by markings and the geometric monodromy group of @def:geometric-monodromy differ by the isotropy of the moduli stack: the deck group is $\Gamma^{\mathrm{dir}}_{\Co,2}/\{\pm1\}$, the monodromy of loops over the coarse moduli space (@thm:no-loop-carries-the-sign), and the orbifold monodromy group is $\Gamma^{\mathrm{dir}}_{\Co,2}$ (@thm:sign-is-isotropy). The dichotomy an earlier form of this statement carried — $\Gamma^{\mathrm{dir}}_{\Co,2}$ if the $\{\pm1\}$-cover of the period image is nontrivial and $\Gamma^{\mathrm{dir}}_{\Co,2}/\{\pm1\}$ if it splits — is that difference, and both branches are computed. $\Gamma^{\mathrm{dir}}_{\Co,2} = \Gamma^{\mathrm{Hdg}}_{\Co,2} = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ in either case. The chamber datum is the member's own (@def:coble-polarization-classes, part 3), and by @lem:chamber-from-marked-period it is a function of the marked period, so no hypothesis on the labels beyond @sec-labeled-lattice-data enters.
:::

::: {.proof}

*The two groups.* $\Gamma_{\mathrm{lab}} = \Gamma^{\mathrm{dir}}_{\Co,2}$: a label-preserving isometry of $\lkt$ preserves $S_\Co$, $S_{\mathrm{dP}}$, $H$ and $\alpha$, so its image in $\Orth(T_\Co)$ acts on $A_{T_\Co}$ through the conjugating block structure, that is within $P$; conversely $\rho_{T_\Co}^{-1}(P)\intersect\Orth^+(T_\Co)\subseteq\Gamma^{\mathrm{dir}}_{\Co,2}$ because $\widetilde\Orth^+(T_\Co)\subseteq\Gamma^{\mathrm{dir}}_{\Co,2}$ and the image is $P$ — these are the two inclusions of @prop:direct-eq-heegner. The chamber cuts nothing out of either, by @thm:chamber-pinned-by-labels.

*The marked period space.* By @lem:chamber-from-marked-period the marked moduli injects into $\bD(T_\Co)$, with the chamber included, and by @prob:B24 its image is exactly the set $O = \pi^{-1}\bigl(\mathrm{im}(p)\bigr)$ of realized periods, $\pi\colon\bD(T_\Co)\to\bD(T_\Co)/\Gamma_{\mathrm{lab}}$ the quotient.

*$O$ is connected* by @lem:b25-O-connected.

*The two covers.* Two markings with the same period differ by a label-preserving isometry acting trivially on $\bD(T_\Co)$. Since $I_\Co$ acts by $-1$ on $T_\Co$, the element $-\id_{T_\Co}$ lies in $\Gamma_{\mathrm{lab}}$ — it pairs with $\id_{S_\Co}$ through the glue, $-\id = \id$ on the $2$-torsion of $A_{T_\Co}$ — and it acts trivially on the period domain, so the quotient map $O\to O/\Gamma_{\mathrm{lab}} = \mathfrak M$, a covering of stacks in the sense of [@Noo05, Definition 18.10], has deck group $\Gamma_{\mathrm{lab}}/\{\pm1\}$ and not $\Gamma_{\mathrm{lab}}$. The cover by markings is the $\{\pm1\}$-cover of $O$ above it, of degree (@def:graded-object) $\abs{\Gamma_{\mathrm{lab}}}$ over $\mathfrak M$; it trivializes $T_\Co$, since a marking is an isometry of $H^2$ carrying the labels, and the monodromy is the deck group of *that* cover.

*What that leaves, and what answers it.* Over the coarse moduli space the monodromy is $\Gamma_{\mathrm{lab}}/\{\pm1\}$ and no loop carries $-\id_{T_\Co}$ (@thm:no-loop-carries-the-sign), while the orbifold monodromy of @def:geometric-monodromy is $\Gamma_{\mathrm{lab}}$ itself, the sign being the isotropy $I_\Co$ that every member carries (@thm:sign-is-isotropy):
$$\Gamma^{\mathrm{geom}}_{\Co,2} = \Gamma^{\mathrm{dir}}_{\Co,2},$$
and the quotient branch is the same statement read over the coarse space. The two branches an earlier form of this paragraph carried are that distinction, not two unknowns. What @prob:B24 does not supply is the word itself: it identifies which walls the image meets (@def:replete-full-meet), hence which reflections are carried by the loops around the Heegner divisors. The word is supplied by the arithmetic of @thm:coble-block-sign-in-w, which puts $\iota$ in $W(T_\Co)$; what it does not supply is the loop. Three facts about the ambiguity are established, and they are what the question starts from. First, it is genuine and internal to the label group, not a defect of the notation: $\iota\definedas\id_{S_\Co}\oplus(-\id_{T_\Co})$ is the involution $I_\Co$, it lies in $\Gamma^{\mathrm{dir}}_{\Co,2} = \rho_{T_\Co}^{-1}(P)\intersect\Orth^+(T_\Co)$ (@lem:minus-id-in-labeled-centralizer, part 1, and @prop:direct-eq-heegner), and it lies in $\Orth^+(T_\Co)$ because $\spinornorm_\bR(-\id_L) = [(-1)^p]$ with $p = 2$ (@lem:minus-identity-spinor-norm), equivalently because $\det(-1|_W) = (-1)^2 = 1$ on a positive $2$-plane (@prop:spinor-norm-orientation-classes(4)); so it is an element of the group the monodromy is asserted to equal, and the dichotomy asks which subgroup of that group is realized. Second, $\iota$ is not the square of any isometry of $\lkt$: from $g^2 = \iota$ one gets $g\iota = g\,g^2 = g^3 = g^2g = \iota g$, so $g$ preserves the two eigenspaces $S_\Co$ and $T_\Co$, and $g|_{T_\Co}$ is then an orthogonal complex structure (@def:calculus-module-complex-structure) on a space of signature $(2,9)$, which pairs positive vectors with positive and negative with negative and so forces both ranks even, against $9$. The sign therefore cannot arise as the square of an orbifold stabiliser, which is how $-1$ does enter the monodromy of the elliptic curves, where the local monodromy (@def:transport-and-monodromy) at $j=i$ has order $4$. Third, the branch "no loop carries it" is false one level up, where it can be checked: under the identification of the monodromy group of the degree-$2$ numerically polarized Enriques space with $\Gamma_{\En,2}$ that the corpus records (`writing/dissertation/sections/1-part-combinatorial/3-chapter-enriques-k3/475-our-cusps.md`:126, [@Ste91]) and uses in @def:gamma-co-groups, that group contains $I_\En$ itself — it commutes (@def:commutative-diagram) with $I_\En$ and fixes $h\in S_\En$ — and its image in $\Orth(T_\En)$ is $-\id_{T_\En}$; and that containment is of the group and not of the loop monodromy: the inference from the one to the other is what @thm:no-loop-carries-the-sign blocks in the Coble case, and it blocks it one level up for the same reason, where $I_\En$ is the isotropy of that moduli stack and $\delta^{\perp T_\En} = \eta(T_\Co)$ is the sublattice on which it acts by $-1$. That isotropy is not a loop of $\mathfrak M$, and the Coble statement does not follow from it, the group of the labelled base being only $\Gamma_\Co(B)\subseteq\widetilde\Orth^+(T_\Co)$ (@thm:gamma-co-is-stable(1)), with the equality itself open (@qst:gamma-co-sign-is-realised) and its transfer to $\Gamma_\Co$ the comparison of research#797, item 6. So the two-element question that @qst:b25-sign-holonomy posed is answered on both readings it can be read in: the sign is in the orbifold group through the isotropy and in no loop, and $\epsilon$ is a word too (@thm:coble-block-sign-in-w).
:::

::: {.question #qst:b25-sign-holonomy title="The sign holonomy of the direct Coble stack"}

The one binary question left by @prob:B25: is $\iota = \id_{S_\Co}\oplus(-\id_{T_\Co})$, the involution $I_\Co$ of the label group, the holonomy of a loop of $\mathfrak M$?

The monodromy elements of this family that are computed are of two kinds, and both are reflections: the Picard--Lefschetz reflections $w_\delta$ in the classes $\delta\in T_\Co$ of square $-2$, which are the local monodromy of the second $\tau$-fixed-point wall and act as the identity on $S_\Co$, and the products $w_\delta w_{\delta'}$ of a nodal pair, which act on $T_\Co$ as the reflection $\tau_e$ in the class $e = \delta-\delta'$ of square $-4$ (`computations/reports/smwo_direct-period.md`:833-846, whose source is `.ultramath/smw0o7jbf/m5/A20-direct-period-theorem.md`:306-322). So on $T_\Co$ the question is a word problem in those reflections, and the two directions of that problem are not symmetric. A word certifies membership *unconditionally* once its letters are known to lie in the monodromy; what is proved is that $G_1$ contains the $w_\delta$ for the classes of square $-2$ of $T_\Co$ that are monodromies of the construction (`computations/reports/smwo_direct-period.md`:833-838, item 3 of Theorem E), not that it contains all of $W(T_\Co)$, and (D1) is decided false (@thm:d1-minus-four-half, @cor:d1-minus-two-half). Either way $\iota\equiv\id\pmod 2$, exactly as every $w_\delta$ is; but the products $\tau_e$ are not, since $\tau_e$ moves $A_{T_\Co}$ (`prop:gamma-co-reflective-set(3)`, and the computation in `computations/reports/coble_658-nodal-pair-refutation-probe-run.txt`), and so a computation of $\rho_{T_\Co}$ does bear on the word problem through them: in any word equal to $\iota$ the $\tau_e$-letters must multiply to the identity of $\Orth(A_{T_\Co})$.

What would decide it, and what is missing: a loop of $\mathfrak M$ together with the divisor or degeneration it goes around, with $\iota$ computed on the loop, or a word in the reflections above, verified exactly on $T_\Co$; or in the other direction a finite quotient of $\Orth(T_\Co)$ on which the group generated by the reflections in the classes of square $-2$ and $-4$ has an image missing $\iota$, which — if those reflections generate the monodromy, the content of (D1) of research#720 — would prove that no loop carries it. The query had the shape of the one @qst:gamma-co-generators(3) carried for (REL), and wanted the same operation: a membership test in a group generated by an infinite set of reflections, which the provider does not offer (`computations/reports/coble_rel-reflection-group-capability-run.txt`). (REL) itself is now met (@thm:coble-block-sign-in-w, @cor:coble-rel-section), by an arithmetic argument and not by that operation.

**Answer, and it needs neither a loop nor that operation.** No loop carries $\iota$, and $\iota$ is in the geometric monodromy group anyway: the two are different group functors, and @def:geometric-monodromy names the second. See @thm:no-loop-carries-the-sign for the loop and @thm:sign-is-isotropy for the isotropy that supplies the sign.
:::

::: {.theorem #thm:no-loop-carries-the-sign title="the sign is not the holonomy of a loop"}
Let $\mathfrak M$ be the coarse moduli space of labelled Coble data, with its local system $T_\Co$ of anti-invariant lattices.
Then the monodromy of $T_\Co$ over $\mathfrak M$ is $\Gamma^{\mathrm{dir}}_{\Co,2}/\{\pm\id\}$: the class of $\iota=\id_{S_\Co}\oplus(-\id_{T_\Co})$ in that group is the identity, so no loop of $\mathfrak M$ carries $\iota$.
:::

::: {.proof}
*The marked moduli is the period image.*
Let $\widetilde{\mathfrak M}$ be the set of isomorphism classes of marked tuples — tuples $(X_b,\iota_{\Co,b},H_b,\alpha_b;\psi)$ with $\psi\colon H^2(\widehat X_b,\ZZ)\to\lkt$ carrying the labels to the standard ones.
Its period map to $\bD(T_\Co)$ is injective (@def:injective-map): two marked tuples with the same period differ by a Hodge isometry $g$ carrying the ample class $A=2H-\alpha$, which is a label, to the ample class, hence carrying the fundamental chamber to the fundamental chamber, and the Global Torelli theorem [@AN06] — in the form that a period isomorphism preserving $H^{2,0}$ and the fundamental chamber is induced by a unique isomorphism of the surfaces — makes $g=\varphi^*$ for an isomorphism $\varphi$ intertwining the markings.
This is @lem:chamber-from-marked-period, and it holds at every member of the construction, the ample class being a label and not a datum of a general member.

*The image and its connectedness.*
By @prob:B24 the image of the period map is the arrangement complement $O$, and $O$ is connected (@lem:b25-O-connected).

*The deck group.*
So $\widetilde{\mathfrak M}=O$, and the monodromy of $T_\Co$ over $\mathfrak M=O/\Gamma^{\mathrm{dir}}_{\Co,2}$ is the deck group of $O\to\mathfrak M$.
An element of $\Gamma^{\mathrm{dir}}_{\Co,2}$ acting trivially on $O$ acts trivially on the type IV domain $\bD(T_\Co)$, hence is $\pm\id$; and $-\id$ acts trivially on it because $[\omega]=[-\omega]$ in $\bP(T_\Co\tensor\bC)$.
So the deck group is $\Gamma^{\mathrm{dir}}_{\Co,2}/\{\pm\id\}$, and $\iota$ is its identity element: no loop carries it.
:::

::: {.theorem #thm:sign-is-isotropy title="the sign is the isotropy of the moduli stack"}
The connected direct moduli stack of labelled Coble data has at every object the automorphisms $\{\id, I_\Co, I_{\mathrm{dP}}, I_\Co I_{\mathrm{dP}}\}\cong(\bZ/2)^2$, and $I_\Co$ acts on $T_\Co$ by $\iota=-\id_{T_\Co}$.
Hence the orbifold monodromy representation of @def:geometric-monodromy assigns $\iota$ to the isotropy at every object, and
$$\Gamma^{\mathrm{geom}}_{\Co,2}=\Gamma^{\mathrm{dir}}_{\Co,2},$$
not $\Gamma^{\mathrm{dir}}_{\Co,2}/\{\pm\id\}$.
:::

::: {.proof}
*The automorphisms.*
$I_\Co$ and $I_{\mathrm{dP}}$ are automorphisms of every member of the construction (@prop:tuple-of-the-construction).
They commute with each other and fix $H$ and $\alpha$ (@sec-labeled-lattice-data), and each commutes (@def:commutative-diagram) with both label involutions, so each is an automorphism of the labelled object; with the identity and the product they form $(\bZ/2)^2$.

*Their action on $T_\Co$.*
$T_\Co=\alpha^{\perp}_{T_\En}$ and $I_\Co=w_\alpha I_\En$ acts there as $I_\En$, which is $-1$ on $T_\En$; so $I_\Co$ acts on $T_\Co$ by $-1$ (@cons:coble-involution, @prop:coble-transcendental).

*Why the isotropy is in the representation.*
A local system on a Deligne--Mumford stack is a functor on its fundamental groupoid, so it assigns to every automorphism of every object an automorphism of the fibre at that object; the orbifold monodromy representation of @def:geometric-monodromy is therefore defined on the isotropy groups as well as on the loops.
So $\iota$ is in the image, and with @thm:no-loop-carries-the-sign the image is $\Gamma^{\mathrm{dir}}_{\Co,2}$.
:::

::: {.remark title="the dichotomy of @prob:B25 is the coarse-versus-stacky distinction, and both branches are computed"}
The two branches of the dichotomy are not two unknowns but two group functors, and both are now computed: $\Gamma^{\mathrm{dir}}_{\Co,2}/\{\pm\id\}$ is the monodromy over the coarse moduli space, by loops (@thm:no-loop-carries-the-sign), and $\Gamma^{\mathrm{dir}}_{\Co,2}$ is the orbifold monodromy over the stack (@thm:sign-is-isotropy), the two differing by the isotropy $\{\pm\id\}$ that every member carries.
@def:geometric-monodromy names the orbifold one, so the geometric entry of @cor:four-groups-decided is $\Gamma^{\mathrm{dir}}_{\Co,2}$.
The first clause of @prob:B25, which asserts that the deck group of the cover by markings and the geometric monodromy group coincide, is therefore false as it stands and is corrected at its line; the arithmetic identifications it records are unaffected.
:::

::: {.warning #warn:no-word-for-the-sign title="withdrawn: no word in the reflection group gives the sign"}
This corollary is false and is withdrawn. It concluded $\epsilon\notin W(T_\Co)$ from $W(T_\Co)\subseteq H$, where $H$ was a subgroup of the holonomies of loops over the coarse moduli space with $H\cap\{\pm\id\}=\{\id\}$ and $H\{\pm\id\}=\Gamma^{\mathrm{dir}}_{\Co,2}$.

That premise has no source. @thm:no-loop-carries-the-sign identifies the monodromy over the coarse space with the quotient $\Gamma^{\mathrm{dir}}_{\Co,2}/\{\pm\id\}$; it produces no subgroup $H\subseteq\Gamma^{\mathrm{dir}}_{\Co,2}$ splitting the quotient, and $W(T_\Co)\subseteq H$ is therefore a statement about an unconstructed choice. `computations/reports/smwo_direct-period.md`, Theorem E, item 3, gives only the Picard--Lefschetz reflections of the walls the discriminant meets, and (D1) is decided false (@thm:d1-minus-four-half, @cor:d1-minus-two-half).

The conclusion is also false: $-\id_{T_\Co}$, $\delta_{E_8}$ and $\epsilon$ all lie in $W(T_\Co)$ (@thm:coble-block-sign-in-w).
:::

::: {.warning #warn:block-signs-not-both-in-w title="withdrawn: at most one of the two block signs is a word in the reflections"}
This lemma is false and is withdrawn. It defined the two block signs
$$\delta_{E_8}\definedas\id_{\langle2\rangle\perp U(2)}\oplus(-\id_{E_8(2)}),\qquad
\epsilon'\definedas(-\id_{\langle2\rangle\perp U(2)})\oplus\id_{E_8(2)},$$
which are both isometries of $T_\Co$ acting trivially on $A_{T_\Co}$ and satisfying $\delta_{E_8}\epsilon'=-\id_{T_\Co}$; those clauses stand. What fails is the conclusion that they are not both in $W(T_\Co)$: both are, by @thm:coble-block-sign-in-w, as is their product $-\id_{T_\Co}$. The conclusion rested on @warn:no-word-for-the-sign, which is withdrawn.
:::

::: {.lemma #lem:sign-reduces-to-positive-plane title="The sign element is nine sign changes composed with $-1$ on a positive plane"}

Let $B\cong\latI_{2,9}$ be the unimodular lattice with $T_\Co = B(2)$ (@prop:tco-as-twist), and write
$$B = \langle u_1,u_2\rangle\perp\langle c_1,\dots,c_9\rangle,\qquad u_i^2 = 1,\quad c_j^2 = -1,$$
the orthogonal normal form of $\latI_{2,9}$. Then $c_1,\dots,c_9$ are pairwise orthogonal vectors of square $-2$ in $T_\Co$, the nine reflections $s_{c_j}$ lie in $W(T_\Co)$, and
$$\iota = -\id_{T_\Co} = \epsilon\cdot s_{c_1}\cdots s_{c_9},\qquad
\epsilon\definedas -\id_{\langle u_1,u_2\rangle}\oplus\id_{\langle c_1,\dots,c_9\rangle}.$$
So $\iota\in W(T_\Co)$ if and only if $\epsilon\in W(T_\Co)$.

Consequently the question of @qst:b25-sign-holonomy is not about the odd rank of $T_\Co$ and not about its $E_8(2)$ summand: it is the single question whether the reflection group contains the element that negates one positive definite $2$-plane and nothing else, and a certificate for $\iota$ needs only a word for that element.
:::

::: {.proof}

$T_\Co = B(2)$ means $\beta_{T_\Co} = 2b_B$, so a $B$-basis vector of square $-1$ has $T_\Co$-square $-2$, and the displayed orthogonal decomposition is a $\ZZ$-basis of pairwise orthogonal vectors. The reflection of $T_\Co$ in $c_j$ is $x\mapsto x + \beta(x,c_j)c_j = x + 2b_B(x,c_j)c_j$, integral because $\beta(c_j,T_\Co)\subseteq 2\ZZ$, so $s_{c_j}\in W(T_\Co)$ by @prop:gamma-co-reflective-set, part 1.
Their product is $-1$ on $\langle c_1,\dots,c_9\rangle$ and $+1$ on its orthogonal complement, and composing with $\epsilon$ gives $-\id_{T_\Co}$ on both pieces.
Multiplication by an element of $W(T_\Co)$ is a bijection of $\Orth(T_\Co)$, so $\iota\in W(T_\Co)$ exactly when $\epsilon\in W(T_\Co)$.
:::

::: {.remark #rmk:sign-plane-answered title="The positive-plane question is answered"}

The question of @lem:sign-reduces-to-positive-plane is answered, in the positive: $\epsilon$ and $\iota$ are words in the reflections (@thm:coble-block-sign-in-w), while no loop gives $\iota$ (@thm:no-loop-carries-the-sign).
:::

::: {.corollary #cor:four-groups-decided title="The four arithmetic groups and the memberwise chamber obstruction"}

The Heegner group equals $\Gamma^\theta_\Co=\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$, and the congruence group is the union of this half with its $s_\zeta$-coset. The actual chamber-preserving $\Gamma^{\mathrm{dir}}_{\Co,2}$ equals the Heegner group at a member with $\Pic=S_\Co$, but is strictly smaller at $b_\star$ (@qst:chamber-subscript-image). The arithmetic group used in the orbifold/coarse monodromy comparison of @prob:B25 is the four-label group (the generic chamber group); the original memberwise comparison is false.
:::

::: {.corollary #cor:g3-g4-decided title="The Heegner and congruence entries versus the member's direct entry"}

With the notation $G_1=\Gamma^{\mathrm{geom}}_{\Co,2}$, $G_2=\Gamma^{\mathrm{dir}}_{\Co,2}$, $G_3=\Gamma^{\mathrm{Hdg}}_{\Co,2}$, $G_4=\Gamma^{\mathrm{cong}}_{\Co,2}$, we have $G_2=G_3$ at a member with $\Pic=S_\Co$ and $G_2\subsetneq G_3$ at $b_\star$. The inclusion $G_3\subsetneq G_4$ holds, of index two, independently of the chamber. In particular there is no identification $G_1=G_2=G_3$ uniform over all one-node members, even though the monodromy group of a connected family is independent of the chosen basepoint up to parallel transport.
:::

::: {.proof}

The first assertions are @thm:reflected-pair-integral-gluing and @qst:chamber-subscript-image. The index-two assertion follows from @cor:gamma-hdg-is-congruence and the positive-root reflection $s_\zeta\in G_4\setminus\Orth^+(T_\Co)$. These conclusions do not require asserting a new monodromy theorem.
:::

::: {.problem #prob:B26 title="B2.6. Direct stable-pair theorem"}
The universal divisor $R^\sharp$ is flat, uniformly $\bQ$-Cartier and ample, and the pairs $(V^\sharp,\epsilon R^\sharp)$ define a separated bounded KSBA moduli problem for $0<\epsilon\ll1$.
:::

### Cusps and reflection chambers {#sec-strategy-B-section3}

::: {.problem #prob:B31 title="B3.1. Integral Baily--Borel classification"}
Classify all primitive isotropic lines, planes, and flags under $\Gamma_{\Co,2}^{\mathrm{dir}}$, with explicit representatives and stabilizers.
:::

::: {.problem #prob:B32 title="B3.2. Vinberg theorem at each $0$-cusp"}
Run Vinberg's algorithm for each actual cusp lattice and arithmetic reflection group.
Prove termination, completeness of the simple roots, and compute the chamber automorphism group.
:::

::: {.problem #prob:B33 title="B3.3. Full-lattice lift theorem"}
Lift every cusp-lattice involution or description as a composite with a root reflection through the discriminant gluing to the labeled K3 lattice datum.
:::

::: {.problem #prob:B34 title="B3.4. Parabolic and elliptic exhaustion theorem"}
Enumerate all maximal parabolic and relevant elliptic subdiagrams modulo the arithmetic chamber automorphism group and verify agreement with the independently computed isotropic-plane orbits.
:::

### Integral-affine and dlt models {#sec-strategy-B-section4}

::: {.problem #prob:B41 title="B4.1. Mirror and polygon theorem"}
Construct, for every direct Coble cusp, the mirror anticanonical pair, moment polygons, Symington surgeries, and root-coordinate formulas.
:::

::: {.problem #prob:B42 title="B4.2. Integral-affine realization theorem"}
Realize every sufficiently divisible chamber point by a divisor model carrying the entire tuple of integral-affine data.
:::

::: {.problem #prob:B43 title="B4.3. Affine-symmetry characterization theorem"}
Characterize the direct Coble period locus exactly by the presence of the prescribed affine involutions and exceptional-root data.
:::

::: {.problem #prob:B44 title="B4.4. Algebraic involution theorem"}
Promote the affine symmetries to commuting regular involutions on general divisor models and control the birational-to-regular modification for special models.
:::

::: {.problem #prob:B45 title="B4.5. dlt quotient and relative-Proj theorem"}
Prove the dlt and slc properties, canonical bundle formula, positivity, and exact stable contractions.
:::

### Sections 5--7 analogues: semifans and boundary classification {#sec-strategy-B-section5}

::: {.problem #prob:B51 title="B5.1. Coble recognizability theorem"}
Prove that the divisor data of a direct Coble stable pair are recognizable from limiting Hodge and combinatorial data in the sense required by the Alexeev--Engel compactification theory.
:::

::: {.problem #prob:B52 title="B5.2. Geometric relevance theorem"}
Determine exactly which direct Coxeter walls change the stable pair and hence which roots are relevant.
:::

::: {.problem #prob:B53 title="B5.3. Generalized Coxeter semifan theorem"}
Prove that the direct regions of combinatorial constancy are the generalized Coxeter semifans of the direct chambers of @prob:B32.
:::

::: {.problem #prob:B54 title="B5.4. Direct KSBA normalization theorem"}
Construct the classifying map, prove properness, finiteness, generic injectivity, and absence of further coarsening.
:::

::: {.problem #prob:B61 title="B6.1. Coble component classification"}
Classify all finite and affine component pairs, including equations, quotient involutions, branch curves, ramification divisors, and contractions.
:::

::: {.problem #prob:B71 title="B7.1. Complete boundary theorem"}
List every Type II and Type III stable Coble surface and prove compatibility with the Baily--Borel and semitoroidal incidence diagrams.
:::

### Advantages and principal difficulties {#sec-strategy-B-assessment}

The autonomous strategy has three advantages.

1. The arithmetic group is defined geometrically rather than inherited.

2. Relevance and the stable divisor are intrinsic to Coble pairs.

3. The final comparison with Enriques moduli becomes a discrete rigidity theorem rather than part of every local construction.

Its principal difficulties are equally clear: direct monodromy, complete Vinberg calculations, algebraic realization of the fixed exceptional curve in degenerations, and a Coble-specific recognizable-divisor theorem.

## Strategy C: direct K3-to-Coble folding or composition with a root reflection {#sec-strategy-folding}

### Candidate mechanism {#sec-strategy-C-mechanism}

The identity $I_{\Co}=w_\alpha I_{\mathrm{En}}$ suggests that the Coble theory can be obtained from the K3 involution space $\mcf_{(2,2,0)}$ by direct composition with a root reflection, rather than by first folding to Enriques and then slicing by $\alpha^\perp$.

At a cusp, the candidate operation is $J_{\Co}=w_{\bar\alpha}J_{\mathrm{En}}$.

### Required chain {#sec-strategy-C-chain}

::: {.problem #prob:C1 title="C1. Classification of admissible involutions of the K3 cusp lattices"}
Classify involutions of the two reflective K3 cusp lattices whose fixed lattices have the Coble cusp types and whose full-lattice lifts preserve the labeled direct Coble data.
:::

::: {.problem #prob:C2 title="C2. Direct root-folding theorem"}
Classify all orbits of roots of the two reflective K3 cusp lattices under the direct Coble involution and prove that every negative folded vector is a Coble root and every Coble root arises in this way.
:::

::: {.problem #prob:C3 title="C3. Chamber-intersection theorem"}
Prove that the intersection of a Coxeter chamber of a reflective K3 cusp lattice with the direct Coble fixed subspace is a fundamental chamber for the direct Coble reflection group.
:::

::: {.problem #prob:C4 title="C4. Full-lattice and geometric realization theorem"}
Lift the cusp action to $L_{K3}$ and identify it with the geometric pair of involutions on divisor models.
:::

::: {.problem #prob:C5 title="C5. Comparison with the wall-link construction"}
Prove that the direct folded chamber agrees with the orthogonal link of the corresponding Enriques root wall after the comparison of labeled embeddings.
:::

### Projection formula versus Coxeter diagram {#sec-strategy-C-failure}

The orthogonal-projection formula for selected walls does not prove the root converse, chamber completeness, or full-lattice lifting.
It gives wall-slice diagrams, not Coxeter diagrams.
Strategy C succeeds only if C1--C5 are proved.

## Strategy D: computation-first arithmetic and Vinberg analysis {#sec-strategy-computational}

### Legitimate uses {#sec-strategy-D-legitimate}

Computation is well suited to the following tasks.

- verifying lattice signatures, discriminant groups, and primitive closures;

- computing centralizers of explicit lattice involutions;

- enumerating finite discriminant-form orbits once the integral stabilizer images are known;

- running Vinberg's algorithm in explicit cusp lattices;

- enumerating the parabolic and elliptic subdiagrams of an explicit diagram exhaustively;

- checking integral-affine polygon closure and involution symmetry;

- computing local invariant rings, divisor classes, and intersection numbers.

### Invalid substitutions {#sec-strategy-D-invalid}

Computation does not replace the following parametric statements.

- A finite $O(A)$ orbit computation does not identify integral cusps.

- A Gram matrix does not prove that a root list is a complete simple system.

- A finite list of monodromy vectors does not prove an integral-affine realization theorem.

- A family of explicit curves does not prove coverage of the moduli space.

- A local quotient calculation does not identify the universal KSBA divisor.

## Strategy E: hybrid direct-open and inherited-boundary approach {#sec-strategy-hybrid}

A potentially efficient hybrid is to prove the direct open period and monodromy theorem first, then use the AEGS stable family only to construct boundary models.
The comparison with the Heegner divisor is made at the open level before the boundary is analyzed.

The required chain is:

1. direct projective coverage and labeled rigidity;

2. equality of direct monodromy with the Heegner stabilizer group;

3. open-period factorization through $\mcf_{\mathrm{En},2}$;

4. restriction of the AEGS family to the direct period space identified in steps 1--3;

5. integral cusp and Vinberg calculations for the image of the labeled centralizer;

6. normalized toroidal restriction and semitoroidal compatibility;

7. generic reconstruction/no-further-coarsening.

This strategy reduces duplication of integral-affine existence theorems but still requires all arithmetic and comparison steps.
It is not equivalent to simply declaring the Coble compactification to be a closed subspace of the AEGS compactification.
