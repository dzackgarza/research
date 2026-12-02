# Which lattice hypotheses do the work? {#sec-lattice-comparison-hypotheses}

The discriminant exponent is one invariant of an integral lattice. It does not, by itself, determine the scope of an embedding, orbit, genus or moduli theorem. This chapter compares the precise mechanisms used in the surrounding research: symmetric versus nonsymmetric forms; integral gluing versus an abstract discriminant group; full orthogonal groups versus their specified subgroups; and actual isometry groupoids versus group completion.

## Genus and integral gluing

For a nondegenerate even symmetric $\ZZ$-lattice $L$, the finite quadratic form $q_L$ and ordered real signature determine its genus [@Nik80, Corollary 1.9.4]. They need not determine an individual isometry class. In the indefinite case, Nikulin's uniqueness and isometry-lifting criteria use rank, the lengths of the primary discriminant groups and the stated local conditions [@Nik80, Theorem 1.14.2]. Two-elementarity is not a hypothesis of that general theorem. In particular, adding $U$ to two even lattices of one genus gives the stable isometry proved in @lem:even-genus-hyperbolic-stability.

For an even overlattice $P\subset L\subset P^\#$ the actual datum is the embedded isotropic subgroup $H=L/P\subset A_P$ and
$$
q_L=H^\perp/H.
$$
This is @thm:nikulin-gluing [@Nik80, Proposition 1.4.1]. Its automorphism consequence also depends on the embedding: an isometry of $P$ extends to $L$ precisely when its induced action preserves $H$. Indeed it acts on $P^\#$, and $L$ is the inverse image of $H$ under $P^\#\to A_P$. This proves both implications. For $P=S\perp T$, restrictions to $S,T$ must preserve the graph of the glue; merely knowing that the two abstract discriminant groups are isomorphic does not prove extension.

The two primitive embeddings with their orthogonal complements in @ex:primitive-glue-discriminant-loss have the same pieces and abstract glue group but nonisomorphic glued discriminant groups. This is a failure to retain an embedded subgroup, rather than a failure caused by an odd discriminant prime.

The nonsymmetric domain requires a separate construction. Its left and right metric duals are distinct; the mixed bidual calculation and the symmetric self-pairing domain are @def:metric-dual and @prop:discriminant-nondegenerate. Variable-value cokernels use the universal mixed-pairing quotient of @prop:bilmod-cokernels. They cannot be justified by abelianness of that form category.

## Orbit reduction and the group acting

An orbit theorem names an integral lattice, a group, and the object on which it acts. A root vector, its unoriented line, an isotropic plane, a line-plane flag and a chamber have different stabilizers. Reduction to a finite discriminant action requires both an integral lifting theorem and control of the fibres of reduction. A finite orbit count alone supplies neither.

::: {.lemma #lem:orbit-transport-under-integral-identification title="What an integral comparison transports"}
Let $\phi:L\to L'$ be an isomorphism of free integral modules, with pairings related by a fixed nonzero rational scalar:
$$
b'(\phi x,\phi y)=c\,b(x,y).
$$
Then conjugation by $\phi$ identifies $O(L)$ with $O(L')$ and transports primitive isotropic lines, planes and flags, their incidence and stabilizers. For a chosen subgroup $\Gamma\le O(L)$ the transported group is exactly $\phi\Gamma\phi^{-1}$. Identifying it with a different proposed subgroup is an additional assertion.
:::

::: {.proof}
The scalar cancels in the isometry equation, so conjugation and its inverse give the group isomorphism. An integral module isomorphism preserves saturation and therefore primitivity; the scalar preserves the zero-pairing equations and incidence. The equality of stabilizers follows by applying $\phi$ to the equation defining each fixed submodule or flag. Nothing in this argument identifies kernels of two separately defined discriminant representations.
:::

The nodal Enriques application is @prop:nodal-two-elementary-arithmetic-model. Although $T_\Nod$ has discriminant group $\ZZ/4\oplus(\ZZ/2)^8$ and is not two-elementary, the exact scaled dual model identifies its **full** integral orthogonal group with that of the specified two-elementary lattice. The integral intertwiner between the two displayed embeddings is @prop:nodal-embedding-forms. These results remove the old arithmetic obstruction. They do not identify the universal monodromy of every nodal family enhancement or classify its stable boundary.

The Coble cusp calculations distinguish the finite discriminant image, its integral linear parabolic preimage, and the integral unipotent kernel. The exact stable parabolic image is @prop:stable-parabolic-image. The arithmetic chamber and root-orbit theorems must be applied to those images, not automatically to the full orthogonal group of the cusp lattice. Geometric wall relevance is a further assertion about stable limits.

## Isometry classes, Grothendieck groups and higher forms

The following comparisons have different targets.

| Construction | What it retains | Proved comparison and remaining question |
|:---|:---|:---|
| Isometry groupoid of one integral genus | Every class and its automorphism group | @cons:adelic-gluing-genus gives the double-coset groupoid and stabilizers. Its mass is not a group-completed class. |
| Orthogonal-sum group completion | Stable additive classes | @prop:integral-form-monoidal-k0 gives the full integral even group. Actual local genera can merge after stabilization by @ex:integral-form-group-completion-loses-genus. |
| Rational orthogonal squares | Rational symmetric forms under orthogonal sum | @prop:lattice-squares-rationalization-index proves the exact group and integral index defect. |
| Integral orthogonal squares, with either arbitrary or primitive arrows | Rational form class and exact determinant valuations | @thm:integral-lattice-squares-k0 computes the complete zeroth group. Primitive embeddings with retained discriminant glue retaining embedded glue remain @qst:lattice-scissors-squares. |
| Local Jordan data | Intrinsic graded forms; a chosen splitting is extra data | @prop:canonical-jordan-graded-functor and @thm:jordan-finite-congruence-higher prove the finite-congruence comparison. The original discrete integral higher comparison remains @qst:jordan-higher-gw. |
| Adelic form descent | Compatible actual rational and completed integral forms | @thm:adelic-form-groupoid-descent proves groupoid descent. @thm:adelic-form-spectral-pi0 proves the nonpositive spectral comparison over $\ZZ$; the positive-degree and general-number-ring obligations are @qst:adelic-descent-nonunimodular-forms. |
| Witt quotient | The specified metabolic equivalence relation | @thm:witt-group-of-z concerns symmetric unimodular forms. The nonsymmetric group retains the infinite elementary-two quotient of @prop:bilinear-witt-asymmetry-quotient. |

The original stabilization questions have answers on their stated domains: the zero functor settles literal functor existence; perfect lines give a monoidal example with nonzero Witt class; and @prop:even-discriminant-algebraic-boundary gives the ordinary quadratic Poincaré-groupoid factorization. The odd-refinement obstruction is @prop:odd-discriminant-refinement-obstruction. The stronger assertion that the entire stabilized lattice core is a full core of a stable category is disproved at @qst:stable-realization-of-hyperbolic-localization. These answers do not construct an unbounded higher universe.

## The concrete comparisons and their owners

| Research comparison | Established result or precise failure | Remaining mathematical target |
|:---|:---|:---|
| Two nodal embeddings ([research#685](https://github.com/dzackgarza/research/issues/685)) | @prop:nodal-embedding-forms gives an integral intertwiner. | The full nodal family, cusp and stable-boundary comparisons are @qst:nodal-family-period-comparison, @qst:nodal-cusp-incidence and @qst:nodal-ksba-comparison, owned by [#873](https://github.com/dzackgarza/research/issues/873). |
| Non-two-elementary nodal arithmetic ([#686](https://github.com/dzackgarza/research/issues/686)) | @prop:nodal-transcendental-not-two-elementary and @prop:nodal-two-elementary-arithmetic-model distinguish the actual discriminant from the proved full-group model. | Transport the correct subgroup and its marking data; do not infer geometric monodromy merely from the full-group isomorphism. |
| Coble–Mukai naturality ([#673](https://github.com/dzackgarza/research/issues/673)) | @prop:coble-mukai-lattice proves $\CM(S)\cong E_{10}$; it has no odd discriminant part. The Picard extension criteria and compatible finite groups are @prop:coble-labelled-picard-extension, @prop:coble-setwise-picard-extension and @thm:coble-finite-boundary-group. | @qst:coble-mukai-naturality compares actual automorphism and universal transport representations on specified common family stacks. |
| The additive lattice invariants ([#683](https://github.com/dzackgarza/research/issues/683)) | The two-elementary monoidal calculation and the general formula @prop:integral-form-monoidal-k0 are established. | The higher and enriched comparisons belong to [#850](https://github.com/dzackgarza/research/issues/850); a missing $\pi_0$ computation is not their premise. |
| The three stable-category requests ([#682](https://github.com/dzackgarza/research/issues/682)) | The literal questions and the separate strengthened obstruction are answered at @sec-open-statements. | No additional higher-coherence assertion is inferred from the ordinary Poincaré-groupoid result. |
| Mapping and truncation ([#843](https://github.com/dzackgarza/research/issues/843)) | @prop:completion-is-not-mapping-core disproves the completion/core substitution. | @qst:higher-arrow-and-truncation-model retains the unbounded construction and all required adjoints. |
| Higher family classification ([#858](https://github.com/dzackgarza/research/issues/858)) | @prop:no-full-slice-cocartesian-classifier is the exact obstruction; @thm:strong-cocartesian-classifier is the finite-dimensional replacement. | @qst:unbounded-higher-family-classifier retains the actual unbounded universal family goal. |
| Minimal resolutions ([#844](https://github.com/dzackgarza/research/issues/844)) | @thm:minimal-free-resolution-existence-splitting has the correct Noetherian/finiteness domain; @ex:minimal-resolution-nonexistence-idempotent-maximal-ideal disproves the unrestricted local-ring assertion. | This correction is complete; it does not restrict unrelated higher classification questions. |
| Nonsymmetric Witt theory ([#865](https://github.com/dzackgarza/research/issues/865)) | @prop:bilinear-witt-asymmetry-quotient retains the nonsymmetric domain and proves its distinction from symmetric signature theory. | Any use of signature or a quadratic discriminant must state the corresponding symmetry domain. |
| Mixed free/torsion isotropic objects ([#881](https://github.com/dzackgarza/research/issues/881)) | @qst:mixed-isotropic-lines distinguishes integral and finite value modules and the allowed sources. | Construct the precise formed-module flags and their discriminant-reduction map with the required decorations. |
| Dolgachev–Zhang classification ([#677](https://github.com/dzackgarza/research/issues/677)) | The finite-automorphism negative-curve result has its exact reduced-boundary K3-type hypotheses at @qst:coble-negative-curves-finite. | The full classification programme and its other Coble domains remain as stated there. |

This is the mathematical comparison required by [research#744](https://github.com/dzackgarza/research/issues/744) within [#733](https://github.com/dzackgarza/research/issues/733). The constituent questions have their own hypotheses and owners. Their connection to a particular compactification theorem requires an actual comparison theorem, not just shared lattice terminology.
