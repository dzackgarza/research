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

::: {.theorem #thm:B24 title="B2.4. Direct global Torelli theorem — the period image, decided"}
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

::: {.warning #warn:labeled-centralizer-orth-plus title="Withdrawn orientation warning: the labelled group lies in $\Orth^+$"}
This warning recorded three landed statements as unable to stand, on the ground that $-\id_{T_\Co}$ lies outside $\Orth^+(T_\Co)$. It does not, and the ground is a definition read outside its hypothesis.

$\Orth^+(L)$ is $\Theta_\bR(L)$, the kernel of the real spinor norm (@def:lattice-spinor-kernels), and $\spinornorm_\bR(-\id_L) = [(-1)^p]$ on a lattice of signature $(p,q)$, so $-\id_L\in\Orth^+(L)$ exactly when $p$ is even (@lem:minus-identity-spinor-norm). Here $p = 2$. The reading the warning used is [@AEGS25, §5.1], which defines $O^+(\Lambda)$ for a hyperbolic lattice of signature $(1,r-1)$, where the positive cone is one of the two halves of $\set{v: v^2>0}$; for signature $(2,9)$ that set is connected, and the corpus's identification of the two readings is @prop:spinor-plus-cone-components, stated for signature $(1,n)$. The element $s_\zeta$, on the other hand, is outside $\Orth^+(T_\Co)$ under the corpus's definition, $\spinornorm_\bR(s_\zeta) = [-\tfrac12\cdot 2] = [-1]$, which is what carries the $s_\zeta$-coset of @cor:four-groups-decided.

So the three statements stand as written:

1. The target of @def:labeled-centralizer-image, $O^+(T_\Co)$, is the correct one, and the image of the centralizer lies in it (@lem:minus-id-in-labeled-centralizer(2)).

2. @prop:direct-eq-heegner, the paragraph resolving @prob:group-identification, and @cor:four-groups-decided: $\Gamma^{\mathrm{dir}}_{\Co,2} = \Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$ holds at a generic member with $\Pic=S_\Co$, and not memberwise (@thm:chamber-subscript-image).

3. $-\id_{T_\Co}$ lies in $\Gamma^{\mathrm{cong}}_{\Co,2}$ and in its $\Orth^+$-half, so it forces no identification of the two halves and no equality $\Gamma^{\mathrm{dir}}_{\Co,2} = \Gamma^{\mathrm{cong}}_{\Co,2}$; the excess is the $s_\zeta$-coset. Since $s_\zeta$ has negative orientation character and $-\id_T$ has positive character, they are not equal modulo $\Gamma^{\mathrm{cong}}_{\Co,2}\cap\Orth^+(T_\Co)$.

What that unit owed was @qst:b25-sign-holonomy, since answered by @thm:no-loop-carries-the-sign and @thm:sign-is-isotropy; the three statements above are not repaired by that answer.
:::

::: {.lemma #lem:b25-O-connected title="The arrangement complement is connected"}

The arrangement complement $O$ of @thm:B24 is connected, dense in its component of $\bD(T_\Co)$, and $\Gamma_{\mathrm{lab}}$-invariant.
:::

::: {.proof}

By @thm:B24 the complement of $\mathrm{im}(p)$ is a union of Heegner divisors, so $O$ is the complement in the component of $\bD(T_\Co)$ of a union of walls (@not:coxeter-polytope-faces); that union is locally finite, each compact subset of the domain meeting only the walls of the classes whose periods satisfy a bound, and the complement of a locally finite union of proper closed analytic subsets (@def:closed-analytic-subset) of a connected complex manifold is connected and dense. It is $\Gamma_{\mathrm{lab}}$-invariant as a preimage.
:::

::: {.theorem #thm:B25 title="B2.5. Universal monodromy of the one-node cover-tuple stack"}

Let $\mathfrak R_2^{\mathrm{node}}$ be the analytic stack in @def:geometric-monodromy, and let $\Gamma_{\mathrm{lab}}\subset\Orth^+(T_\Co)$ be the restriction image of the ambient isometries preserving $(I_\Co,I_{\mathrm{dP}},H,\alpha)$ and the chosen period component. Then its universal anti-invariant integral local system has monodromy
$$
\Gamma^{\mathrm{geom}}_{\Co,2}
=\Gamma_{\mathrm{lab}}
=\Gamma^{\mathrm{Hdg}}_{\Co,2}
=\Gamma^{\mathrm{cong}}_{\Co,2}\cap\Orth^+(T_\Co).
$$
At a member with $\Pic=S_\Co$, this group also equals $\Gamma^{\mathrm{dir}}_{\Co,2}$; the memberwise equality fails at the special member of @thm:chamber-subscript-image. The integral local system belongs to the cover-tuple stack. Projectivizing it gives the image $P\Gamma_{\mathrm{lab}}=\Gamma_{\mathrm{lab}}/\{\pm\id_T\}$. These are not two monodromy representations of an integral local system on the coarse surface space.
:::

::: {.proof}

Let $N_{\mathrm{lab}}$ be the fine analytic space of the tuples in $\mathfrak R_2^{\mathrm{node}}$ with a full integral K3 marking carrying their labels to the fixed ones. Full markings remove automorphisms because the action of K3 automorphisms on $H^2$ is faithful. The required local families with both involutions are supplied by the finite-group version of the marked moduli theorem [@AEH24, arXiv:2110.13834v2, Theorem 5.5(1), manuscript pp. 16--17], together with marked local Torelli [@AE25, Theorems 3.9 and 3.11]. Here the group is $\langle I_\Co,I_{\mathrm{dP}}\rangle\cong(\ZZ/2)^2$, and its Hodge character sends each indicated generator to $-1$. The simultaneous eigenspace is $T_\Co\otimes\CC$, since $T_\Co\subset T_{\mathrm{dP}}$ in the labelled construction. The class $A=2H-\alpha$ is invariant under both involutions and ample on every one-node member, so the actual chamber meets the invariant lattice. Restrict the resulting fine local families to the open locus where $A$ remains ample and the one-node Horikawa model is defined. The prescribed relative contraction and quotient there are those of @prop:tuple-of-the-construction; the labels and the action are retained in the family. This uses the fine-space and étale-period assertion of the cited theorem, not a separated arithmetic-quotient assertion.

The period map from $N_{\mathrm{lab}}$ is injective by @lem:chamber-from-marked-period: $A$ is ample on every member, so a period-preserving label isometry preserves an ample class and is induced by a unique isomorphism of tuples. Its image is the arrangement complement $O$ of @thm:B24. The local period charts therefore identify $N_{\mathrm{lab}}$ with $O$ as a fine marked analytic space. In particular genuine local families cover paths in $O$. This assertion concerns the full marked objects; it does not identify the unmarked cover stack with a quotient by a restriction image on $T$.

Every loop in the cover-tuple stack preserves the four labels and the period component, so its anti-invariant transport lies in $\Gamma_{\mathrm{lab}}$. Conversely choose $g\in\Gamma_{\mathrm{lab}}$ and an ambient label-preserving lift $\gamma$. Starting from a marked tuple with period $x\in O$, re-marking by $\gamma$ gives another marked tuple with period $gx\in O$. Since $O$ is connected and open in a complex manifold (@lem:b25-O-connected), choose a path from $x$ to $gx$. Lift it through the marked local families. Its endpoint is the re-marked starting tuple by the injectivity just proved. Forgetting the marking and using that endpoint identification closes the path in the actual stack. Its anti-invariant transport is $g$ or $g^{-1}$, according to the endpoint convention. This proves the reverse inclusion. In particular the argument also applies to an element acting trivially on projective periods: the endpoint isomorphism, not a nontrivial path in the period domain, records its action on the integral fibre.

The equality of $\Gamma_{\mathrm{lab}}$ with the Heegner group is the four-label calculation @thm:reflected-pair-integral-gluing; its identification with the positive half of the congruence group is @cor:gamma-hdg-is-congruence. The comparison with the generic and special chamber-preserving images is @prop:direct-eq-heegner and @thm:chamber-subscript-image. Projectivization composes the integral representation with $\Orth(T)\to P\Orth(T)$. Its scalar kernel is $\{\pm\id_T\}$, and the deck involution realizes $-\id_T$ (@thm:sign-is-isotropy), which gives the stated projective image.
:::

::: {.question #qst:b25-sign-holonomy title="Sign holonomy for the cover stack and for a chosen presentation"}

For the actual one-node cover-tuple stack, the sign $\iota=\id_{S_\Co}\oplus(-\id_{T_\Co})$ is both deck inertia and transport around an actual family over $\CC^*$ (@thm:sign-is-isotropy; @thm:no-loop-carries-the-sign). The universal question is therefore decided affirmatively. The earlier assertion that no loop realizes it was false.

For the particular effective labelled plane-presentation family $B$ with its specified integral lift, the distinct question is @qst:gamma-co-sign-is-realised. Its projective image does not determine whether that lift contains $-\id_T$. The scalar-twist family need not factor through this specified presentation family.

The reflection-word calculation is also distinct. The Picard--Lefschetz reflections of the walls actually met by a chosen family belong to its monodromy, but this does not place every lattice reflection in that family's image. The nodal-pair transformations of square $-4$ can act nontrivially on the discriminant group, whereas $\iota$ acts trivially. Any expression for $\iota$ using them must therefore have trivial total discriminant action. The lattice-word problem is answered by @thm:coble-block-sign-in-w and @cor:coble-rel-section; using such a word to answer the presentation-family question additionally requires every factor to be realized in that family's specified integral representation.

The square obstruction recorded in the earlier argument remains valid, but is irrelevant to existence of that loop. If $u^2=\iota$ in $\Orth(\lkt)$, then $u$ commutes with $\iota$ and preserves its anti-invariant lattice $T_\Co$. Since $\rank T_\Co=11$,
$$
\det(u|_{T_\Co})^2=\det(-\id_{T_\Co})=-1,
$$
which is impossible over $\RR$. Thus $\iota$ is not the square of an ambient real isometry; it can nevertheless occur directly as order-two inertia and as family monodromy.

For an actual Enriques K3 cover, the analogous deck involution acts by $-\id$ on its anti-invariant lattice $T_\En$, by definition of that eigensublattice. This is a statement on the separate Enriques cover stack. It neither constructs an Enriques involution on the Coble K3 cover nor supplies an integral local system on a coarse Enriques space.

:::

::: {.theorem #thm:no-loop-carries-the-sign title="The deck sign in integral and projective monodromy"}

On $\mathfrak R_2^{\mathrm{node}}$, the universal anti-invariant integral local system has a loop with transport $-\id_T$, represented by an actual family over $\CC^*$ whose underlying Coble surface family is constant. This integral local system does not descend to the stack obtained by forgetting the cover's deck subgroup, or to the coarse moduli space. Its projective frame system does descend through deck rigidification. Descent of that projective system to a coarse space requires the remaining inertia to act trivially and is not asserted here.
:::

::: {.proof}

Fix a tuple $(X\to S,h_S,j,c)$ in $\mathfrak R_2^{\mathrm{node}}$. Pull it back to the double cover $\CC^*\to\CC^*$ given by $z\mapsto t=z^2$, and descend by the action
$$
(x,z)\longmapsto(\iota_\Co x,-z).
$$
All tuple data descend: $j$ commutes with $\iota_\Co$, the polarization is invariant, and the contraction is equivariant. This is finite étale descent in the defined stack. On the quotient surface $S$ the deck involution is the identity, so its descended family is $S\times\CC^*$. Lifting a loop of winding number one in the $t$-line interchanges $z$ and $-z$; the descent isomorphism is $\iota_\Co$, whose action on $T$ is $-\id_T$. This is also the scalar-branch twist of @rmk:d2b-sign-is-a-loop-of-a-family.

A local system pulled back along a morphism of stacks has trivial action by an automorphism mapped to the identity. Here the deck involution maps to the identity after forgetting its subgroup and on the coarse space, but acts by $-\id_T\ne\id_T$. Thus the integral system cannot descend. Projectivizing kills this scalar action, and the descent argument of @prop:coble-cover-vhs-rigidification applies with the retained auxiliary labels. Other inertia can still act projectively, so this proves descent through deck rigidification, not through an arbitrary coarse-space morphism.
:::

::: {.theorem #thm:sign-is-isotropy title="Deck inertia and the integral monodromy image"}

Every one-node cover tuple has the automorphisms
$$
\{\id,I_\Co,I_{\mathrm{dP}},I_\Co I_{\mathrm{dP}}\}\cong(\ZZ/2)^2.
$$
Its deck element $I_\Co$ acts by $-\id_T$ on the universal anti-invariant integral local system. The monodromy representation therefore contains that sign. The full image is $\Gamma_{\mathrm{lab}}$ by the marked-family argument in @thm:B25; containment of the sign alone would not prove that equality.
:::

::: {.proof}

The two involutions are the commuting automorphisms of @prop:tuple-of-the-construction. They preserve the class, the exceptional curve, the prescribed contraction, and each other's labels. Their distinct cohomological actions make the four displayed automorphisms distinct. By the definition of the anti-invariant lattice, $I_\Co$ restricts to $-\id_T$. A local system on the analytic stack assigns an automorphism of its fibre to each isotropy arrow, so this action is in its fundamental-group monodromy. The full-image statement uses @thm:B25, not a supposed integral local system on the coarse space.
:::

::: {.remark #rmk:the-dichotomy-of-prob-b25-is-the-coarse-versus-stacky-distinction-and-both-branches-are-compute title="Integral and projective monodromy have different coefficient objects"}

For the one-node cover-tuple stack, the integral image is $\Gamma_{\mathrm{lab}}$ and the projective image is $P\Gamma_{\mathrm{lab}}$. The latter kills deck inertia. It is not the monodromy of a descended integral lattice local system on the coarse moduli space, and the quotient map from a period domain to its coarse arithmetic quotient need not be an ordinary covering when stabilizers remain.

For the intrinsic cover stacks, the independently defined universal images are @thm:gamma-co-is-the-stack-monodromy. Comparing the auxiliary functor $\mathfrak R_2$ with those intrinsic stacks or with the contracted-pair functor still requires @prob:cover-singular-equivalence; equality of restriction images on $T$ does not prove an equivalence of stacks.
:::

::: {.warning #warn:no-word-for-the-sign title="withdrawn: no word in the reflection group gives the sign"}
This corollary is false and is withdrawn. It concluded $\epsilon\notin W(T_\Co)$ from $W(T_\Co)\subseteq H$, where $H$ was a subgroup of the holonomies of loops over the coarse moduli space with $H\cap\{\pm\id\}=\{\id\}$ and $H\{\pm\id\}=\Gamma^{\mathrm{dir}}_{\Co,2}$.

That premise has no source. @thm:no-loop-carries-the-sign proves that the integral system does not descend to the coarse space and that an actual cover family realizes $-\id_T$. Projectivization gives a quotient of an integral image, not a subgroup splitting it. Thus no subgroup $H\subseteq\Gamma_{\mathrm{lab}}$ with the stated properties is produced, and $W(T_\Co)\subseteq H$ was a statement about an unconstructed choice. `computations/reports/smwo_direct-period.md`, Theorem E, item 3, gives only the Picard--Lefschetz reflections of the walls the discriminant meets, and (D1) is decided false (@thm:d1-minus-four-half, @cor:d1-minus-two-half).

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

Consequently the lattice reflection-word question reduces to membership of the element negating this positive definite $2$-plane. This reduction does not identify a reflection group with the monodromy of a chosen family: the separate presentation question in @qst:b25-sign-holonomy still requires its reflection factors to occur in that specified integral representation.
:::

::: {.proof}

$T_\Co = B(2)$ means $\beta_{T_\Co} = 2b_B$, so a $B$-basis vector of square $-1$ has $T_\Co$-square $-2$, and the displayed orthogonal decomposition is a $\ZZ$-basis of pairwise orthogonal vectors. The reflection of $T_\Co$ in $c_j$ is $x\mapsto x + \beta(x,c_j)c_j = x + 2b_B(x,c_j)c_j$, integral because $\beta(c_j,T_\Co)\subseteq 2\ZZ$, so $s_{c_j}\in W(T_\Co)$ by @prop:gamma-co-reflective-set, part 1.
Their product is $-1$ on $\langle c_1,\dots,c_9\rangle$ and $+1$ on its orthogonal complement, and composing with $\epsilon$ gives $-\id_{T_\Co}$ on both pieces.
Multiplication by an element of $W(T_\Co)$ is a bijection of $\Orth(T_\Co)$, so $\iota\in W(T_\Co)$ exactly when $\epsilon\in W(T_\Co)$.
:::

::: {.remark #rmk:sign-plane-answered title="The positive-plane question is answered"}

The question of @lem:sign-reduces-to-positive-plane is answered affirmatively: $\epsilon$ and $\iota$ are words in the lattice reflections (@thm:coble-block-sign-in-w). Independently, the scalar-twist family realizes $\iota$ as integral monodromy on the cover-tuple stack (@thm:no-loop-carries-the-sign). Neither assertion decides the integral lift of the particular effective plane-presentation family.
:::

::: {.corollary #cor:four-groups-decided title="The four arithmetic groups and the memberwise chamber obstruction"}

The Heegner group equals $\Gamma^\theta_\Co=\Gamma^{\mathrm{cong}}_{\Co,2}\intersect\Orth^+(T_\Co)$, and the congruence group is the union of this half with its $s_\zeta$-coset. The actual chamber-preserving $\Gamma^{\mathrm{dir}}_{\Co,2}$ equals the Heegner group at a member with $\Pic=S_\Co$, but is strictly smaller at $b_\star$ (@thm:chamber-subscript-image). The universal cover-tuple monodromy of @thm:B25 is the four-label group (the generic chamber group); the original memberwise comparison is false.
:::

::: {.proof}

The block-compatible identification and the equality of the four-label and generic chamber-preserving group with the Heegner group are @prop:direct-eq-heegner and @thm:reflected-pair-integral-gluing. The real spinor character is a homomorphism to $\{\pm1\}$; the reflection $s_\zeta$ lies in the congruence group and has negative real spinor character. Its kernel is the Heegner group, so the congruence group is the disjoint union of that subgroup and its $s_\zeta$-coset. The strict inclusion at $b_\star$ is @thm:chamber-subscript-image. The monodromy comparison concerns the four-label group rather than the smaller memberwise group, so equality of those groups at every member is ruled out by that strict inclusion.
:::

::: {.corollary #cor:g3-g4-decided title="The Heegner and congruence entries versus the member's direct entry"}

With the notation $G_1=\Gamma^{\mathrm{geom}}_{\Co,2}$, $G_2=\Gamma^{\mathrm{dir}}_{\Co,2}$, $G_3=\Gamma^{\mathrm{Hdg}}_{\Co,2}$, $G_4=\Gamma^{\mathrm{cong}}_{\Co,2}$, we have $G_2=G_3$ at a member with $\Pic=S_\Co$ and $G_2\subsetneq G_3$ at $b_\star$. The inclusion $G_3\subsetneq G_4$ holds, of index two, independently of the chamber. In particular there is no identification $G_1=G_2=G_3$ uniform over all one-node members, even though the monodromy group of a connected family is independent of the chosen basepoint up to parallel transport.
:::

::: {.proof}

The first assertions are @thm:reflected-pair-integral-gluing and @thm:chamber-subscript-image. The index-two assertion follows from @cor:gamma-hdg-is-congruence and the positive-root reflection $s_\zeta\in G_4\setminus\Orth^+(T_\Co)$. These conclusions do not require asserting a new monodromy theorem.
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
