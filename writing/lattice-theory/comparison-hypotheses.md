# Integral lattice comparison {#sec-lattice-comparison-hypotheses}

## Genus and integral gluing

For a @{term:def:polarization/nondegenerate} @{term:def:even-bilinear-form/even} @{term:def:form-axioms/symmetric} $\ZZ$-lattice $L$, the finite quadratic form $q_L$ and ordered real @{term:def:signature} determine its genus [@Nik80, Corollary 1.9.4]. They need not determine an individual isometry class. In the @{term:def:definiteness/indefinite} case, Nikulin's uniqueness and isometry-lifting criteria use @{term:def:rank-of-free-module/rank}, the @{term:def:module-of-finite-length/lengths} of the primary @{term:def:metric-dual/discriminant-groups} and the stated local conditions [@Nik80, Theorem 1.14.2]. Two-elementarity is not a hypothesis of that general theorem. In particular, adding $U$ to two @{term:def:even-lattice/plural} of one genus gives the [stable]{.other-sense} isometry proved in @lem:even-genus-hyperbolic-stability.

For an @{term:def:even-lattice/even} @{term:def:overlattice} $P\subset L\subset P^\#$ the @{term:cons:embedding-gluing-data/gluing-datum} is the embedded @{term:def:discriminant/isotropic-subgroup} $H=L/P\subset A_P$ and
$$
q_L=H^\perp/H.
$$
This is @thm:nikulin-gluing [@Nik80, Proposition 1.4.1]. Its automorphism consequence also depends on the embedding: an isometry of $P$ extends to $L$ precisely when its induced action @{term:def:group-orbit/preserves} $H$. Indeed it acts on $P^\#$, and $L$ is the @{term:def:codomain-of-a-map/inverse-image} of $H$ under $P^\#\to A_P$. This proves both implications. For $P=S\perp T$, restrictions to $S,T$ must preserve the graph of the glue; merely knowing that the two abstract @{term:def:metric-dual/discriminant-groups} are isomorphic does not prove extension.

The two @{term:def:primitive-embedding/primitive-embeddings} with their @{term:def:orthogonal-complement/orthogonal-complements} in @ex:primitive-glue-discriminant-loss have the same pieces and abstract glue @{term:def:group/group} but nonisomorphic glued @{term:def:metric-dual/discriminant-groups}.

The nonsymmetric [domain]{.other-sense} requires a separate construction. Its left and right metric @{term:def:metric-dual/duals} need not agree; the mixed bidual calculation and the @{term:def:form-axioms/symmetric} self-pairing [domain]{.other-sense} are @def:metric-dual and @prop:discriminant-nondegenerate. Variable-value @{term:def:kernel-cokernel/cokernels} use the universal mixed-pairing quotient of @prop:bilmod-cokernels. They cannot be justified by abelianness of that form category.

## Orbit reduction and the group acting

For a fixed subgroup of an integral @{term:def:lattice-isometries}, a root vector, its unoriented line, an @{term:def:isotropic-subspace/isotropic} plane, a line-plane flag and a chamber can have different @{term:def:group-orbit/stabilizers}. Reduction to a finite discriminant action requires both an integral lifting theorem and control of the @{term:def:injective-map/fibres} of reduction. A finite @{term:def:group-orbit/orbit} count alone supplies neither.

::: {.lemma #lem:orbit-transport-under-integral-identification title="Transport by an integral similarity"}
Let $\phi:L\to L'$ be an @{term:def:isomorphism-of-objects/isomorphism} of @{term:def:free-module/free} integral modules, with pairings related by a fixed nonzero rational scalar:
$$
b'(\phi x,\phi y)=c\,b(x,y).
$$
Then conjugation by $\phi$ identifies $O(L)$ with $O(L')$ and transports @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, planes and flags, their incidence and @{term:def:group-orbit/stabilizers}. For a chosen subgroup $\Gamma\le O(L)$ the transported @{term:def:group/group} is exactly $\phi\Gamma\phi^{-1}$.
:::

::: {.proof proves="lem:orbit-transport-under-integral-identification"}
The scalar cancels in the isometry equation, so conjugation and its inverse give the @{term:def:group/group} @{term:def:isomorphism-of-objects/isomorphism}. An integral module @{term:def:isomorphism-of-objects/isomorphism} [preserves]{.other-sense} @{term:def:saturation} and therefore primitivity; the scalar @{term:def:group-orbit/preserves} the zero-pairing equations and incidence. The equality of @{term:def:group-orbit/stabilizers} follows by applying $\phi$ to the equation defining each fixed submodule or flag.
:::

The @{term:def:nodal-enriques-surface/nodal} Enriques application is @prop:nodal-two-elementary-arithmetic-model. Although $T_\Nod$ has @{term:def:metric-dual/discriminant-group} $\ZZ/4\oplus(\ZZ/2)^8$ and is not two-elementary, the [exact]{.other-sense} scaled @{term:def:metric-dual/dual} model identifies its full integral @{term:def:lattice-isometries} with that of the specified two-elementary @{term:def:lattice/lattice}. The integral intertwiner between the two displayed embeddings is @prop:nodal-embedding-forms. The corresponding universal monodromy and stable-boundary [comparisons]{.other-sense} are @qst:nodal-family-period-comparison and @qst:nodal-ksba-comparison.

The Coble cusp calculations distinguish the finite discriminant @{term:def:codomain-of-a-map/image}, its integral linear @{term:def:hsd-parabolic-subgroup/parabolic} preimage, and the integral unipotent @{term:def:kernel-cokernel}. The [exact]{.other-sense} @{term:conv:stable-subgroup/stable} @{term:def:hsd-parabolic-subgroup/parabolic} @{term:def:codomain-of-a-map/image} is @prop:stable-parabolic-image. The chamber and root-orbit counts depend on which of these @{term:def:group/groups} acts. The effectiveness of the corresponding @{term:not:coxeter-polytope-faces/walls} in @{term:def:ksba-compactification/stable} limits is a geometric [comparison]{.other-sense}.

## Isometry classes, Grothendieck groups and higher forms

| Construction | What it retains | [Comparison]{.other-sense} |
|:---|:---|:---|
| Isometry groupoid of one integral genus | Every class and its @{term:def:endomorphism-monoid/automorphism-group} | @cons:adelic-gluing-genus gives the double-coset groupoid and @{term:def:group-orbit/stabilizers}. Its @{term:def:mass/mass} is not a group-completed class. |
| Orthogonal-sum @{term:def:group/group} completion | [Stable]{.other-sense} additive classes | @prop:integral-form-monoidal-k0 gives the integral [even]{.other-sense} @{term:def:group/group}. Local genera can merge after [stabilization]{.other-sense} by @ex:integral-form-group-completion-loses-genus. |
| Rational @{term:def:orthogonal-complement/orthogonal} squares | Rational @{term:def:form-axioms/symmetric-forms} under @{term:def:orthogonal-sum} | @prop:lattice-squares-rationalization-index computes the @{term:def:group/group} and integral @{term:def:index} defect. |
| Integral @{term:def:orthogonal-complement/orthogonal} squares, with either arbitrary or @{term:def:saturation/primitive} arrows | Rational form class and [exact]{.other-sense} determinant valuations | @thm:integral-lattice-squares-k0 computes the zeroth @{term:def:group/group}. @{term:def:primitive-embedding/initial-primitive-embeddings} with embedded discriminant glue are the subject of @qst:lattice-scissors-squares. |
| Local Jordan data | Intrinsic graded forms; a chosen splitting is extra data | @prop:canonical-jordan-graded-functor and @thm:jordan-finite-congruence-higher prove the finite-congruence [comparison]{.other-sense}. The discrete integral higher [comparison]{.other-sense} is @qst:jordan-higher-gw. |
| Adelic form descent | Compatible rational and completed integral forms | @thm:adelic-form-groupoid-descent proves groupoid descent. @thm:adelic-form-spectral-pi0 proves the nonpositive spectral [comparison]{.other-sense} over $\ZZ$; the positive-degree and general-number-ring [comparisons]{.other-sense} are @qst:adelic-descent-nonunimodular-forms. |
| Witt quotient | The specified @{term:def:lagrangian/metabolic} @{term:def:equivalence-relation} | @thm:witt-group-of-z concerns [symmetric]{.other-sense} unimodular forms. The nonsymmetric @{term:def:group/group} retains the infinite elementary-two quotient of @prop:bilinear-witt-asymmetry-quotient. |

The zero functor gives a functor from @{term:def:lattice/lattice} groupoids to a @{term:def:stable-infinity-category/stable} category; @{term:def:polarization/perfect} lines give a monoidal example with nonzero @{term:def:witt-class}; and @prop:even-discriminant-algebraic-boundary gives the [ordinary]{.other-sense} quadratic Poincaré-groupoid factorization. The odd-refinement obstruction is @prop:odd-discriminant-refinement-obstruction. The stronger assertion that the entire stabilized @{term:def:lattice/lattice} @{term:def:core/core} is a full @{term:def:core/core} of a @{term:def:stable-infinity-category/stable} category is disproved at @prop:stable-realization-of-hyperbolic-localization.

## Geometric and higher comparisons

| [Comparison]{.other-sense} | Results and questions |
|:---|:---|
| @{term:def:nodal-curve/initial-nodal} embeddings and @{term:def:group/groups} | @prop:nodal-embedding-forms gives an integral intertwiner. @prop:nodal-transcendental-not-two-elementary and @prop:nodal-two-elementary-arithmetic-model distinguish the discriminant form from the scaled-dual model with the same full @{term:def:lattice-isometries}. The family, cusp and stable-boundary [comparisons]{.other-sense} are @qst:nodal-family-period-comparison, @qst:nodal-cusp-incidence and @qst:nodal-ksba-comparison. |
| Coble–Mukai naturality | @prop:coble-mukai-lattice gives $\CM(S)\cong E_{10}$. The Picard extension criteria and finite @{term:def:group/groups} are @prop:coble-labelled-picard-extension, @prop:coble-setwise-picard-extension and @thm:coble-finite-boundary-group. @qst:coble-mukai-naturality compares the automorphism and universal transport @{term:def:permutation-representation/representations} on common family stacks. |
| Additive @{term:def:lattice/lattice} invariants | @prop:integral-form-monoidal-k0 computes the integral [even]{.other-sense} @{term:def:group/group}. The higher [comparisons]{.other-sense} are @qst:jordan-higher-gw and @qst:adelic-descent-nonunimodular-forms. |
| @{term:def:stable-infinity-category/initial-stable} categories with duality | The functor, perfect-line and quadratic Poincaré-groupoid constructions are in @sec-open-statements. A lift of the boundary construction retaining higher quadratic @{term:def:cells/morphism} coherences is a further question. |
| Mapping and truncation | @prop:completion-is-not-mapping-core distinguishes groupoid completion from the @{term:def:core/core}. @qst:higher-arrow-and-truncation-model asks for the unbounded arrow construction and truncation @{term:def:adjunction/adjunctions}. |
| Higher family classification | @prop:no-full-slice-cocartesian-classifier excludes the full slice; @thm:strong-cocartesian-classifier gives the finite-dimensional strong classifier. @qst:unbounded-higher-family-classifier asks for a compatible unbounded @{term:def:classifying-object/universal-family}. |
| @{term:def:minimal-resolution-of-surface-singularity/initial-minimal-resolutions} | @thm:minimal-free-resolution-existence-splitting gives the Noetherian finite-generation result. @ex:minimal-resolution-nonexistence-idempotent-maximal-ideal disproves existence over an arbitrary local ring. |
| Nonsymmetric Witt theory | @prop:bilinear-witt-asymmetry-quotient distinguishes the nonsymmetric @{term:def:group/group} from [symmetric]{.other-sense} @{term:def:signature} theory. |
| Mixed @{term:def:free-module/free} and @{term:def:torsion-module/torsion} @{term:def:isotropic-subspace/isotropic} objects | @qst:mixed-isotropic-lines asks for formed-module flags and their discriminant-reduction maps with specified value modules, @{term:def:codomain-of-a-map/sources} and decorations. |
| Dolgachev–Zhang classification | @qst:coble-negative-curves-finite states the finite-automorphism negative-curve theorem for reduced-boundary K3-type @{term:def:coble-surface/coble-surfaces} and the classification questions for the other Coble [domains]{.other-sense}. |
