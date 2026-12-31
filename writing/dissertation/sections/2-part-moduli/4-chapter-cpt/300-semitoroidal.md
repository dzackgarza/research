### Semitoroidal Compactifications {#setion-5-3}

Let $T$ be an even lattice of signature $(2,n)$, choose one component $D^+$ of its Type IV domain, and let $\Gamma\leq\Orth^+(T)$ be arithmetic. For a primitive isotropic vector $\delta$, put $K_\delta=\delta^\perp/\ZZ\delta$, of signature $(1,n-1)$, and let $C_\delta$ be the positive-cone component determined by $D^+$. Its rational closure $C_\delta^+$ is the union with its rational boundary rays. The quotient $I^\perp/I$ for an isotropic **plane** $I$ is negative definite and is used in the Type II compatibility condition; it is not a second Lorentzian positive-cone space [@AE23, §5]. No reflectivity assumption is needed for the definitions.

::: {.definition #def:semifans title="Semifans"}

A semifan at $\ZZ\delta$ is a decomposition of $C_\delta^+$ into rational convex cones, closed under faces and intersections and locally finite inside $C_\delta$, whose cones are locally polyhedral in $C_\delta$. The cones may have infinitely many walls. We use this with arithmetic admissibility and Type II compatibility as specified in @def:gamma-admissible-semifans, following [@Loo02, Definition 6.1; @AE23, Definitions 5.9 and 5.11]. If the cones are rational polyhedral, this is the fan case. Full support and local finiteness inside the open positive cone are retained; local finiteness at a rational isotropic boundary ray is not required.
:::

::: {.remark #rmk:300-semitoroidal}

Projectivization identifies $C_\delta/\RR_{>0}$ with hyperbolic space. The semifan gives a decomposition into convex locally polyhedral cells. At a rational isotropic ray associated to an isotropic plane $I\supset\ZZ\delta$, intersecting with a horosphere produces a tiling of $(I^\perp/I)_\RR$. Its cells can be unbounded in a common rational direction; this is where the sublattice $H_I$ in the next definition enters [@AE23, §5C].
:::

::: {.definition #def:gamma-admissible-semifans title="$\Gamma$-admissible semifans"}

A $\Gamma$-admissible system consists of semifans $\mathfrak F_\delta$ with support $C_\delta^+$ for the primitive isotropic lines, invariant as a collection under $\Gamma$, with finitely many $\Gamma$-orbits of cones. It also satisfies the following compatibility condition. For each primitive isotropic plane $I$, and each primitive $\delta\in I$, the horospherical tiling $\mathfrak F_{\delta,I}$ has tiles of the form $B\times(H_{I,\delta}\otimes\RR)$, with $B$ a bounded polytope and $H_{I,\delta}\subset I^\perp/I$ primitive. The sublattice $H_{I,\delta}=H_I$ must be independent of $\delta$ [@AE23, Definition 5.11]. This is not a projection of every cone of $K_\delta$ to $I^\perp/I$: the latter is a subquotient, and the relevant construction uses cones approaching the given isotropic ray.
:::

Every admissible fan is a semifan, with $H_I=0$. At the other extreme, the whole rational closure $C_\delta^+$ at each line gives the Baily–Borel semifan, with $H_I=I^\perp/I$. In general that cone is not rational polyhedral, so this extreme is not a toroidal fan [@AE23, Example 5.12].

#### Construction

::: {.theorem #thm:existence-of-semitoroidal-compactifications-loo03 title="Existence and strata of semitoroidal compactifications"}

A $\Gamma$-admissible system $\mathfrak F$ as above determines a normal compactification $F^{\mathfrak F}$ of $F=\Gamma\backslash D^+$. Its strata correspond to the arithmetic orbits of the semifan data. At a Type III cone $\sigma$, put $K_{\delta,\sigma}=K_\delta/(K_\delta\cap\operatorname{span}_\RR\sigma)$. The associated stratum is a finite quotient of the torus $K_{\delta,\sigma}\otimes\CC^*$. Over a Type II cusp and its elliptic curve $E$, the corresponding fibre is a finite quotient of $((I^\perp/I)/H_I)\otimes E$; these fibres vary over the modular curve. A refinement $\mathfrak G$ of $\mathfrak F$ induces $F^{\mathfrak G}\to F^{\mathfrak F}$ and the corresponding quotient maps on strata. A cone may have infinite stabilizer while its stratum is still a finite torus quotient [@Loo02, Theorem 6.7 and Lemma 6.6; @AE23, Theorem 5.13].
:::

::: {.proof}

This is the cited semitoroidal construction with the full-support and common-$H_I$ hypotheses above. The torus quotient uses the saturated integral span of $\sigma$; the Type II formula uses the common primitive $H_I$. These are exactly the lattices in [@AE23, Theorem 5.13].
:::

::: {.definition #def:semitoroidal-compactifications title="Semitoroidal compactifications"}

The normal compactification $F^{\mathfrak F}$ of the preceding theorem is the **semitoroidal compactification** attached to $\mathfrak F$. For a fan it is toroidal. For a general semifan it is obtained by the semitoroidal contraction construction of [@Loo02, §6]; the assertion that every nonpolyhedral cone defines an ordinary toric embedding is not part of this definition. Local models and their gluing retain the Type II compatibility data.
:::


::: {.theorem #thm:birational-tower-characterization-ae23-theorem-5-14 title="Birational tower characterization [@AE23, Theorem 5.14]"}
Let $\FG$ be a Type $\IV$ arithmetic quotient, and let $\cpt{\FG}$ be any normal compactification of $\FG$.
The following are equivalent:

1. There exist proper morphisms of normal compactifications
   $$
   \torcpt{\FG} \too \cpt{\FG} \too \bbcpt{\FG}
   $$
   where $\torcpt{\FG}$ is a toroidal compactification and $\bbcpt{\FG}$ is the Baily–Borel compactification.

2. There exists a collection of $\Gamma$-admissible semifans $\semitorfan$ such that $\semitorcpt{\FG} \iso \cpt{\FG}$.

:::

::: {.proof}

This is [@AE23, Thm. 5.14].
For $(2)\Rightarrow(1)$ refine the semifans to a fan. For $(1)\Rightarrow(2)$, the proof of the cited theorem groups adjacent maximal toroidal cones when their common codimension-one stratum is contracted, proves that the resulting unions are convex and locally polyhedral, and verifies the common-$H_I$ condition at Type II cusps. It is this contraction argument, not an unspecified linear image of cones, that constructs the semifan.
:::

::: {.theorem #thm:recognition-theorem-for-ksba-compactifications-ae23-theorem-9-1 title="Recognition theorem for KSBA compactifications [@AE23, Theorem 9.1]"}
Let $R$ be a canonical recognizable polarizing divisor for a lattice-polarized K3 moduli problem $F_\Gamma$. There is a unique admissible semifan $\mathfrak F_R$ such that $F_\Gamma^{\mathfrak F_R}\to\overline F_\Gamma^R$ is the normalization of the corresponding stable-pair compactification [@AE23, Theorem 9.1]. The normalization sends semitoroidal strata to slc strata [@AE23, Corollary 9.2]. Its maximal cones are exactly the maximal top-dimensional convex cones whose integral interior points have constant slc combinatorial type as a function of $\lambda$ [@AE23, Theorem 9.3]. Different strata can have the same combinatorial type; the theorem does not identify every whole level set with a single cone.
:::

::: {.proof}

Apply [@AE23, Theorem 9.1] to the chosen recognizable divisor and its stable-pair closure. Corollary 9.2 supplies the stratum map; Theorem 9.3 supplies the maximal-convex-cone description. The possible failure of injectivity of the stratum function is stated immediately before that theorem.
:::

::: {.remark #rmk:300-semitoroidal-2}

For the generic primitively degree-$2d$ polarized K3 surface, let $R_{\mathrm{rc}}$ be the sum of the irreducible rational members of $|L|$. The count is $n_d$; the special-fibre extension uses the multiplicities specified by the stable-map construction [@AE23, Definitions 10.3 and 10.6]. Recognizability is Theorem 10.11, and therefore
$$
F_{2d}^{\mathfrak F_{\mathrm{rc}}}
\simeq\operatorname{Norm}\bigl(\overline F_{2d}^{R_{\mathrm{rc}}}\bigr).
$$
The precise constancy statement is @thm:semifan-stratum: maximal cones are maximal convex regions with constant combinatorial type on their integral interiors. Distinct cones can still have the same type; no isomorphism of all stable pairs in a cone is asserted.

The following are established ramification comparisons, with different divisors and moduli problems:

| Moduli problem and divisor | Published comparison |
| --- | --- |
| Degree-two K3 surfaces, ramification divisor $R\in|3L|$ | The Coxeter fan refines the ramification semifan; its semitoroidal compactification normalizes the KSBA closure [@AET23, Theorem 1.2, p. 3; §4D]. |
| K3 surfaces with a nonsymplectic involution and a fixed component $C_g$, $g\ge2$, including the hyperelliptic quartic case $S=U(2)$ | The normalized KSBA closure for $(X,\epsilon C_g)$ has the explicit ramification semifan, coarsened by the stated reflection semifans [@AE22, Theorem 9.10, p. 56]. |
| Numerically degree-two Enriques surfaces with their canonical ramification divisor | The five folded generalized Coxeter semifans give the normalization of the stable-pair closure [@AEGS25, Lemma 5.5 and Theorem 5.9, pp. 611--612]. |

For elliptic K3 surfaces with the section-and-singular-fibre divisor, [@ABE22, Theorem 1.2 and §4C] instead gives a nine-cone subdivision of each Coxeter chamber. Moreover the recognizable divisor $R_{\mathrm{rc}}$ on $F_2$ fails the coarsening property: its unigonal restriction is that elliptic fan [@AE23, Theorem 10.16, pp. 37--38; @lem:rcop-refinement-criterion]. The comparison is on that hyperplane; it is neither a determination of the entire ambient rational-curve semifan nor a counterexample at a Coble cusp. The general Coble refinement/coarsening and stable-pair comparison remains @qst:coble-n-semifan-identification.
:::

#### Generalized Coxeter semifans and relevant roots

::: {.definition #def:relevant-irrelevant title="Relevant and irrelevant simple roots for a specified coarsening"}

Fix the cusp lattice, its actual arithmetic image, a specified integral reflection group $W$, its simple roots $\Phi$, and a chamber $\mathfrak C$. A partition $\Phi=I\sqcup J$ is first combinatorial data: $I$ is the relevant set and $J$ the irrelevant set. For a stable-pair application one proves that its semifan coarsens this Coxeter decomposition and that the chambers $w\mathfrak C$ and $ws_j\mathfrak C$ merge exactly for $j\in J$. These are the hypotheses of @thm:semifan-recognizable-divisor. They are not a circular definition in terms of every model, and the full reflection group need not equal the stable discriminant kernel or the arithmetic cusp image.
:::

::: {.definition #def:generalized-coxeter-semifan-aet23-def-4-16 title="Generalized Coxeter semifan"}

With $W_J=\langle s_j:j\in J\rangle$, put $L_J=\bigcup_{h\in W_J}h\mathfrak C$. Under the reflection/chamber hypotheses of @def:generalized-coxeter-semifan, the maximal generalized cones are $wL_J$ and the other cones are their actual faces. The image of an original face $F$ is the smallest generalized cone containing its relative interior. A relevant facet can enlarge when adjacent irrelevant directions are glued. This construction does not retain every other old face unchanged [@AET23, Definition 4.16 and Proposition 4.17(1)--(3), pp. 26--27].

For an elliptic or parabolic subdiagram, relevant content removes connected components made entirely of irrelevant vertices. It keeps irrelevant vertices that lie in a mixed connected component [@AE22, Definition 9.3, p. 53]. Arithmetic equivariance and the common-$H_I$ condition at isotropic planes are additional requirements for a compactification.
:::

::: {.remark #rmk:300-semitoroidal-3}

If $J=\varnothing$, the construction recovers the Coxeter decomposition. If $J=\Phi$ and the Coxeter chambers cover $C^+$, its single maximal cone is $C^+$, with its boundary faces, giving the Baily--Borel semifan. This is generally not a rational polyhedral fan.

An infinite $W_J$ can give cones with infinitely many walls while the semifan remains locally finite inside the open positive cone. Finite $W_J$ and rational polyhedral Coxeter cones imply rational polyhedral generalized cones. The exact criterion for the ramification systems in [@AE22] is Remark 9.11, p. 57. Once the geometric identification is proved, the semifan describes changes of stable combinatorial type. A generic relevant-wall crossing is not, by definition, a flip or flop of stable models, and constancy of stable type does not imply constancy of a Kulikov triangulation or of the stable pair's isomorphism class.
:::

#### Compatible systems and refinement

::: {.definition #def:semifanposet title="The refinement order"}

Fix the rational cone, lattice and admissibility conditions. Write $\Sigma\leq\Sigma'$ when every cone of $\Sigma$ is contained in a cone of $\Sigma'$, so that $\Sigma$ refines $\Sigma'$. The whole-cone semifan, with its faces, is the greatest element when it is allowed. There is no asserted finest fan: whenever an admissible rational polyhedral fan admits a new rational interior ray, an equivariant star subdivision gives a proper refinement. In particular a universal maximal toroidal compactification does not follow from this order.
:::

::: {.definition #def:semitoroidalposet title="The semitoroidal compactification poset"}

Let $\mathcal S_\Gamma$ consist of normal semitoroidal compactifications of the fixed arithmetic quotient, with its identified dense open set and Baily--Borel map, arising from compatible $\Gamma$-admissible semifan systems. The order induced by $\mathfrak F\leq\mathfrak G$ is the morphism
$$F^{\mathfrak F}\longrightarrow F^{\mathfrak G}.$$
Thus the Baily--Borel compactification is the greatest element in this convention. There is no maximal toroidal object asserted. The terms greater and smaller refer to this specified order, not to a reversed geometric convention.
:::

::: {.definition #def:coxetersemiposet title="Compatible Coxeter coarsening data"}

For one representative of each arithmetic $0$-cusp orbit, fix its actual reflection group, simple-root set $\Phi_\eta$ and Coxeter semifan. Let $\mathcal P_\Gamma$ be the subposet of
$$\prod_{[\eta]}2^{\Phi_\eta}$$
consisting of tuples $(J_\eta)$ whose generalized Coxeter semifans are $\Gamma$-equivariant, have the required finite orbit/local finiteness properties, and satisfy the common-$H_I$ condition for every isotropic plane. Order these tuples by componentwise inclusion of irrelevant sets. The domain is a compatible subset of a product, not a coproduct; an arbitrary independent choice of nodes at the cusps need not be compatible.
:::

::: {.proposition #prop:coxsemiposetmap title="Compatible Coxeter coarsenings give semitoroidal morphisms"}

There is an order-preserving map $\Psi:\mathcal P_\Gamma\to\mathcal S_\Gamma$. If $J_\eta\subseteq J'_\eta$ at every cusp, then the associated system for $J$ refines the system for $J'$, and hence there is a proper birational morphism $F^{\mathfrak F(J)}\to F^{\mathfrak F(J')}$ extending the identity on the fixed open quotient. When admissible, the tuple of empty irrelevant sets gives the Coxeter compactification, which is toroidal only if its cones are rational polyhedral. The tuple of all roots gives Baily--Borel.
:::

::: {.proof}

The defining conditions of $\mathcal P_\Gamma$ are precisely those required for the semitoroidal construction. If $J\subseteq J'$, then $W_J\subseteq W_{J'}$ and each generalized chamber for $J$ is contained in the corresponding one for $J'$. The same holds for their translates and faces, giving refinement. Apply [@AE23, Theorem 5.13; @Loo02, Lemma 6.6]. Properness follows for the morphism between the compactifications, and it is birational because it is the identity on their common dense open set. Compatibility at a shared isotropic plane is a checked hypothesis, not a consequence of the cusp decompositions having common names.
:::

::: {.remark #rmk:300-semitoroidal-4}

The image of $\Psi$ is the class constructed from these compatible Coxeter coarsenings. The construction asserts neither injectivity nor that every semitoroidal compactification is of this form: arithmetic symmetries can identify partitions, and other semifans can refine a chamber or be incomparable with its decomposition. For the Coble problem the remaining requirement is to construct the actual stable-pair semifan and prove its relation to this specified arithmetic construction, including its divisor and family comparisons.
:::
