# Open problems and technical gaps {#sec-open-problems}

## The objects and the main goals {#sec-coble-goals-and-dependencies}

The surface family $\mathcal C$ of @def:coble-surface-family, the branch-pair family $\mathcal C^{\mathrm{br}}$ of @def:coble-branch-pair, and the double-cover family $\mathcal K$ of @def:coble-moduli-functor are the starting objects. The first two are equivalent by @prop:coble-relative-branch-equivalence. The third maps to them by a $\mu_2$-gerbe (@prop:coble-cover-root-gerbe). Degree-two relative Picard classes define the variants $\mathcal C_2$ and $\mathcal K_2$ of @def:coble-family-degree-two. [Ordinary]{.other-sense} @{term:def:ample-line-bundle} polarized families $\mathcal C_d^{\mathrm{amp}}$ have the separate definition @def:coble-ample-family. Bare contracted polarized surfaces $\mathcal V_2$ and the resolution correspondence $\mathfrak{Res}_2$ are @def:coble-contracted-polarized-family and @def:coble-resolution-correspondence. An actual line bundle, a plane presentation, a @{term:def:lattice/lattice} marking, and a contracted @{term:def:ksba-compactification/stable-pair} are further data with their own forgetful or contraction maps.

The compactification problems concern the direct degree-two functor (@prob:autonomous-theorem), its Enriques Heegner [comparison]{.other-sense} (@prob:comparison-theorem), and the unpolarized functor (@qst:coble-unpolarized-compactification).

| Required result | Mathematical input and question | Owning issues |
|:---|:---|:---|
| Relative moduli and [comparisons]{.other-sense} | The specified surface and cover stacks are algebraic, Deligne--Mumford, smooth of dimension nine and of finite type over $\CC$ (@rmk:coble-moduli-functor-five-clauses). The local smooth-branch germ and its codimension-three embedding are described in @lem:coble-deformations-are-not-all-of-Def-S and @prop:coble-one-boundary-deformation-germ. The global @{term:def:replete-subcategory/essential-image} is the [canonical]{.other-sense} Fitting @{term:def:closed-subscheme/closed-immersion} of @thm:coble-relative-branch-fitting-locus. The remaining [comparisons]{.other-sense} concern @{term:def:ample-line-bundle} and quasi-polarized families, contractions, simultaneous resolutions and the specified arithmetic-base models. | research#797, #666; proved inputs #820, #841 |
| Geometric meaning of the @{term:def:hsd-period-domain/period} quotients | Compare the actual direct, resolved, contracted and polarized functors, their inertia and @{term:def:period-map/period} @{term:def:codomain-of-a-map/images}. Universal cover monodromy and the [exact]{.other-sense} intermediate restriction @{term:def:codomain-of-a-map/images} are proved for their specified @{term:def:group/groups}; the particular resultant-family sign and @{term:def:projective-variety/projective} @{term:def:replete-subcategory/essential-image} remain separate questions. | research#665, #666, #663; proved @{term:def:group/group} corrections #842, #693 |
| Integral cusps and their chambers | The integral line, plane and flag correspondence, root-pair restriction @{term:def:kernel-cokernel}, actual cusp @{term:def:codomain-of-a-map/images} and four [complete]{.other-sense} @{term:def:hsd-arithmetic-subgroup/arithmetic} chambers are proved. Use these specified @{term:def:group/groups} and representatives as input to the geometric realization; the @{term:conv:stable-subgroup/stable} positive marking variant has its own @{term:def:group/group}. | established research#658, #781; geometric residual #789 |
| Integral-affine realization | Use those cusp @{term:def:lattice/lattices} and the chosen divisor to construct the decorated @{term:def:singular-integral-affine-surface/sphere}, its singularities, Symington surgeries, collisions, @{term:def:endomorphism-monoid/involution} and compatible triangulation. | research#785, #655 |
| Equivariant degenerations and @{term:def:ksba-compactification/stable} limits | Realize the affine data by Kulikov and @{term:def:coble-divisor-model/divisor-models}; extend the action, form the dlt quotient, determine the @{term:def:ksba-compactification/stable} contraction, and classify and realize all component pairs. Determine the quotient and boundary hypotheses in @qst:abcde-two-covers. The adapted root's complete-intersection purity and genus are proved in @prop:coble-root-specialization-scheme-facts; its stable-image purity and @{term:def:scheme-as-lrs/scheme}/cycle [comparison]{.other-sense} remain @qst:coble-stable-root-purity-and-genus. For a Kulikov family with the [regular]{.other-sense} @{term:def:endomorphism-monoid/involution}, nonempty divisorial fixed root and invariant divisor specified in @prop:coble-global-dlt-fixed-root, that proposition proves the dlt quotient assertion. | research#875, #669, #740 |
| Geometric regions and compactification | Stable-limit construction (#669) and component classification (#740) precede the relevance/constancy/separation theorem (#768) and the geometric cusp [comparison]{.other-sense} (#789). Then determine the direct KSBA boundary identifications and unnormalized [comparison]{.other-sense}. The @{term:def:hsd-arithmetic-subgroup/arithmetic} normalized closure is an established input. | research#768, #789, #650, #671 |

The @{term:def:hsd-arithmetic-subgroup/arithmetic} Heegner normalization (@thm:coble-semitoroidal-normalized-closure), the universal cover-monodromy calculation (@thm:gamma-co-is-the-stack-monodromy), and the cover gerbe below are inputs. The decorated-root separation questions (@qst:cusp-five-stable-pairs; research#759, #760) require @{term:def:ksba-compactification/stable} limits: #760 asks for unrestricted common-cusp [equivalence]{.other-sense}, whereas #759 fixes the other data. The @{term:def:hsd-arithmetic-subgroup/arithmetic} normalization follows from the restriction theorem.

For the resolved-versus-contracted closure [comparison]{.other-sense}, the two @{term:def:ksba-compactification/stable} reductions on a common trait, a common weighted compactification, and the normalized-graph @{term:def:base-scheme/fibre} criterion are proved (@thm:coble-two-pair-arcwise-models; @thm:coble-weighted-model-over-graph; @prop:coble-normalized-graph-fibre-criterion). The normalized graph projections have finite @{term:def:base-scheme/fibres} and are @{term:def:isomorphism-of-objects/isomorphisms} near matched endpoints whose contracted surface is normal and geometrically integral, with one $\frac14(1,1)$ singularity and Du Val singularities elsewhere (@prop:coble-quarter-ade-normalized-fibres). A geometrically integral normal klt contracted surface has Type I limiting K3 monodromy; a geometrically integral normal Type II/III endpoint has a strictly lc point off the effective branch support (@prop:coble-normal-klt-contracted-typei). Determine the @{term:def:base-scheme/fibres} and exceptional loci of these maps, the component and conductor gluing, and whether either dense-locus correspondence extends to a @{term:def:cells/morphism} (@qst:coble-resolved-contracted-ksba-comparison; research#650, #671).

Finite-order discriminant lifting and its geometric finite-action realization are @qst:coble-exact-order-discriminant-lifts and @qst:coble-finite-automorphism-realization (research#860).

The [literature tree](#sec-coble-annotated-bibliography) follows the inputs to the integral-affine, Kulikov, dlt and stable-contraction construction of [@AEGS25, §§4--7]. The Coble realization problem requires establishing the hypotheses of those constructions for the specified Coble data.

::: {.conjecture #conj:coble-ksba-semitoroidal-morphism title="The unpolarized Coble compactification and its semifan"}

Research: [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671).

Construct a geometric compactification of the intrinsic @{term:def:coble-surface} moduli, with its objects, @{term:def:isomorphism-of-objects/isomorphisms} and @{term:def:ksba-compactification/stable} limits, and compare it with the @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:hsd-period-domain/period} quotient $F_\Co$. For a KSBA realization, the pair functor, divisor and coefficients, and the independence or descent of any auxiliary @{term:def:numerical-polarization/polarization} are part of @qst:coble-unpolarized-compactification.

For that specified geometric compactification, the conjectural [comparison]{.other-sense} is a @{term:def:cells/morphism} from its normalization to a @{term:def:semitoroidal-compactification} $\overline F_\Co^{\{\mathcal F_I\}}$, for a compatible collection of @{term:def:semitoroidal-compactification/semifans} at the zero-dimensional cusps. At a cusp [represented]{.other-sense} by $v_1$, the relevant Coxeter fan is the fan in the @{term:def:definiteness/hyperbolic} cusp @{term:def:lattice/lattice} $v_1^\perp/\ZZ v_1\cong I_{1,8}(2)$, not a @{term:def:definiteness/hyperbolic} fan of the signature-$(2,9)$ @{term:def:lattice/lattice} $T_\Co$. Determine the refinement or @{term:def:refinement-coarsening-of-fan/coarsening} relation and @{term:not:coxeter-polytope-faces} relevance for the geometric @{term:def:ksba-compactification/stable} divisor, and the boundary strata as @{term:def:ksba-compactification/stable} component pairs with their conductor and gluing, constructed from the corresponding integral-affine and sub-Dynkin data.

The degree-two and plane-presentation closures satisfy @cor:coble-polarized-semitoroidal-closures. Their [comparison]{.other-sense} with the unpolarized compactification includes the forgetful @{term:def:cells/morphisms} and boundary @{term:def:base-scheme/fibres} of @qst:coble-unpolarized-compactification.
:::

::: {.question #qst:coble-unpolarized-compactification title="A compactification of the unpolarized Coble moduli problem"}


Research: [research#671](https://github.com/dzackgarza/research/issues/671).

For the coarse moduli space of $\mathcal C$, construct a compactification with a precise moduli interpretation and determine all Type II and Type III boundary strata. If the construction uses @{term:def:ksba-compactification/stable-pairs}, specify a functorial divisor or other intrinsic stability datum, its behaviour in families, and the relation to the degree-two and plane-presentation compactifications. If it proceeds by forgetting added data from one of those compactifications, construct the forgetting @{term:def:cells/morphism}, determine its @{term:def:base-scheme/fibres} and boundary identifications, and prove that its @{term:def:codomain-of-a-map/target} compactifies the original unpolarized space.

An intrinsic divisor assignment must be preserved by every automorphism of the surface; @sec-coble-polarizing-divisors gives the obstruction to such a big divisor. A polarized object retains a chosen class and has the subgroup of automorphisms preserving that class. A construction using these objects must therefore determine the map that forgets the class.
:::

::: {.question #qst:inverse-period-realization title="Inverse period realization"}


Research: [research#661](https://github.com/dzackgarza/research/issues/661).

Given an @{term:def:lattice-isometries/orthogonal} @{term:def:hsd-period-domain/period-domain} $\bD(L)$ and an @{term:def:hsd-arithmetic-subgroup/arithmetic-subgroup}
$\Gamma\leq\Orth(L)$, when is an open subset of $\bD(L)/\Gamma$ the
@{term:def:period-map/period} @{term:def:codomain-of-a-map/image} of a geometric moduli problem for algebraic surfaces with
specified @{term:def:numerical-polarization/polarization} and @{term:def:endomorphism-monoid/involution}? A realization must supply an
integral embedding into the relevant cohomology @{term:def:lattice/lattice}, a geometric
@{term:def:ample-cone}, an arrangement of excluded @{term:def:period-map/periods}, and the @{term:def:arithmetic-group} induced by the geometric markings. The Enriques space
$\fentwo$ and its normalization inside the degree-four hyperelliptic
K3 @{term:def:hsd-period-domain/period} space (@lem:fen2_normalization) give a concrete instance of
this inverse question.
:::

::: {.proposition #prop:coble-cover-root-gerbe title="The Coble-cover gerbe over families of branch pairs"}

Work over locally Noetherian @{term:def:calculus-integrable/complex-schemes}. Let $(f:S\to B,C)$ be a branch-pair family of @def:coble-branch-pair. Consider the cover groupoid of @def:coble-moduli-functor over this pair. Over $(S,C)$ the category of double covers with this branch divisor and the deck @{term:def:endomorphism-monoid/involution} is the category of square roots of the line bundle
$$
J=f_*(\omega_{S/B}^{\otimes2}(C))
$$
on $B$. The forgetful map to the pair stack is a $\mu_2$-gerbe. Its rigidification by the deck subgroup is the pair stack.
:::

::: {.proof}

The line bundle $\omega_{S/B}^{\otimes2}(C)$ is trivial on every @{term:def:base-scheme/geometric-fibre}. For a rational surface the higher cohomology of the structure sheaf vanishes. Proper @{term:def:flat-morphism/flat} cohomology and @{term:def:base-scheme/base-change} consequently make $J$ an @{term:def:finite-locally-free-module/invertible-sheaf} compatible with @{term:def:base-scheme/base-change}, and @{term:def:relative-evaluation/evaluation} $f^*J\to\omega_{S/B}^{\otimes2}(C)$ is an @{term:def:isomorphism-of-objects/isomorphism}, checked on @{term:def:base-scheme/fibres}. The same argument gives $f_*\OO_S=\OO_B$ universally.

A double cover branched at $C$ is specified by a line bundle $L$ with an @{term:def:isomorphism-of-objects/isomorphism} $L^{\otimes2}\cong\OO_S(C)$: its algebra is $\OO_S\oplus L^{-1}$ with multiplication given by the [canonical]{.other-sense} section of $\OO_S(C)$. On the @{term:def:base-scheme/geometric-fibres} of the Coble family $L_b\cong\omega_{S_b}^{-1}$, by torsion-freeness of the Picard @{term:def:group/group} of the rational surface. Applying the same @{term:def:relative-evaluation/evaluation} argument to $L\otimes\omega_{S/B}$ gives $L=\omega_{S/B}^{-1}\otimes f^*M$ for an @{term:def:finite-locally-free-module/invertible-sheaf} $M$ on $B$. The square-root @{term:def:isomorphism-of-objects/isomorphism} is equivalent to $M^{\otimes2}\cong J$, since @{term:def:pullback-of-divisor/pullback} is @{term:def:faithful-functor/fully-faithful} on line bundles by $f_*\OO_S=\OO_B$. The @{term:def:equivalence-of-objects} respects arrows and arbitrary @{term:def:base-scheme/base-change} in the stated category. Square roots exist locally in the étale topology and their relative automorphisms are precisely multiplication by $\mu_2$; these are the deck automorphisms. Every @{term:def:isomorphism-of-objects/isomorphism} of branch pairs lifts étale locally because the corresponding square roots are locally isomorphic, and any two such lifts differ by a unique deck transformation. Thus after quotienting the @{term:def:isomorphism-of-objects/isomorphism} sheaves by the central deck subgroup, the resulting functor is @{term:def:faithful-functor/fully-faithful} and locally essentially surjective. Stackification gives the branch-pair stack; this is the rigidification by that subgroup.
:::

The proof also explains the fibrewise-trivial line bundle and base-change arguments used in @lem:enriques-partial-compactification-stack and @prop:coble-cover-fppf-stackification.

::: {.remark #rmk:coble-relative-branch-locus title="The relative branch locus as a Fitting subscheme"}

The fibrewise functor $\mathcal C^{\mathrm{fib}}$ is fixed in @def:coble-fibrewise-family. For every such family $f:S\to B$, @thm:coble-relative-branch-fitting-locus proves that the intrinsic relative branch condition is [represented]{.other-sense} by the [canonical]{.other-sense} @{term:def:closed-subscheme} locally defined by a @{term:def:nilpotency-index/nilpotent} ideal
$$
B_f=V\!\qty{\operatorname{Fitt}_2(R^1f_*\omega_{S/B}^{-2})}\subseteq B.
$$
Its formation @{term:def:relative-evaluation/commutes} with arbitrary @{term:def:base-scheme/base-change}, and $f_T\in\mathcal C(T)$ exactly when $T\to B$ factors through $B_f$. The two functors agree on reduced @{term:def:base-scheme/bases}. A nonzero normal first-order deformation has ideal $(\epsilon)$ and lies in $\mathcal C^{\mathrm{fib}}$ but not in $\mathcal C$; the nine-dimensional branch-pair germ has three transverse directions in the twelve-dimensional surface germ.

The branch-pair @{term:def:equivalence-of-objects} is @prop:coble-relative-branch-equivalence, the cover gerbe is @prop:coble-cover-root-gerbe, and the canonical-line cover-prestack descent obstruction is @prop:coble-fppf-original-cover-descent-fails.

:::

::: {.question #qst:coble-ample-quasipolarized-comparison title="Ample polarizations, degree-two quasi-polarizations, and forgetting the class"}


Research: [research#797](https://github.com/dzackgarza/research/issues/797).

For each $d>0$, determine the @{term:def:replete-subcategory/essential-images} and @{term:def:base-scheme/fibres} of
$$
\mathcal C_d^{\mathrm{amp}}\longrightarrow\mathcal C,
\qquad
\mathcal C_d^{\mathrm{amp}}\longrightarrow(\mathcal C^{\mathrm{fib}})_d^{\mathrm{amp}},
$$
using the functors of @def:coble-ample-family, including their @{term:def:isomorphism-of-objects/isomorphism} sheaves. On $\mathcal C_d^{\mathrm{amp}}$ the global representative and its scalar-gerbe splitting are supplied by @thm:coble-branch-normalized-picard. The wider fibrewise functor imposes the branch condition on each @{term:def:base-scheme/geometric-fibre}. The correspondence with the contraction-oriented degree-two problem is
$$
\mathcal C_d^{\mathrm{amp}}\times_{\mathcal C}\mathcal C_2,
$$
which retains both classes. Determine the @{term:def:codomain-of-a-map/images} and @{term:def:base-scheme/fibres} of its projections and their effect on automorphisms. The degree-two quasi-polarization has @{term:def:numerical-polarization/degree} zero on the branch curve, so the @{term:def:ample-line-bundle/ample-class} must be a different class (@prop:coble-relative-picard-cohomology(3)). Establish any passage between the associated compactifications used in @qst:coble-unpolarized-compactification, including the forgetting @{term:def:cells/morphisms} and their boundary @{term:def:base-scheme/fibres}.
:::

::: {.question #qst:coble-relative-degree-two-polarization title="Which contracted families admit a simultaneous degree-two Coble resolution?"}

Research: [research#666](https://github.com/dzackgarza/research/issues/666), [research#797](https://github.com/dzackgarza/research/issues/797).

Let $\mathcal C_2$, $\mathcal V_2$ and $\mathfrak{Res}_2$ be as in @def:coble-resolution-correspondence. The @{term:def:canonical-bundle/canonical} line representative and Picard-gerbe splitting are @thm:coble-branch-normalized-picard. Relative semiampleness, contraction of exactly the branch and additional null ADE trees, actual Cartier descent and the @{term:def:equivalence-of-objects} $\mathfrak{Res}_2\to\mathcal C_2$ are @thm:coble-relative-degree-two-contraction.

Determine the @{term:def:replete-subcategory/essential-image} and @{term:def:base-scheme/fibres} of $\mathfrak{Res}_2\to\mathcal V_2$ over arbitrary locally Noetherian complex @{term:def:base-scheme/bases}. Specify the simultaneous-resolution obstruction, the required @{term:def:base-scheme/base-changes} and Weyl data, and the [comparison]{.other-sense} on @{term:def:isomorphism-of-objects/isomorphism} sheaves. The descended class is [represented]{.other-sense} by a Cartier line bundle on the @{term:def:codomain-of-a-map/image} of the correspondence.

The auxiliary @{term:def:endomorphism-monoid/involution}, fixed divisor and @{term:conv:stable-subgroup/stable} boundary enter @prob:cover-singular-equivalence and @qst:coble-resolved-contracted-ksba-comparison. Since $C\sim-2K_S$ on each @{term:def:base-scheme/fibre}, the condition $h\cdot K_S=0$ is equivalent to $h\cdot C=0$, as required for contraction of the branch curve.
:::

## Lattice-theoretic gaps

::: {.remark #rmk:the-embedding-matrices-of-the-chain title="The embedding matrices of the chain"}

The matrices of the chain $T_\Co\injects\ten\injects\tdp\injects\lkt$, in the standard @{term:def:based-module} of the marking of @thm:theta-co-coordinates, are @thm:chain-matrices: the four @{term:def:base-scheme/bases}, the three block inclusion matrices, their primitivity, and the identification of the first step with $\eta$ and of the composite with the display of @lem:sequence_of_embeddings. The sextic and double-plane equations are given in @thm:coble-explicit-sextic.
:::

::: {.remark #rmk:the-folding-conjecture-for-theta-co-resolved title="The Coble involution and the folded diagram"}

In @thm:diagram-roots-coordinates, $\theta_\Co$ carries
$$
W=U_2\oplus E_{8,1}\oplus E_{8,2}
\quad\text{onto}\quad
W'=U_3\oplus E_{8,1}\oplus E_{8,2}.
$$
The @{term:def:endomorphism-monoid/involution} $I_\Co=-\theta_\Co$ carries the nineteen displayed roots in $W$ to those in $W'$, sending node $k$ to node $18-k$. Under the specified identification of the diagrams this is $J:\alpha_k\mapsto\alpha_{20-k}$ of [@AEGS25, Lemma 3.9, printed p. 594]. The @{term:def:group-orbit/orbit} sums for $J$ give the ten @{term:def:folded-root/folded-roots} of the cusp-$2$ diagram [@AEGS25, Fig. 7]; they are formed in a single @{term:def:root-system-base/root-system} as in @def:folded-root.

The @{term:def:numerical-polarization/polarization} classes satisfy $\tilde h_\Co=h_\En=H$ by @prop:coble-cover-marking and @prop:coble-enriques-ambient-isometry(3). Since $H\in S_\Co$,
$$
\theta_\Co(H)=-H,\qquad I_\Co(H)=H.
$$
:::

## Isotropic orbits, cusps, and reflection groups

::: {#qst:coble-stable-limit-cusps .question title="Open problem: the 0-cusps that carry the Coble stable limits"}


Research: [research#789](https://github.com/dzackgarza/research/issues/789), [research#669](https://github.com/dzackgarza/research/issues/669).

Which of the $527$ $0$-cusps of the @{term:conv:stable-subgroup/stable} quotient $\bD(T_\Co)/\widetilde\Orth^+(T_\Co)$ (@thm:coble-zero-cusp-count(2), the cusps being the classes themselves by @thm:coble-integral-lifting-fibre(1)) carry the Coble @{term:def:ksba-compactification/stable} limits?
:::

::: {.question #qst:gamma-co-generators title="Open problem: the stable group $\widetilde\Orth^+(T_\Co)$"}

1. Give a finite set of matrices that generates $\widetilde\Orth^+(T_\Co)$.
2. Let $W(T_\Co)$ be the @{term:def:group/group} generated by the @{term:def:reflection-in-a-vector/reflections} in the vectors of square $-2$ of $T_\Co$; these are the @{term:def:reflection-in-a-vector/reflections} in $\widetilde\Orth^+(T_\Co)$ (@prop:gamma-co-reflective-set). What is the @{term:def:index} $[\widetilde\Orth^+(T_\Co) : W(T_\Co)]$? The unrestricted form, $\ker\rho_{T_\Co} = W(T_\Co)$, is false, by the @{term:def:reflection-in-a-vector/reflection} in the $\langle 2\rangle$ summand (@prop:kernel-exceeds-short-roots), which lies in the @{term:def:kernel-cokernel} and outside $\Orth^+$; so what remains is the @{term:def:index} inside $\widetilde\Orth^+(T_\Co)$, and @qst:gamma-co-reflection-index asks for the finite quotient together with a proof of its @{term:def:kernel-cokernel} and [exact]{.other-sense} coset representatives.

The congruence map has a set-theoretic section $\sigma:P\to\Gamma^{\mathrm{cong}}_{\Co,2}$ that is a homomorphism modulo $W(T_\Co)$. Indeed, let
$$
H_0=\langle\tau\rangle\times W(E_8)\subset O(T_\Co),
$$
where $\tau$ swaps the @{term:def:isotropic-subspace/isotropic} generators of $U(2)$ and $W(E_8)$ acts on $E_8(2)$. Its discriminant @{term:def:codomain-of-a-map/image} is $P$, of order $2\cdot348\,364\,800$, and its @{term:def:kernel-cokernel} is generated by the block sign $\delta_{E_8}$, which lies in $W(T_\Co)$ (@thm:coble-block-sign-in-w). Thus any set-theoretic section into $H_0$ satisfies
$$
\sigma(p)\sigma(q)\sigma(pq)^{-1}\in W(T_\Co).
$$
Its @{term:def:codomain-of-a-map/image} normalizes $W(T_\Co)$ because $gs_rg^{-1}=s_{gr}$; see @cor:coble-rel-section. Both marked gluings $\gamma$ and $\gamma_\Co$ are @{term:def:congruence-group/block-compatible} by @prop:coble-block-compatibility and @cor:gamma-hdg-is-congruence.

Research question: [research#876](https://github.com/dzackgarza/research/issues/876).
:::

::: {.proposition #prop:enriques-level-two-generators title="A published finite generating family for the Enriques congruence kernel"}

In this proposition and its corollary, $E_8(-1)$ denotes the @{term:def:definiteness/negative-definite} $E_8$ @{term:def:lattice/lattice}. Put $M=U\perp E_8(-1)$, $L=M(2)$,
$$
K=\ker\qty{\Orth(M)\longrightarrow\Orth(M/2M)},
\qquad K^+=K\cap\Orth^+(M).
$$
There is an explicit finite @{term:def:group/generating-family} for $K$ from the twenty matrices of [@Shi19, Theorem 7.17 and §8, pp. 242--244]. Let $S=(s_1,\ldots,s_{20})$ consist of his ten projection @{term:def:endomorphism-monoid/involutions} $\bar g_\alpha$ and ten root @{term:def:reflection-in-a-vector/reflections} $\bar\sigma_\alpha$, in a fixed order. Let $Q$ be their matrix @{term:def:group/group} modulo two. For $q\in Q$, let $t_q$ be the first breadth-first word in $S$ reducing to $q$, with $t_1=1$. Then
$$
\{-I\}\ \cup\
\{t_q s\,t_{q\rho(s)}^{-1}:q\in Q,\ s\in S\}
$$
generates the full $K$, while omitting $-I$ generates $K^+$. Here $|Q|=51\,840$.
:::

::: {.proof}

Unimodularity of $M$ identifies $L^*=\tfrac12M$ and
$$
M/2M\xrightarrow{\sim} A_L,\qquad x\bmod2M\longmapsto x/2+M,
$$
with quadratic value $x_M^2/2\bmod2\ZZ$. Scaling does not change integral isometries, so $K$ is exactly $\widetilde\Orth(L)$.

Shimada's @{term:def:lattice/lattice} $L_{10}$ is the same @{term:def:even-lattice/even} @{term:def:unimodular/unimodular-lattice} of @{term:def:signature} $(1,9)$. His Theorem 7.17 proves that the @{term:def:group/group} $H$ generated by these twenty @{term:def:endomorphism-monoid/involutions} contains $K^+$ normally, with quotient $W(E_6)$ of order $51\,840$; the identification of the @{term:def:kernel-cokernel} is explicit in its proof and §8. The theorem applies to $M=U\perp E_8(-1)$.

Every displayed Schreier element reduces to the identity. Conversely, for a word $s_1\cdots s_r\in K^+$ set $q_i=\rho(s_1\cdots s_i)$, so $q_0=q_r=1$. The product of $t_{q_{i-1}}s_i t_{q_i}^{-1}$ telescopes to that word. All the input generators are @{term:def:endomorphism-monoid/involutions}, so inverse letters are covered as well. The family therefore generates $K^+$. Finally $-I$ is central, reduces to the identity modulo two, and interchanges the positive-cone components. Hence $K=K^+\times\langle-I\rangle$.

The input is effective in an integral @{term:def:based-module}: the [author's data documentation, §§2.1 and 2.3](https://home.hiroshima-u.ac.jp/ichiro-shimada/preprints/EnriquesQH/compdataexplanation.pdf) specifies the Gram matrix `GramL10`=`GramSY` and the lists `OuterReflectsDY` and `InvolsAutY`, available from his [computational data page](https://home.hiroshima-u.ac.jp/ichiro-shimada/ComputationData.html). The input uses row-vector matrices; transposing consistently gives the column convention. For another fixed Gram @{term:def:based-module} of $M$, conjugate by an integral isometry. Such an isometry can be found effectively by enumerating integer matrices, testing determinant $\pm1$ and the Gram identity; existence follows from the identification of the two copies of $U\perp E_8(-1)$. Finite-group breadth-first search then terminates after $51\,840$ quotient elements. The bound $20\cdot51\,840+1$ counts an unpruned family.
:::

::: {.corollary #cor:enriques-kernel-stabilizer-generators title="Using the kernel family in a prescribed cusp stabilizer"}

Let $P$ be the specified subgroup of the discriminant @{term:def:codomain-of-a-map/image}, and let $p_1,\ldots,p_a$ generate $P$. Choose integral lifts $h_i$ of these generators in the specified ambient @{term:def:lattice-isometries}. Then
$$
\rho^{-1}(P)=\langle K,h_1,\ldots,h_a\rangle.
$$
For a subgroup of $\Orth^+(M)$, use $K^+$ and positive-cone-preserving lifts instead. This supplies the @{term:def:kernel-cokernel} part of the constructive cusp @{term:def:group-orbit/stabilizer} $G_e=\rho^{-1}(P)$; identifying that $P$ remains the separate geometric/@{term:def:hsd-arithmetic-subgroup/arithmetic} [comparison]{.other-sense} required by Sterk's construction.
:::

::: {.proof}

A word in the lifted $h_i^{\pm1}$ can be chosen with the same reduction as any element of $\rho^{-1}(P)$. The quotient of the two elements lies in $K$. The reverse inclusion follows by reduction. Lifts can be found by finite-quotient breadth-first search in a specified @{term:def:group/generating-family} of the ambient @{term:def:group/group}; the surjectivity and Vinberg generators for $\Orth^+(M)$ are recorded in the cited Shimada paper.
:::

::: {.question #qst:distinguished-elliptic-fibration title="Open problem: the elliptic fibration distinguished by the Coble structure"}


Research: [research#789](https://github.com/dzackgarza/research/issues/789).

The @{term:def:coxeter-diagram} of $S_\Co$ has exactly two @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams}, $\wE_8(2)\wA_1$ and $\wB_9(2)$ (@thm:coble-picard-parabolics). They correspond to the two $\Orth^+(S_\Co)$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors} of $S_\Co$ in the closure of the @{term:not:reflection-groups-sign-convention/positive-cone} (@thm:parabolic-isotropic-correspondence (3)), and so to two classes of [elliptic]{.other-sense} fibrations of the K3 cover (@thm:elliptic-fibrations-isotropic).
Which of the two classes does the Coble structure distinguish, and how does the pair of @{term:def:coxeter-subdiagram/subdiagrams} match the boundary data of the degree-$2$ polarized moduli space?
:::

::: {#rmk:sterk-domain-reflection-groups .remark title="The reflection group of each Sterk fundamental domain"}

Sterk's published @{term:def:fundamental-domain/fundamental-domains} for the five cusps of $\fentwo$ have $12, 10, 12, 11, 14$ @{term:not:coxeter-polytope-faces/walls} (see [@Ste91]), while the @{term:def:reflection} of each quotient $\eta_j^{\perp\ten}/\eta_j$ has a ten-wall chamber (@sec-sterk-root-counts-and-computed-chambers).
The quotients for $j = 2,3,4,5$ are mutually isometric, so their full @{term:def:weyl-group/weyl-groups} are conjugate and cannot account for four inequivalent published diagrams: the datum that does is the @{term:def:reflection-in-a-vector/reflection} subgroup $W_j\leq W(\eta_j^{\perp\ten}/\eta_j)$ induced by the @{term:def:group-orbit/stabilizer} of $\eta_j$, and it is identified by @thm:sterk-reflection-subgroups.
The @{term:def:index} is computed in @thm:sterk-reflection-subgroup-index by exhibiting each published [domain]{.other-sense} as a union of $[W(\eta_j^{\perp\ten}/\eta_j) : W_j]$ chambers of the full @{term:def:group/group} and counting their ideal vertices.
:::

### General questions on hyperbolic reflection groups

::: {.proposition #prop:maximal-parabolic-complexity title="Exact bounds and algorithms for parabolic enumeration"}

Use $m$ for the number of @{term:not:coxeter-polytope-faces/walls} and $d\ge2$ for @{term:def:definiteness/hyperbolic} dimension. Suppose the input is a genuine full-dimensional @{term:def:coxeter-polytope} in the [minimal]{.other-sense} @{term:def:definiteness/lorentzian} span of its @{term:not:coxeter-polytope-faces/walls}, supplied by its [exact]{.other-sense} Gram matrix including dotted-edge weights. Then:

1. There are at most $\sum_{k=0}^d\binom mk$ [elliptic]{.other-sense} subsets and at most that many connected @{term:def:elliptic-subdiagram/parabolic} subsets.
2. @{term:def:parabolic-subdiagram/initial-maximal-parabolic-subdiagrams} can be enumerated using these connected subsets, with a number of [exact]{.other-sense} field operations and sign tests polynomial in $m$ for fixed $d$.
3. Finite @{term:def:covolume} can be decided without first enumerating @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams}. This is polynomial in $m$ in the [exact]{.other-sense} ordered-field @{term:def:hsd-arithmetic-subgroup/arithmetic} model uniformly over genuine Coxeter-polytopal inputs; for rational Gram entries it also has polynomial bit complexity.

The universal polynomial bound uses the published dimension bound $d\le995$ for finite-volume @{term:def:reflection-in-a-vector/reflection} polytopes: Khovanskii, “Combinatorics of sections of polytopes and @{term:def:coxeter-group/coxeter-groups} in Lobachevsky spaces”, [Theorem 0.1, first page](https://www.math.toronto.edu/askold/2006%20Coxeter%20Legacy.pdf), combining his and Prokhorov's results.
:::

::: {.proof}

An [elliptic]{.other-sense} subset is linearly independent in a negative-definite subspace of a space of @{term:def:signature} $(1,d)$, so has at most $d$ vertices. This proves the first bound for [elliptic]{.other-sense} subsets.

For a connected @{term:def:elliptic-subdiagram/parabolic} subset $I$, write $A=-G[I,I]$. It is @{term:def:definiteness/positive-semidefinite} with nonpositive off-diagonal entries and one-dimensional @{term:def:kernel-cokernel}. If $x$ is a nonzero @{term:def:kernel-cokernel} vector, $|x|^{\mathsf T}A|x|\le x^{\mathsf T}Ax=0$. Thus $|x|$ is in the @{term:def:kernel-cokernel}; the row equations and connectedness show that none of its coordinates vanishes. Let $c$ be this strictly positive @{term:def:kernel-cokernel} vector. Every proper principal submatrix is @{term:def:definiteness/positive-definite}, since otherwise a null vector supported on a proper subset would give a @{term:def:kernel-cokernel} vector with a zero coordinate.

Put $u_I=\sum_{i\in I}c_i\alpha_i$. It is nonzero by pairing with an interior point of the chamber, and is future null. Its root span lies in $u_I^\perp$, whose quotient by $\RR u_I$ is @{term:def:definiteness/negative-definite} of dimension $d-1$. Hence $|I|-1\le d-1$ and $|I|\le d$.

Enumerate the connected @{term:def:hsd-parabolic-subgroup/parabolic} seeds of size at most $d$. For each seed compute
$$
N(I)=I\cup\{j\notin I:G_{ij}=0\text{ for every }i\in I\}.
$$
This is exactly the set of @{term:not:coxeter-polytope-faces/walls} @{term:def:orthogonal-complement/orthogonal} to $u_I$, because outside $I$ the pairings are nonnegative and all $c_i$ are positive. Two seeds have the same $N(I)$ exactly when their future null rays coincide. Indeed equality makes their null vectors @{term:def:orthogonal-complement/orthogonal}, and two future null vectors in a @{term:def:definiteness/lorentzian} space are @{term:def:orthogonal-complement/orthogonal} only if proportional. Seeds with that same ray are either identical or disjoint and mutually @{term:def:orthogonal-complement/orthogonal}: outside @{term:not:coxeter-polytope-faces/walls} in $N(I)$ have no @{term:def:coxeter-diagram-edge/edges} to $I$, and a proper subset of $I$ is not @{term:def:hsd-parabolic-subgroup/parabolic}. Their union is therefore @{term:def:elliptic-subdiagram/parabolic}. Conversely every @{term:def:elliptic-subdiagram/parabolic-subdiagram} is a union of connected seeds with the same null ray, and a @{term:def:hsd-parabolic-subgroup/parabolic} extension must add further seeds on that ray. Grouping by $N(I)$ and taking these unions gives exactly the @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams}. The seed bound and elementary matrix tests prove the stated fixed-dimensional @{term:def:hsd-arithmetic-subgroup/arithmetic} bound.

For finite @{term:def:covolume}, first reject $d>995$. Otherwise choose $d+1$ independent normals from the Gram matrix and reconstruct all @{term:not:coxeter-polytope-faces} inequalities in their @{term:def:definiteness/lorentzian} span. The @{term:def:closed-cone/cone}
$$
C=\{x:(x,\alpha_i)\ge0\text{ for all }i\}
$$
is full dimensional and pointed. Enumerate its extreme rays by solving the common @{term:def:kernel-cokernel} of each $d$-tuple of independent @{term:not:coxeter-polytope-faces} functionals and testing both signs against all inequalities. Every retained ray is extreme; conversely the active functionals on an extreme ray have @{term:def:rank-of-free-module/rank} $d$, since a smaller @{term:def:rank-of-free-module/rank} would permit perturbations in both directions. There are at most $2\binom md$ candidates.

Test whether every ray is causal and all have one time @{term:def:orientation-classes/orientation}. The future causal @{term:def:closed-cone/cone} is convex, so this holds exactly when the @{term:def:projective-action/projective} continuation of the chamber is contained in the @{term:def:closed-subset/closed} @{term:def:definiteness/hyperbolic} ball. That is the finite-volume criterion of [@Vin85, Ch. I, §4.1, printed pp. 50--51]; see also @prop:maximal-parabolic-ideal-vertices. @{term:def:orientation-classes/initial-orientation} can be checked by pairings of causal rays. The full-dimensional @{term:def:closed-cone/cone} contains a timelike interior point, and pointedness excludes opposite proportional null rays. The enumeration uses polynomially many ordered-field operations for each $d\le995$, and rational linear algebra and sign tests give the rational bit bound.

This argument uses the specified [minimal]{.other-sense} @{term:def:definiteness/lorentzian} realization. If a larger ambient @{term:def:hyperbolic-model/hyperbolic} space is specified, unused negative directions give a null vector satisfying all inequalities strictly, hence an open patch of ideal boundary and infinite volume.
:::

What is the optimal complexity of @{term:def:hsd-parabolic-subgroup/parabolic} enumeration in these @{term:def:hsd-arithmetic-subgroup/arithmetic} and bit models? Can particular chamber counts be proved without the full enumeration?

::: {.proposition #prop:galois-invariance-parabolics title="Galois invariance for two admissible normalized Coxeter diagrams"}

Let $G$ be a normalized @{term:not:coxeter-polytope-faces} Gram matrix, with diagonal entries $-2$, of a @{term:def:coxeter-vinberg-diagram} over a totally real number field $K$. Suppose $\sigma(G)$ is also an admissible normalized Coxeter--Vinberg @{term:not:coxeter-polytope-faces} matrix. Then $G$ and $\sigma(G)$ have exactly the same [elliptic]{.other-sense} and @{term:def:elliptic-subdiagram/parabolic} subsets, and hence the same @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams}.
:::

::: {.proof}

A finite-edge entry is $2\cos(\pi/m)$ for $m\ge3$, and a zero entry or @{term:def:coxeter-vinberg-diagram/parallel} entry $2$ is rational. Under an embedding, $2\cos(\pi/m)$ is $\zeta+\zeta^{-1}$ for a @{term:def:primitive-root-of-unity/primitive} $2m$th root of unity $\zeta$. If the conjugate is an admissible finite-edge value $2\cos(\pi/m')$, the two roots of $t^2-\sigma(g)t+1$ show that $2m'=2m$; hence the value is unchanged. Such a conjugate has absolute value less than two, so cannot be @{term:def:coxeter-vinberg-diagram/dotted} or @{term:def:coxeter-vinberg-diagram/parallel}.

Conversely a @{term:def:coxeter-vinberg-diagram/dotted} entry greater than two cannot acquire a finite-edge or @{term:def:coxeter-vinberg-diagram/parallel} value under an embedding: all conjugates of a finite-edge value lie in $[-2,2]$, and the rational @{term:def:coxeter-vinberg-diagram/parallel} value is fixed. Thus the positions of @{term:def:coxeter-vinberg-diagram/dotted} @{term:def:coxeter-diagram-edge/edges} are unchanged. A subset containing a @{term:def:coxeter-vinberg-diagram/dotted} @{term:def:coxeter-diagram-edge/edge} has a principal $2\times2$ block with one positive eigenvalue, and is neither [elliptic]{.other-sense} nor @{term:def:hsd-parabolic-subgroup/parabolic}. Every other principal block is identical in the two matrices. This proves the claim.
:::

::: {.example #ex:galois-hyperbolic-not-coxeter title="Hyperbolicity alone does not define a conjugate Coxeter diagram"}

Hyperbolicity of $\sigma(G)$ does not ensure admissible Coxeter entries. In the example below both conjugates have inertia $(1,3,1)$, but their connected negative-semidefinite principal blocks differ.

Put $b=\sqrt2$, $a=2+b$, and
$$
G=\begin{pmatrix}
-2&a&b&0&3\\
a&-2&0&b&3\\
b&0&-2&a&3\\
0&b&a&-2&3\\
3&3&3&3&-2
\end{pmatrix}.
$$
Both $G$ and its conjugate $b\mapsto-b$ have inertia $(1,3,1)$. Indeed the first four coordinates [split]{.other-sense} into eigenvectors with eigenvalues $0,-4,-4-2b$ and their all-ones direction; the latter and the fifth coordinate have matrix $\begin{pmatrix}2b&6\\6&-2\end{pmatrix}$, of negative determinant for both embeddings.

The original matrix is admissible: its entries are finite-edge weights $\sqrt2$, @{term:def:coxeter-vinberg-diagram/dotted} weights $2+\sqrt2$ or $3$, and zero. Its @{term:def:definiteness/lorentzian} realization has a timelike vector pairing positively with all @{term:not:coxeter-polytope-faces/walls}, obtained from a positive Perron eigenvector. @{term:def:orthogonal-complement/initial-orthogonal} projection to any @{term:not:coxeter-polytope-faces} @{term:def:group-orbit/preserves} [strict]{.other-sense} inequalities at the other @{term:not:coxeter-polytope-faces/walls} because their pairings are nonnegative, so these are actual @{term:def:facet-maximal-face/facets}. It has no @{term:def:elliptic-subdiagram/parabolic} subset: there are no @{term:def:coxeter-vinberg-diagram/parallel} pairs, and every subset of at least three vertices contains a @{term:def:coxeter-vinberg-diagram/dotted} pair.

In the conjugate, the first four vertices form a connected negative-semidefinite block with one-dimensional @{term:def:kernel-cokernel}; its three nonzero eigenvalues are $-2\sqrt2,-4,-4+2\sqrt2$. All proper principal blocks are @{term:def:definiteness/negative-definite}, and adjoining vertex five introduces a @{term:def:coxeter-vinberg-diagram/dotted} pair. It is therefore the unique [maximal]{.other-sense} @{term:def:hsd-parabolic-subgroup/parabolic} block in the signed-matrix interpretation. But the conjugate has negative off-diagonal entries and a nonzero entry $2-\sqrt2<1$, so it is not an admissible @{term:def:coxeter-diagram}.
:::

::: {.proposition #prop:parabolic-count-growth title="The number of walls and Gram rank give different counting problems"}

There is no bound on the number of @{term:def:parabolic-subdiagram/maximal-parabolic-subdiagrams} depending only on Gram @{term:def:rank-of-free-module/rank}, [even]{.other-sense} for finite-volume @{term:def:coxeter-polytope/coxeter-polytopes}. For $m$ @{term:not:coxeter-polytope-faces/walls} the trivial bound is $2^m$, and for a finite-volume chamber in dimension $d$ the stronger bound $\binom md$ holds. Consequently the count on all finite-volume Coxeter-polytopal inputs is polynomially bounded in $m$.
:::

::: {.proof}

An ideal convex $m$-gon in $\HH^2$, for any $m\ge3$, is a Coxeter polygon. Its @{term:not:coxeter-polytope-faces} normals span a @{term:def:definiteness/lorentzian} space of dimension three, while its $m$ ideal vertices give exactly $m$ [maximal]{.other-sense} @{term:def:hsd-parabolic-subgroup/parabolic} pairs. Its area is $(m-2)\pi$, by triangulation into ideal triangles. Thus the count is unbounded at Gram @{term:def:rank-of-free-module/rank} three.

For $m$ @{term:not:coxeter-polytope-faces/walls} there are at most $2^m$ subsets. In finite volume each [maximal]{.other-sense} @{term:def:elliptic-subdiagram/parabolic} subset is the @{term:not:coxeter-polytope-faces} set of an ideal vertex by @prop:maximal-parabolic-ideal-vertices. Choose $d$ independent active @{term:not:coxeter-polytope-faces} functionals at each such extreme ray; a $d$-tuple cuts at most one feasible ray of the pointed chamber @{term:def:closed-cone/cone}. Hence there are at most $\binom md$ vertices. The dimension bound in @prop:maximal-parabolic-complexity gives the final assertion.
:::

What sharper bounds hold in terms of the number of @{term:not:coxeter-polytope-faces/walls} and dimension, or for a fixed integral @{term:def:lattice/lattice} and @{term:def:reflection/reflection-group}?

::: {.theorem #thm:arithmeticity title="Arithmeticity from a complete weighted Coxeter diagram"}
Let $P\subset\mathbb H^d$, $d\geq2$, be a finite-volume @{term:def:hyperbolic-model/hyperbolic} @{term:def:coxeter-polytope}, and let $\Gamma_P$ be generated by its @{term:def:facet-maximal-face/facet} @{term:def:reflection-in-a-vector/reflections}. Choose inward @{term:not:coxeter-polytope-faces} normals of square $-2$ and let $G=(g_{ij})$ be their full Gram matrix, including the actual weights of ultraparallel @{term:not:coxeter-polytope-faces/walls}. Thus the normalized matrix with diagonal $1$ is $A=-G/2$. Set
$$
K=\QQ(g_{ij}:1\leq i,j\leq m),\qquad
k=\QQ\qty{g_{i_1i_2}g_{i_2i_3}\cdots g_{i_si_1}:s\geq1}.
$$
Here arithmeticity means commensurability, up to real conjugacy and the finite central @{term:def:kernel-cokernel} of the @{term:def:lattice-isometries/orthogonal} action, with the integral points of an admissible quadratic form over a totally real number field: the form has @{term:def:signature} $(1,d)$ at the distinguished real place and is @{term:def:definiteness/definite} at all other real places.

Then $\Gamma_P$ is @{term:def:hsd-arithmetic-subgroup/arithmetic} if and only if:

1. $K$ is a totally real number field;
2. every displayed [cyclic]{.other-sense} product is an algebraic integer;
3. for every embedding $\sigma:K\hookrightarrow\RR$ whose restriction to $k$ is not the identity, the conjugate matrix $\sigma(G)$ is negative semidefinite.

This is Vinberg's arithmeticity criterion [@Vin67, Theorem 2, printed p. 440].
:::

::: {.proof}
Apply [@Vin67, Theorem 2, printed p. 440] to $A=-G/2$. Its Gram field is $K$, and the field generated by the [cyclic]{.other-sense} products of $2A$ is $k$, since those products differ from the displayed ones only by signs. Positive semidefiniteness of $\sigma(A)$ is equivalent to negative semidefiniteness of $\sigma(G)$. The integral-entry formulation and cyclic-product formulation agree here: a [cyclic]{.other-sense} product of [length]{.other-sense} two gives $g_{ij}^2$, so its integrality implies integrality of $g_{ij}$ by transitivity of integral extensions; conversely products of algebraic integers are integral.

For Gram entries supplied as [exact]{.other-sense} algebraic numbers, these are finite tests. Every @{term:def:closed-subset/closed} walk with a repeated vertex [splits]{.other-sense} into shorter @{term:def:closed-subset/closed} walks, so the [cyclic]{.other-sense} products are generated multiplicatively by the finitely many simple cycles, including @{term:def:free-category/loops} and two-edge returns. They generate $k$ as a field. A number field has finitely many embeddings, and semidefiniteness of each conjugate matrix can be decided from its principal minors.
:::

::: {.question #qst:exact-covolume title="Open problem: exact covolumes of hyperbolic Coxeter polytopes"}


Research: [research#660](https://github.com/dzackgarza/research/issues/660).

Compute $\vol(P)$ exactly for a @{term:def:hyperbolic-model/hyperbolic} @{term:def:coxeter-polytope} $P$ given by its diagram, with $\vol(P)$ as in @def:covolume.

In [even]{.other-sense} dimension the volume is a rational multiple of the Euler [characteristic]{.other-sense} and is computable from the diagram; in [odd]{.other-sense} dimension the Euler [characteristic]{.other-sense} vanishes and supplies no information.
Find:

- closed-form volume formulas for specific families, through Schläfli's volume differential or through polylogarithmic values;

- the relation between $\vol(P)$ and the [maximal]{.other-sense} @{term:def:hsd-parabolic-subgroup/parabolic} structure of $\Sigma$;

- [exact]{.other-sense} @{term:def:covolume/covolumes} for @{term:def:reflection-in-a-vector/reflection} subgroups $W_j$ of the @{term:def:group/group} $W$ generated by the @{term:not:coxeter-polytope-faces/walls} of $P$, and hence the indices $[W:W_j]$ when finite. Counting the chambers of $W$ inside one chamber of $W_j$ computes this ratio; an absolute @{term:def:covolume} also requires $\vol(P)$.
:::

::: {.question #qst:cusp-volume-moduli-invariant title="What does a cusp chamber’s hyperbolic volume measure about the moduli problem?"}


Research: [research#660](https://github.com/dzackgarza/research/issues/660).

Let $\ZZ e$ be an @{term:def:isotropic-subspace/isotropic} line at a zero-dimensional cusp. Projectivizing a component of the @{term:not:reflection-groups-sign-convention/positive-cone} of $e^\perp/\ZZ e$ gives @{term:def:hyperbolic-model/hyperbolic} space. Specify the @{term:def:codomain-of-a-map/image} of the line @{term:def:group-orbit/stabilizer} there and the @{term:def:reflection-in-a-vector/reflection} subgroup bounding a chosen chamber. For finite-covolume @{term:def:group/groups} $W'\leq W$ of finite @{term:def:index} acting on the same space with the same metric, the ratio of @{term:def:covolume/covolumes} is $[W:W']$. This gives one precise use of a chamber volume (@qst:exact-covolume).

Does the volume or orbifold Euler [characteristic]{.other-sense} of a specified cusp quotient contribute to a global invariant of the moduli stack? What measure, @{term:def:group-orbit/stabilizer} weights and sum or integral over strata would give that invariant? In particular, a [comparison]{.other-sense} with a Weil--Petersson volume needs a relation between the two measures and their [domains]{.other-sense}.
:::

::: {.question #qst:regularized-theta title="What should an indefinite theta coefficient count?"}


Research: [research#660](https://github.com/dzackgarza/research/issues/660).

For a positive-definite @{term:def:lattice/lattice} the theta series $\theta_L(q) = \Sum_{v\in L} q^{v^2/2}$ converges and is a modular form.
For an @{term:def:definiteness/indefinite} @{term:def:lattice/lattice} the set of vectors of square $k$ can be infinite, the series does not converge, and a regularization is required before any modular statement can be made.

Define a regularized theta series for the @{term:not:reflection-groups-sign-convention/hyperbolic-lattices} of the Coble and Enriques programs, determine its transformation behaviour, and relate it to the discriminant form, the genus and the @{term:def:reflection-group} of the @{term:def:lattice/lattice}.

For $L[m]=\{v\in L:(v,v)=m\}$ and a specified $\Gamma\leq\Orth(L)$, can one construct a series whose norm-$m$ coefficient counts $\Gamma\backslash L[m]$, or gives a stabilizer-weighted count, and determine its transformation law? For which $\Gamma$ and $m$ is the @{term:def:group-orbit/orbit} count finite? In the weighted case, which measure gives the weight of an infinite @{term:def:group-orbit/stabilizer}?

For @{term:def:saturation/primitive-vectors} of @{term:not:lattice-basic-invariants} $m\ne0$ and specified @{term:def:lattice-divisibility/divisibility}, how much of the local genus is determined by the @{term:def:lattice-discriminant-class/discriminant-class} $[v/\operatorname{div}_L(v)]\in A_L$ (@def:lattice-discriminant-class)? For a fixed @{term:def:lattice/lattice}, @qst:relative-embedding-class-number asks for the number of global embedding classes in each genus. For a specified @{term:def:group/group} $\Gamma$, @qst:embedding-orbits-arithmetic-subgroup retains its local closures. Can an independent total @{term:def:mass/mass} certify that a proposed list accounts for every @{term:def:group-orbit/orbit} in the coefficient (@qst:primitive-orbit-mass)?
:::

## The GIT and Looijenga models of the Coble moduli space

$T=T_{\mathrm{irr}}$ denotes the @{term:def:irreducible-closed-subset/irreducible} ten-nodal sextic component of @not:sextic-singular-type. The subscripts $10A_1$ on $\Gamma$, $\Sigma$ and the arrangements denote this component throughout this section. The other four components and their marked @{term:def:saturation/primitive} hulls are described in @prop:ten-nodal-sextic-marked-glue.

::: {.theorem #thm:coble-arrangement-nonempty title="The Coble arrangement is nonempty, and the GIT compactification is not Baily--Borel"}
For a @{term:not:sextic-singular-type/singular-type} $T$, write $\overline{\Sigma}_T$ for the Zariski closure of the @{term:def:nodal-curve/nodal} stratum in $\PP(\operatorname{Sym}^6 V^\vee)$. The arrangement $\mch_T^*$ is empty if and only if $\overline{\Sigma}_T$ contains no cube $Q^3$ of a smooth conic $Q$. This is Yu--Zheng's proposition [@YZ23, Prop. 3.7, p. 10], read together with [@YZ23, Rem. 2.2, p. 5] and diagram [@YZ23, (8), p. 9].

For $T=T_{\mathrm{irr}}$, the closure contains such a cube, and hence
$$
\mch^{*}_{10A_1} = \mch_\infty \intersect D(T_\Co) \neq \varnothing
.
$$
Consequently the GIT compactification is the proper Looijenga model for this nonempty arrangement, not the Baily--Borel compactification of $\Gamma_{10A_1}\backslash D(T_\Co)$. Its arrangement-indexed boundary divisors are indexed by the $\Gamma_{10A_1}$-orbits on $\mch^{*}_{10A_1}$, whose decomposition is computed in @thm:coble-looijenga-coxeter.
:::

::: {.proof}
The @{term:def:period-map/period} @{term:def:lattice/lattice}. A @{term:not:sextic-singular-type/singular-type} $T$ in Yu--Zheng is an @{term:def:irreducible-closed-subset/irreducible} component of $\Sigma_n$, whose members are plane sextics with $n$ distinct nodes ([@YZ23, beginning of §3, p. 5]), and the GIT construction uses its Zariski closure and normalization ([@YZ23, §3.1, p. 6]). For $T=T_{\mathrm{irr}}$, @prop:coble-is-the-ten-nodal-sextic-type gives $P=S_\Co$ and $Q=T_\Co$, with $Q=P^{\perp\lkt}$. Yu--Zheng's @{term:def:period-map/period} @{term:def:lattice/lattice} $\Lambda_T$ is the same @{term:def:orthogonal-complement/orthogonal-complement}, so the arrangement in Proposition 3.7 is $\mch^*_{10A_1}$. The normalizer description of the @{term:def:arithmetic-group} agrees with $\Gamma_{10A_1}$: [@YZZ25, Lemma 4.5, p. 13] identifies $\Gamma_W|_Q$ with $\Gamma_T$, and the @{term:def:weyl-group} is $\{\pm1\}^{10}$, as recorded after @not:sextic-singular-type. Moreover, [@YZZ25, Lemma 4.8, p. 14] proves that every root of $L$ has @{term:def:lattice-divisibility/divisibility} $1$, whereas the roots in $\mch^*_{10A_1}$ have @{term:def:lattice-divisibility/divisibility} $2$, so no sextic-node root lies in this arrangement.

**The parametrizations.** Fix coordinates on $\PP(V)=\PP^2$. Let $B\subset H^0(\PP^1,\OO(6))^{\oplus3}$ be the open subset of ordered triples $f=(f_0,f_1,f_2)$ with no common zero. Such a triple defines $\phi_f=[f_0:f_1:f_2]$. The image-cycle @{term:def:cells/morphism} for [stable]{.other-sense} maps [@CC11, Theorem 1.4, p. 4] gives
$$
c:B\longrightarrow\PP(\operatorname{Sym}^6 V^\vee),\qquad
f\longmapsto(\phi_f)_*[\PP^1].
$$
Let $U\subset B$ consist of triples for which $\phi_f$ is birational onto its @{term:def:codomain-of-a-map/image} and that @{term:def:codomain-of-a-map/image} has only @{term:def:nodal-curve/ordinary-nodes}. This condition is open: at a node with preimages $p\ne q$, transversality makes the two equations $\phi_f(p)=\phi_f(q)$ @{term:def:regular-scheme/regular} at $(p,q)$, so the node persists under small perturbations. The immersion condition excludes collisions along the diagonal, and properness excludes new identifications away from the node pairs.

Dolgachev places the Winger curve at $(\lambda:\mu)=(27,5)$ in the pencil
$$
\mu(xy+z^2)^3+\lambda z(x^5+y^5+z^5+5x^2y^2z-5xyz^3)
$$
and, in his coordinates $(x,y,z)=(A_1,A_2,A_0)$, parametrizes it by
$$
[u:v]\longmapsto[-v^6+3u^5v:\;u^6+3uv^5:\;-5u^3v^3]
$$
[@Dol17a, §7, pp. 13--14]. The three forms have no common zero. The ten nodes already account for the total defect $\delta=10$ in the genus formula used to prove @lem:rational_sextic_ten_nodes, so they are the curve's only singularities. This triple belongs to $U$, and its @{term:def:codomain-of-a-map/image} cycle belongs to $\Sigma_{10A_1}$. Every other member of $U$ likewise has exactly ten nodes by the same genus count. Since $B$ is an open subset of an affine space, it is @{term:def:irreducible-closed-subset/irreducible}, and $U$ is dense in $B$.

**The triple conic.** The @{term:def:base-point-free-linear-system/base-point-free} triple
$$
f^0=(u^6,\,-v^6,\,u^3v^3)\in B
$$
gives the map $[u:v]\mapsto[u^6:-v^6:u^3v^3]$, the composite of the degree-three map $[u:v]\mapsto[u^3:v^3]$ with the conic parametrization $[a:b]\mapsto[a^2:-b^2:ab]$. Its @{term:def:codomain-of-a-map/image} cycle is therefore $Q^3$, where
$$
Q=(xy+z^2=0)
$$
is smooth because its defining quadratic form is @{term:def:polarization/nondegenerate}. Density of $U$ and continuity of $c$ give $Q^3=c(f^0)\in\overline{c(U)}$. Also $c(U)$ is @{term:def:irreducible-closed-subset/irreducible} and contains the Winger curve, so $c(U)\subseteq\Sigma_{10A_1}$. Thus $Q^3\in\overline{\Sigma}_{10A_1}$, and the criterion in the statement gives $\mch^*_{10A_1}\neq\varnothing$.

**The compactification.** @thm:git-equals-looijenga identifies the GIT compactification with the Looijenga model of $\Gamma_{10A_1}\backslash D(T_\Co)$ ([@YZZ25, Theorem 4.11, p. 15]). The nonempty-arrangement case differs from the Baily--Borel case described immediately before Proposition 3.7 [@YZ23, p. 10]. The $\Gamma_{10A_1}$-orbits are determined in @thm:coble-looijenga-coxeter.
:::

::: {.question #qst:semifan-poset-position title="Where does the KSBA semifan sit relative to the Coxeter and Looijenga semifans for the specified Coble moduli space?"}


Research: [research#768](https://github.com/dzackgarza/research/issues/768), [research#740](https://github.com/dzackgarza/research/issues/740), [research#679](https://github.com/dzackgarza/research/issues/679).

The nonempty arrangement of @thm:coble-arrangement-nonempty defines the @{term:def:looijenga-compactification}. Its @{term:def:group-orbit/orbit} decomposition and Coxeter [comparison]{.other-sense} are @thm:coble-looijenga-coxeter.

(1) Closure and cusps of Shah's @{term:def:kulikov-model/semistable} degenerations. Shah's theorem [@Sha80, Thm. 2.4, pp. 491--492] lists the minimal-orbit curves, and his theorem [@Sha80, Thm. 3.2, p. 493] supplies the nilpotence [exponents]{.other-sense}. The double smooth cubic in @{term:def:group/initial-group} II(4) is not in $\overline{\Sigma}_{10A_1}$. The remaining rows have the following assignments.

| Shah row | membership in $\overline{\Sigma}_{10A_1}$ | cusp level |
|:---|:---|:---|
| @{term:def:group/initial-group} I, @{term:def:irreducible-closed-subset/irreducible} ten-nodal curves | the stratum itself | interior |
| @{term:def:group/initial-group} II(1), three distinct @{term:def:regular-scheme/nonsingular} conics $\prod_{i=1}^3(x_0x_2+a_ix_1^2)$ | included | a $1$-cusp |
| @{term:def:group/initial-group} II(2), a double line and four distinct lines | included | a $1$-cusp |
| @{term:def:group/initial-group} II(3), the double conic $(x_0x_2+x_1^2)^2f_2$ with a quadric $f_2$ meeting it in four distinct points | included | a $1$-cusp |
| @{term:def:group/initial-group} III(1), $(x_0x_2+x_1^2)^2(x_0x_2+ax_1^2)$, $a\neq1$ | included | the unique $0$-cusp $(9,9,1)_1$ |
| @{term:def:group/initial-group} III(2), three distinct double lines $x_0^2x_1^2x_2^2$ | included | the unique $0$-cusp $(9,9,1)_1$ |
| @{term:def:group/initial-group} IV, the cube $Q^3$ of a @{term:def:regular-scheme/nonsingular} conic | included | the special Looijenga point, not a Baily--Borel cusp |

Which @{term:def:group-orbit/orbit} of @{term:def:isotropic-subspace/isotropic} planes occurs for each @{term:def:group/initial-group} II row? For @{term:def:group/initial-group} III, the quotient is $F^{\mathrm{un}}_\Co = \bD(T_\Co)/\Orth^+(T_\Co)$ (@def:gamma-co-groups), and @thm:unpolarized-cusps gives the unique $\Orth(T_\Co)$-orbit of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vectors}, giving the unique $0$-cusp of $F^{\mathrm{un}}_\Co$, whose boundary type is $(9,9,1)_1$ by @thm:cusp_correspondence. @{term:def:group/initial-group} IV has no family-independent Baily--Borel assignment because Shah's remark [@Sha80, Rem. 3.3, p. 497] permits every @{term:def:exponent-of-abelian-group/exponent} $1$, $2$, and $3$; it is the contraction point of [@YZ23, Remark 2.2, p. 5].

(2) The @{term:def:reflection/reflection-group} of the Looijenga @{term:def:semitoroidal-compactification/semifan}. @thm:coble-looijenga-coxeter identifies every hyperplane as a pure root. At each $0$-cusp, only roots @{term:def:orthogonal-complement/orthogonal} to the cusp line contribute; their boundary traces are @{term:def:saturation/primitive} $(-2)$-roots and are exactly the @{term:not:hyperbolic-polytope-setting/mirrors} of the @{term:def:reflection-group} they generate. The induced @{term:def:semitoroidal-compactification/semifan} is therefore Coxeter. This @{term:def:reflection-group} has only $(-2)$-mirrors; the full $W^{(2,4)}$-Coxeter @{term:def:semitoroidal-compactification/semifan} of @thm:coble-coxeter-semifan additionally has $(-4)$-mirrors.

(3) Does the Looijenga @{term:def:semitoroidal-compactification/semifan} refine or coarsen the KSBA @{term:def:semitoroidal-compactification/semifan}, or are they incomparable? Specify the moduli problem, @{term:def:period-map/period} @{term:def:group/group} and divisor on both sides. The four restricted Enriques @{term:def:semitoroidal-compactification/semifans} are computed by @thm:coble-pair-semifan, and their normalized @{term:def:hsd-arithmetic-subgroup/arithmetic} closure is @thm:coble-semitoroidal-normalized-closure. Do they give the @{term:def:closed-cone/cones} of constancy for the direct Coble @{term:def:ksba-compactification/stable-pairs} of @prob:direct-semifan? Determine the limits and their components, branches and conductor in research#669/#740, and prove constancy and separation on the proposed regions in #768.

At the unpolarized @{term:def:hsd-arithmetic-subgroup/arithmetic} cusp, determine the intrinsic root-to-curve dictionary for the Coxeter fan of @thm:coble-coxeter-semifan, as asked in @warn:coble-marking. Construct the [comparison]{.other-sense} map from the plane-sextic GIT quotient $\Gamma_{T_{\mathrm{irr}}}\backslash\bD(T_\Co)$, with its marking data, to the chosen direct Coble moduli problem, and determine the geometrically relevant @{term:not:coxeter-polytope-faces/walls} among the @{term:def:hsd-arithmetic-subgroup/arithmetic} traces of @thm:coble-cusp-admissibility.
:::

::: {.proof}
**The image-cycle criterion.** Put $M=\overline M_{0,0}(\PP^2,6)$ and write $\Phi(\mu)=\mu_*[D]$ for the @{term:def:codomain-of-a-map/image} cycle of a [stable]{.other-sense} map $\mu:D\to\PP^2$, with multiplicities retained. Chen--Coskun's theorem [@CC11, Thm. 1.4, p. 4; proof pp. 9--10] makes this a @{term:def:cells/morphism} to $\operatorname{Chow}_{6,0,2}$. Fulton--Pandharipande [@FulPan97, §0.4, Thms. 1, 2 and 3, pp. 6--7, 11--12] show that $M$ is @{term:def:irreducible-closed-subset/irreducible} and that its smooth-domain locus is dense.

Let $U\subset M$ consist of birational maps from $\PP^1$ whose @{term:def:codomain-of-a-map/images} have only @{term:def:nodal-curve/ordinary-nodes}. Transversality makes this condition open: a node has two [regular]{.other-sense} identification equations at its preimage pair, compactness excludes new identifications away from those pairs and the diagonal, and the immersion condition is open. Dolgachev's Winger parametrization ([@Dol17a, §7, pp. 13--14]) supplies a point of $U$, so $U$ is dense in $M$. Normalization gives $\Phi(U)=\Sigma_{10A_1}$: the @{term:def:codomain-of-a-map/image} is an @{term:def:irreducible-closed-subset/irreducible} rational sextic, whose total $\delta$-invariant is $10$, and therefore has exactly ten $A_1$ singularities. Hence continuity and properness of $M$ give
$$
\Phi(M)=\overline{\Sigma}_{10A_1}.
$$
Every central [stable]{.other-sense} map below therefore certifies closure; curve selection turns it into an algebraic arc whose general members are @{term:def:irreducible-closed-subset/irreducible} ten-nodal sextics.

**Included rows.** Let $h_m(u:v)=(u^m:v^m)$, of @{term:def:degree-of-finite-morphism/degree} $m$. For a line $L$ or smooth conic $Q$ choose a birational parametrization $\rho_L$ or $\rho_Q$. Then $(\rho_L\circ h_m)_*[\PP^1]=m[L]$ and $(\rho_Q\circ h_m)_*[\PP^1]=m[Q]$. A @{term:def:nodal-curve/nodal} tree of $\PP^1$'s has [arithmetic]{.other-sense} genus zero, and the following [stable]{.other-sense} maps have the [exact]{.other-sense} displayed central cycles:

- **II(1).** Three maps $\rho_{Q_i}$ form a chain, glued at the two common points of the conics, with @{term:def:codomain-of-a-map/image} cycle $Q_1+Q_2+Q_3$. Explicitly, $\rho_{Q_a}(u:v)=[au^2:uv:-v^2]$ parametrizes $Q_a=(x_0x_2+ax_1^2=0)$ birationally.
- **II(2).** A main map $\rho_L\circ h_2$ and four maps $\rho_{L_i}$, each leaf attached at $L\cap L_i$, give @{term:def:codomain-of-a-map/image} cycle $2L+\sum_iL_i$.
- **II(3).** A double cover $\rho_Q\circ h_2$ and a map $\rho_R$ onto the quadric $R$, joined at one of the four points of $Q\cap R$, give @{term:def:codomain-of-a-map/image} cycle $2Q+R$. If $R$ [splits]{.other-sense} as two lines, use birational parametrizations of those two lines instead of $\rho_R$.
- **III(1).** The same two-component construction with a double cover of $Q$ and a birational parametrization of the other conic gives @{term:def:codomain-of-a-map/image} cycle $2Q+R$.
- **III(2).** Three double covers $\rho_{L_i}\circ h_2$, joined in a chain at $L_1\cap L_2$ and $L_2\cap L_3$, give @{term:def:codomain-of-a-map/image} cycle $2L_1+2L_2+2L_3$.
- **IV.** A single $\rho_Q\circ h_3$ gives @{term:def:codomain-of-a-map/image} cycle $3Q$, the degree-three conic cover already used in @thm:coble-arrangement-nonempty.

**Exclusion of II(4).** Suppose the double smooth cubic $2E$ belonged to $\overline{\Sigma}_{10A_1}$. The image-cycle criterion would give a [stable]{.other-sense} map $\mu:D\to\PP^2$ with $\mu_*[D]=2[E]$. Every @{term:def:codomain-of-a-map/domain} component has rational normalization, since the connected @{term:def:nodal-curve/nodal} [domain]{.other-sense} has [arithmetic]{.other-sense} genus zero. At least one nonconstant component must therefore map onto $E$, producing a nonconstant @{term:def:cells/morphism} $\PP^1\to E$. No such @{term:def:cells/morphism} exists when $E$ is a smooth [elliptic]{.other-sense} cubic. Hence $2E\notin\overline{\Sigma}_{10A_1}$.

**The cusp directions.** Shah's theorem [@Sha80, Thm. 3.2, p. 493] gives @{term:def:exponent-of-abelian-group/exponents} $1$, $2$, and $3$ to @{term:def:group/initial-groups} I, II, and III. Those @{term:def:exponent-of-abelian-group/exponents} match Types I, II, and III in Alexeev--Engel--Thompson's definition [@AET23, Def. 2.2, p. 6]. Their §3B [@AET23, pp. 15--16] then gives the rank-one/Type III/$0$-cusp and rank-two/Type II/$1$-cusp convention. The unique $0$-cusp for @{term:def:group/initial-group} III is the full-group @{term:def:group-orbit/orbit} of @thm:unpolarized-cusps.
:::

::: {.theorem #thm:coble-looijenga-coxeter title="The ten-nodal Looijenga semifan is a Coxeter semifan"}
With $P=\generators H\oplus L$ and $Q=P^{\perp\lkt}=T_\Co$ as in the sextic construction, put $c=\gamma([H/2])\in A_Q$. Every hyperplane of $\mch^{*}_{10A_1}$ is cut out by a pure root $r\in Q$ of square $-2$ satisfying the divided-class condition $[r/2]=c$. These hyperplanes form one $\Gamma_{10A_1}$-orbit, and already one @{term:def:group-orbit/orbit} of the @{term:def:mm-integral-spinor-data}.

At a $0$-cusp [represented]{.other-sense} by a @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic-vector} $\eta$, the contributing traces form the [complete]{.other-sense} @{term:not:hyperbolic-polytope-setting/mirror} arrangement of the @{term:def:group/group} generated by their integral @{term:def:reflection-in-a-vector/reflections}. Consequently the Looijenga @{term:def:semitoroidal-compactification/semifan} of $\Gamma_{10A_1}\backslash D(T_\Co)$ at every $0$-cusp is the @{term:def:coxeter-semifan} of that @{term:def:reflection-group}. Its @{term:not:hyperbolic-polytope-setting/mirrors} all have normal square $-2$; the full $W^{(2,4)}$-Coxeter @{term:def:semitoroidal-compactification/semifan} of @thm:coble-coxeter-semifan also has $(-4)$-mirrors.
:::

::: {.proof}
**Pure roots.** Let $\Lambda_1=H^{\perp\lkt}$. A root $r\in\Lambda_1$ has @{term:def:lattice-divisibility/divisibility} two there exactly when $u=(H+r)/2$ is integral in the K3 @{term:def:lattice/lattice} (see [@YZZ25, Lemma 4.8, p. 14, and its proof]). Decompose $r=t+s$ with $t\in L_\QQ$ and $s\in Q_\QQ$, and write $t=\tfrac12\sum_i n_i\ell_i$ for the node roots $\ell_i$ of $L$. Integrality of $r$ makes $t\in L^*$, so $n_i\in\ZZ$. Since $r^2=s^2-\tfrac12\sum_i n_i^2=-2$, a nonempty hyperplane section of $D(Q)$ has $s^2<0$; indeed $s^\perp$ has @{term:def:signature} $(2,8)$ exactly when $s^2<0$. Thus $\sum_i n_i^2<4$, so each nonzero $n_i$ is $\pm1$. But $u\cdot\ell_i=-n_i/2$ is an integer, forcing every $n_i$ to be [even]{.other-sense}. Consequently $t=0$. The root therefore lies in $Q$ itself, and the graph of the discriminant gluing shows that $u$ is integral exactly when $[r/2]=\gamma([H/2])$ in $A_Q$ (with the quadratic-form @{term:def:form-twist} suppressed in this notation).

The @{term:def:group-orbit/orbit} calculation. Put $B=U_1\perp U_2\perp I_{0,7}$ and let $\rho$ be reduction modulo $2$ on $B$. @{term:not:coxeter-polytope-faces/initial-wall}'s Theorem 4 [@Wal62, Thm. 4] classifies the @{term:def:saturation/primitive-vectors} of an @{term:def:definiteness/indefinite} @{term:def:unimodular/unimodular-lattice} by @{term:not:lattice-basic-invariants} and [ordinary]{.other-sense}/@{term:def:characteristic-of-field/characteristic} type. A norm-$(-1)$ vector of $B$ is [ordinary]{.other-sense}: a @{term:def:characteristic-vector} has [odd]{.other-sense} square congruent to $\sigma(B)=2-9\equiv1\pmod8$, whereas $-1\equiv7\pmod8$. Hence these vectors form one $O(B)$-orbit. Let $F=\Stab_{O(A_Q)}(\gamma[H/2])$ and let $R$ be the @{term:def:codomain-of-a-map/image} in $F$ of the @{term:def:group-orbit/stabilizer} of a root $r$ in this @{term:def:group-orbit/orbit}. Since $B=\ZZ r\perp r^\perp$, this @{term:def:group-orbit/stabilizer} is $O(r^\perp)$; surjectivity for the @{term:def:even-lattice/even} $2$-elementary [twist]{.other-sense} $r^\perp(2)$ identifies $R$ with $O(r^\perp/2r^\perp)$ (@thm:two-elementary-surjectivity). The @{term:def:mm-integral-spinor-data}'s @{term:def:group-orbit/orbits} over the fixed class are the right cosets $F/R$.

The finite @{term:def:codomain-of-a-map/image} of $\Gamma_{10A_1}$ is the @{term:def:group/group} $H_{10}$ obtained from the ten node permutations through the same gluing, and the $\Gamma_{10A_1}$-orbits are the double cosets $H_{10}\backslash F/R$. Indeed, the normalizer description in [@YZZ25, Lemma 4.5, p. 13] reduces the action on $A_P$ to node permutations: the sign changes in $W(A_1^{10})$ are trivial modulo $2$. Every permutation lifts by the two discriminant-surjectivity theorems, and the @{term:def:mm-integral-spinor-data} on $Q$ is contained in $\Gamma_{10A_1}$. Passing to the component-preserving subgroup causes no further [split]{.other-sense}: $r^\perp$ is @{term:def:odd-lattice/odd} unimodular of @{term:def:signature} $(2,8)$, so it contains a positive norm-one vector, whose @{term:def:reflection-in-a-vector/reflection} is discriminant-trivial, component-reversing, and fixes the root. The sign map $-\id$ also lies in the @{term:def:kernel-cokernel}, so root vectors and their hyperplanes have the same @{term:def:group-orbit/orbits}. The finite-group and double-coset calculation is recorded in `computations/reports/coble_10a1-looijenga-cusp-run.txt`. It returns $|F|=|R|=94\,755\,225\,600$, hence $[F:R]=1$, and exactly one double coset $H_{10}\backslash F/R$. Thus both @{term:def:group-orbit/orbit} counts in the theorem are $1$.

**The boundary traces.** At an @{term:def:isotropic-subspace/isotropic} line $I=\ZZ\eta$, Looijenga's Example 6.4 uses exactly the hyperplanes containing $I$ to decompose the @{term:def:closed-cone/cone} $C_{I,+}$ [@Loo02, Ex. 6.4]. Thus a contributing root satisfies $(r,\eta)=0$, and its normal in $K=\eta^\perp/\ZZ\eta$ is $\bar r=r\bmod\ZZ\eta$, with $\bar r^2=-2$. It is @{term:def:saturation/primitive}: if $\bar r=kv$ in the @{term:def:even-lattice} $K$, then $-2=k^2v^2$ forces $k=\pm1$. Its @{term:def:reflection-in-a-vector/reflection} is therefore an integral $(-2)$-reflection of $K$.

Write $\mathcal R_{c,\eta}$ for this set of trace roots, and let $W_{c,\eta}\leq O(K)$ be the @{term:def:group/group} generated by the @{term:def:reflection-in-a-vector/reflections} $s_{\bar r}$, $\bar r\in\mathcal R_{c,\eta}$. Each trace root furnishes a @{term:not:hyperbolic-polytope-setting/mirror} $m_{\bar r}=\bar r^\perp\intersect\HH(K)$ in the @{term:def:hyperbolic-model/hyperbolic} space $\HH(K)$ of $K\tensor\RR$: the @{term:def:lattice/lattice} $K=\eta^\perp/\ZZ\eta$ has @{term:def:signature} $(1,8)$, one positive direction, since $Q$ has @{term:def:signature} $(2,9)$ and $\eta$ is @{term:def:isotropic-subspace/isotropic}, and $\HH(K)$ is the space of positive rays in a fixed component of $\{x:x^2>0\}$, identified with the sheet of $\{x:x^2=1\}$ in that component; for $x,y$ on the sheet, $(x,y)\geq1$ and $d(x,y)=\operatorname{arccosh}(x,y)$. The @{term:not:hyperbolic-polytope-setting/mirror} is nonempty, because $\bar r^2=-2$ leaves $\bar r^\perp$ of @{term:def:signature} $(1,7)$, which meets every component of $\{x:x^2>0\}$. Let $\mathscr H=\{m_{\bar r}:\bar r\in\mathcal R_{c,\eta}\}$ be the trace arrangement.

**Stability.** For a contributing root $r$, the formula $s_r(x)=x+(x,r)r$ shows that $s_r$ fixes $\eta$, because $(r,\eta)=0$, and @{term:def:group-orbit/preserves} $\eta^\perp$, so it descends to an isometry of $K$; that isometry is $s_{\bar r}$, since for $x\in\eta^\perp$ the pairing $(x,r)$ depends only on $\bar x$. Because pairings in $Q=B(2)$ are [even]{.other-sense}, $s_r(x)-x\in2Q$ for every $x\in Q$; hence $s_r$ acts trivially on $A_Q$. If $r'$ is another contributing root, it follows that $s_r(r')$ has square $-2$, that $[s_r(r')/2]=[r'/2]=c$, and that $(s_r(r'),\eta)=(r',s_r\eta)=0$: it is again a contributing root, and its trace is
$$
\overline{s_r(r')}=\overline{r'+(r',r)r}=\bar r'+(\bar r',\bar r)\bar r=s_{\bar r}(\bar r').
$$
Each $s_{\bar r}$ is an @{term:def:endomorphism-monoid/involution}, so it carries $\mathcal R_{c,\eta}$ onto itself; therefore $W_{c,\eta}$ permutes $\mathcal R_{c,\eta}$ and permutes the @{term:not:hyperbolic-polytope-setting/mirrors}, $w(m_{\bar r})=m_{w\bar r}$. Each generator fixes its @{term:not:hyperbolic-polytope-setting/mirror}, a nonempty subset of the chosen component, pointwise, hence maps that component to itself, and $W_{c,\eta}$ acts on $\HH(K)$. This verifies condition (D1) of [@Bou08, Ch. V §3 no. 1, printed p. 76] for $\HH(K)$, $\mathscr H$ and $W_{c,\eta}$: the $W_{c,\eta}$-translates of the members of $\mathscr H$ are again members of $\mathscr H$.

**Local finiteness.** Lemma 1 of [@Bou08, Ch. V §3 no. 1, printed p. 76] states that such an arrangement is locally finite once condition (D'2) of the same number holds: for compact subsets $C,C'$ of the space, the set of $w\in W_{c,\eta}$ with $w(C)\intersect C'\neq\varnothing$ is finite. The proof uses no @{term:def:euclidean-structure/initial-euclidean-structure}: a @{term:not:hyperbolic-polytope-setting/mirror} $m$ meeting a compact $C$ furnishes an element $s_m$ of the @{term:def:group/group} with $s_m(C)\intersect C\neq\varnothing$, because $s_m$ fixes $C\intersect m$ pointwise, and (D'2) leaves finitely many such elements; distinct @{term:not:hyperbolic-polytope-setting/mirrors} give distinct @{term:def:reflection-in-a-vector/reflections}: two trace roots with the same @{term:not:hyperbolic-polytope-setting/mirror} are proportional, since at a point $x$ of that @{term:not:hyperbolic-polytope-setting/mirror} both lie in $\{v:(v,x)=0,\ v\perp T_xm\}$, a line, the @{term:def:orthogonal-complement/orthogonal-complement} of $T_xm$ being two-dimensional and containing $x$; and proportional roots of the same square $-2$ differ by a sign. The elements of $W_{c,\eta}$ are integral matrices in a @{term:def:based-module} of $K$, so they form a @{term:def:closed-subset/closed} discrete set of isometries of $\HH(K)$. The isometries $g$ with $d(gx_0,x_0)\leq R$, for fixed $x_0\in\HH(K)$ and $R>0$, form a compact set: writing a point $y$ of the sheet as $y=\lambda x_0+y'$ with $y'\perp x_0$ gives $\lambda=(y,x_0)$ and $y'^2=1-\lambda^2$, so the bound $(gx_0,x_0)\leq\cosh R$ bounds the column $gx_0$, and it bounds $g^{-1}x_0$ as well; for $v\in x_0^\perp$ the component of $gv$ along $x_0$ is $(gv,x_0)=(v,g^{-1}x_0)$, which is bounded, and the component in $x_0^\perp$ has square $v^2-(gv,x_0)^2$, which is bounded; in the @{term:def:definiteness/negative-definite} space $x_0^\perp$ a bounded square bounds the vector. A @{term:def:closed-subset/closed-set} of matrices with bounded entries is compact. Finally, if $w(C)\intersect C'\neq\varnothing$, say $wc\in C'$ with $c\in C$, then
$$
d(wx_0,x_0)\leq d(wx_0,wc)+d(wc,x_0)=d(x_0,c)+d(wc,x_0),
$$
bounded in terms of $C$ and $C'$ alone; so $\{w\in W_{c,\eta}: w(C)\intersect C'\neq\varnothing\}$ is a @{term:def:closed-subset/closed} discrete subset of a compact set, and is finite. Since $\HH(K)$ is locally compact, this is (D2) in the equivalent form (D'2) recorded on the same page, and since the @{term:def:closed-subset/closed} balls of $\HH(K)$ are compact, $\mathscr H$ is locally finite — Lemma 1, with its proof unchanged.

**Simple transitivity.** Let the chambers of $\mathscr H$ be the connected components of $\HH(K)\setminus\bigcup\mathscr H$; by the stability just proved, $W_{c,\eta}$ permutes them. The chamber calculus of [@Bou08, Ch. V §1 no. 3, Def. 2 and Prop. 7, and no. 4, Props. 8 and 9] holds for the locally finite family $\mathscr H$ of @{term:def:hyperbolic-model/hyperbolic} hyperplanes with the same proofs, because it rests only on the local finiteness of the family, the convexity of its half-spaces, geodesic [@Car92, Chapter 3, Definition 2.1] segments, and the restriction of the family to one of its hyperplanes, all of which @{term:def:hyperbolic-model/hyperbolic} space shares. In particular, a chamber is open and convex and is a component of the complement of the union (Ch. V §1 no. 3, Def. 2 and the discussion following it, printed p. 64); the closure of a chamber is the intersection of the @{term:def:closed-half-space/closed-half-spaces} bounded by its @{term:not:coxeter-polytope-faces/walls} (Ch. V §1 no. 4, Prop. 9, printed p. 66); every member of the arrangement is the @{term:not:coxeter-polytope-faces} of some chamber (Ch. V §1 no. 4, Prop. 8, printed p. 66); and a hyperplane that is not a member of the arrangement meets some chamber (Ch. V §1 no. 3, Prop. 7 (ii), printed p. 65). The action of $W_{c,\eta}$ on chambers is simply transitive: for a fixed chamber $C$ and every chamber $C'$ there is a unique $w\in W_{c,\eta}$ with $w(C)=C'$. That is Theorem 1 (iii) of [@Bou08, Ch. V §3 no. 3, printed pp. 78--79], whose hypotheses (D1) and (D2) hold by the two preceding paragraphs. Bourbaki proves the theorem over a @{term:def:euclidean-structure/euclidean} affine space; within §3 the @{term:def:euclidean-structure/initial-euclidean-structure} enters exactly once, in the inequality of the proof of Lemma 2 (i), [@Bou08, Ch. V §3 no. 2, printed p. 77], and the rest is the chamber calculus of §1 and the Coxeter relations. For @{term:def:hyperbolic-model/hyperbolic} @{term:def:reflection-in-a-vector/reflections}, the required inequality follows from distance minimization. Let $a\in C$ and let $J$ be the @{term:def:group-orbit/orbit} of a point $x\in\HH(K)$ under the @{term:def:group/group} generated by the @{term:def:reflection-in-a-vector/reflections} in the @{term:not:coxeter-polytope-faces/walls} of $C$. A @{term:def:closed-subset/closed} ball about $a$ meeting $J$ meets it in finitely many points, by (D'2), so some $y\in J$ minimizes $d(a,y')$ over $y'\in J$; then $y\in\bar C$. Let $m_{\bar r}$ be a @{term:not:coxeter-polytope-faces} of $C$, its root [labeled]{.other-sense} so that $(a,\bar r)>0$; the label exists because $(x,\bar r)$ has constant sign on the connected chamber $C$ and vanishes only on the @{term:not:hyperbolic-polytope-setting/mirror}. Since $s_{\bar r}$ belongs to the @{term:def:group/group} of which $J$ is an @{term:def:group-orbit/orbit}, the point $s_{\bar r}(y)$ lies in $J$, so $d(a,s_{\bar r}y)\geq d(a,y)$, that is, $\operatorname{arccosh}$ being increasing, $(a,s_{\bar r}y)\geq(a,y)$. For a @{term:def:hyperbolic-model/hyperbolic} @{term:def:reflection-in-a-vector/reflection},
$$
(a,s_{\bar r}y)=\qty{a,\;y+(y,\bar r)\bar r}=(a,y)+(a,\bar r)(y,\bar r),
$$
so $(a,\bar r)(y,\bar r)\geq0$, and $(a,\bar r)>0$ gives $(y,\bar r)\geq0$: the point $y$ lies in the @{term:def:closed-half-space} of the @{term:not:coxeter-polytope-faces} $m_{\bar r}$ that contains $C$. Bourbaki's @{term:def:euclidean-structure/euclidean} proof of the same step reduces the inequality to $(t|u)\geq0$ for the components $t$ and $u$ of $a$ and $y$ @{term:def:orthogonal-complement/orthogonal} to the @{term:not:coxeter-polytope-faces}; the display above is its @{term:def:hyperbolic-form/hyperbolic-form}, with $(a,\bar r)$ and $(y,\bar r)$ the signed normal components. The @{term:def:closed-subset/closed} chamber being the intersection of the @{term:def:closed-half-space/closed-half-spaces} of its @{term:not:coxeter-polytope-faces/walls}, $y\in\bar C$. This proves Lemma 2 (i) of [@Bou08, Ch. V §3 no. 2, printed pp. 77--78] for $\HH(K)$; parts (ii) and (iii) of that lemma, every chamber being a $W_{c,\eta}$-translate of $C$ and $W_{c,\eta}$ being generated by the @{term:def:reflection-in-a-vector/reflections} in the @{term:not:coxeter-polytope-faces/walls} of $C$, follow from (i) by the combinatorial arguments of the same number, and Theorem 1 (iii) then gives the simple transitivity, its uniqueness argument being the relation (3) of that proof, a consequence of the Coxeter relations among the @{term:not:coxeter-polytope-faces} @{term:def:reflection-in-a-vector/reflections} in which no geometry enters.

The @{term:not:hyperbolic-polytope-setting/mirror} arrangement. Let $t\in W_{c,\eta}$ be a @{term:def:reflection-in-a-vector/reflection}: $t\ne1$, $t^2=1$, and the fixed set of $t$ in $\HH(K)$ is a @{term:def:hyperbolic-model/hyperbolic} hyperplane $M$, which $t$ fixes pointwise. Suppose $M\notin\mathscr H$. By Prop. 7 (ii) of §1, cited above, some chamber $C'$ of $\mathscr H$ meets $M$. Every point of $M\intersect C'$ is fixed by $t$, so the chambers $C'$ and $t(C')$, the latter a chamber because $t$ permutes the chambers, meet; two components of one complement are equal or disjoint, so $t(C')=C'$, and simple transitivity gives $t=1$, contradicting $t\ne1$. Every @{term:def:reflection-in-a-vector/reflection} of $W_{c,\eta}$ therefore has its @{term:not:hyperbolic-polytope-setting/mirror} in $\mathscr H$: the trace arrangement is exactly the @{term:def:complete-mirror-arrangement} of $W_{c,\eta}$, which is Theorem 1 (iv) of [@Bou08, Ch. V §3 no. 3, printed p. 79] read for $\HH(K)$. By [@Vin85, Introduction, no. 1, printed pp. 31--32], a discrete @{term:def:group/group} of motions of a space of constant [curvature]{.other-sense} [@Car92, Chapter 8] that is generated by @{term:def:reflection-in-a-vector/reflections} in hyperplanes is the @{term:def:group/group} generated by the @{term:def:reflection-in-a-vector/reflections} in the @{term:not:coxeter-polytope-faces/walls} of any of the convex polytopes into which the space is partitioned by the @{term:not:hyperbolic-polytope-setting/mirrors} of all its @{term:def:reflection-in-a-vector/reflections}, those polytopes being @{term:def:fundamental-domain/fundamental-domains}; the hypotheses hold here, $W_{c,\eta}$ being discrete by the preceding paragraphs and the @{term:not:hyperbolic-polytope-setting/mirrors} of all its @{term:def:reflection-in-a-vector/reflections} being the members of $\mathscr H$ by what was just proved. The chambers of $\mathscr H$ therefore give the stated @{term:def:coxeter-semifan} in the sense of [@AEGS25, Definition 5.1, printed p. 609]. All these @{term:not:hyperbolic-polytope-setting/mirrors} have normal square $-2$; the full $W^{(2,4)}$-Coxeter @{term:def:semitoroidal-compactification/semifan} additionally has $(-4)$-mirrors.
:::

## dlt and KSBA stable models

::: {#qst:coble-dlt-models-pot-geometry .question title="Open problem: Coble-specific dlt models and pot geometry"}


Research: [research#669](https://github.com/dzackgarza/research/issues/669).

Fix the intended direct Coble stable-pair problem, including its relative divisor, and construct its @{term:def:flower-pot-degeneration/pot} components and @{term:def:stalk/stalk} assemblies through the @{term:def:coble-divisor-model/divisor-models} of @def:coble-divisor-model and the quotient construction of @prob:dlt-quotient.

- @{term:def:flower-pot-degeneration/initial-pot} component and its contraction. Specify the resolved component pair, its boundary and conductor, the [regular]{.other-sense} @{term:def:endomorphism-monoid/involution} on its covering component, and the contracted quotient pair. When a component is proposed to be a @{term:def:singular-coble}, identify its @{term:def:resolved-coble}, the curve contracted, and the resulting $\frac14(1,1)$ singularity by the local model of @prop:coble-quarter-singularity. Determine the induced @{term:def:numerical-polarization/polarization} and @{term:conv:stable-subgroup/stable} boundary, and prove that the proposed component occurs in the degeneration.

- @{term:def:flower-pot-degeneration/initial-stalk-assembly} and Heegner specialization. Construct the [comparison]{.other-sense} between the Enriques degeneration specializing to the specified Heegner locus and the direct Coble degeneration. Track the integral-affine configuration, component pairs, double curves, conductor gluing, fixed divisors and exceptional root through the specialization, equivariant modification and @{term:def:ksba-compactification/stable} contraction. Prove the required compatibility in @prob:algebraic-extension, @prob:dlt-quotient and @prob:stable-proj, and identify every resulting component and gluing in @prob:component-classification.

- The @{term:def:coble-marked-root/marked-root} as a @{term:def:scheme-as-lrs/scheme}. Resolve @qst:coble-stable-root-purity-and-genus for the positive-degree $0<\kappa<1$ family. Compare the @{term:def:ksba-compactification/stable} closure's @{term:def:flat-morphism/flat} @{term:def:scheme-as-lrs/scheme} @{term:def:base-scheme/fibre}, its one-dimensional cycle, its @{term:def:coble-root-specialization-objects/pure-curve}, its central scheme-theoretic [image]{.other-sense} and its curves on normalized components. Prove the required @{term:def:scheme-as-lrs/scheme} [comparisons]{.other-sense} and pure-curve genus zero under the @{term:def:ksba-compactification/stable} contraction.
- **Global dlt realization.** Construct the prescribed marked Kulikov family with its [regular]{.other-sense} @{term:def:endomorphism-monoid/involution}, nonempty divisorial fixed locus and invariant @{term:def:flat-morphism/flat} Cartier polarizer satisfying @prop:coble-global-dlt-fixed-root. Construct any required equivariant modification and prove that it @{term:def:group-orbit/preserves} the generic pair, full marking and stable-model [comparison]{.other-sense}. Determine the full Hurwitz boundary and normalized conductor of its quotient.
:::

::: {#qst:coble-monodromy-stable-models .question title="Open problem: monodromy invariants, polarization data and stable models"}


Research: [research#735](https://github.com/dzackgarza/research/issues/735), [research#785](https://github.com/dzackgarza/research/issues/785), [research#655](https://github.com/dzackgarza/research/issues/655), [research#669](https://github.com/dzackgarza/research/issues/669), [research#740](https://github.com/dzackgarza/research/issues/740), [research#768](https://github.com/dzackgarza/research/issues/768).

Fix the intended Coble family functor, its relative Picard class $h_S$, and the divisor defining its stable-pair problem. For a degeneration in that functor, distinguish $h_S$ and its @{term:def:pullback-of-divisor/pullback} to the K3 cover from the marked cusp monodromy invariant $\lambda$. The latter belongs to the cusp @{term:def:lattice/lattice} and varies with the degeneration. Component @{term:def:period-map/periods} and [gluing data]{.other-sense} are further inputs, as in @sec-ias-monodromy-volume and @thm:ia-data-verdict.

- For each direct Coble cusp, determine the admissible monodromy invariants and the mirror-lattice identification used to construct the corresponding @{term:def:toric-model-anticanonical} and @{term:def:symington_polytope}. In the AEGS normalization, the root-pairing coordinates are $\ell_i=\lambda\cdot\alpha_i$ [@AEGS25, §4.2]. Derive the polygon [lengths]{.other-sense}, surgery sizes, [divisibility]{.other-sense} conditions and collision data from that construction, and specify the @{term:def:lattice/lattice} [comparisons]{.other-sense} relating these data to $h_S$ and its @{term:def:pullback-of-divisor/pullback}.

- Determine how the chosen @{term:def:numerical-polarization/polarization} and @{term:def:ksba-compactification/stable} divisor are [represented]{.other-sense} by the @{term:def:integral-affine-divisor} $R_{\mathrm{IA}}$ of @def:integral-affine-divisor, including its component line bundles $L_i$ and @{term:def:free-category/edge} weights. Specify the additional toric, triangulation, @{term:def:period-map/period} and gluing choices required to realize these data in a @{term:def:coble-divisor-model}.

- Realize the admissible data by actual equivariant Kulikov and @{term:def:coble-divisor-model/divisor-models}, form the Coble dlt quotient, and determine the @{term:def:ksba-compactification/stable} contraction. Prove slc stability, identify its component pairs and conductor gluings, and prove completeness of the claimed stable-limit classification (@prob:affine-realization, @prob:algebraic-extension, @prob:dlt-quotient, @prob:stable-proj).

- Identify the regions of constant @{term:def:ksba-compactification/stable} combinatorial type with the proposed @{term:def:semitoroidal-compactification/semifan} and compare the corresponding KSBA strata (@prob:direct-semifan, @prob:restricted-semifan). Determine the component and gluing moduli within each stratum (@thm:ia-data-verdict).
:::

## Foundational equations and computational verification

::: {.theorem #thm:coble-explicit-sextic title="The ten-nodal sextic and its double plane, explicitly"}

The @{term:def:codomain-of-a-map/image} of
$$
\varphi\colon\PP^1\too\PP^2,\qquad [u:v]\mapsto[-v^6+3u^5v:\;u^6+3uv^5:\;-5u^3v^3]
$$
is the @{term:def:irreducible-closed-subset/irreducible} plane sextic
$$
F = 27x^5z+5x^3y^3+150x^2y^2z^2-120xyz^4+27y^5z+32z^6,
$$
which is the member at $(\lambda:\mu)=(27:5)$ of the pencil $\mu(xy+z^2)^3+\lambda z(x^5+y^5+z^5+5x^2y^2z-5xyz^3)$ of [@Dol17a, §7, pp. 13--14], read with $z^5$ appearing once in the quintic factor; $\varphi$ is birational onto it.

The sextic has exactly ten singular points, all @{term:def:nodal-curve/ordinary-nodes}. They lie in the chart $z = 1$; their $y$-coordinates are the roots of
$$
(y^2+6y+4)\,(y^4-8y^3+24y^2+8y+16)\,(y^4+2y^3+24y^2-32y+16),
$$
and for each such $y$ the $x$-coordinate is $x = -(y^9+3948y^4)/1760$. The two points at infinity, $(1:0:0)$ and $(0:1:0)$, are smooth, the line $z = 0$ being a three-fold tangent at each.

The double plane
$$
w^2 = F(x,y,z)\qquad\text{in }\PP(1,1,1,3)
$$
has an @{term:def:ordinary-double-point} over each of the ten nodes. Blowing up the ten nodes separates the two branches of $F$ at each, so the double cover of $\Bl_{10}\PP^2$ branched along the @{term:def:strict-transform/proper-transform} of $F$ is the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of the double plane; that cover is the surface $X$ of @prop:coble-cover-marking, whose proof computes its classes, and it has $K = 0$. Over the exceptional curve $E_i\subset\Bl_{10}\PP^2$ the cover is branched exactly at the two points where $E_i$ meets the @{term:def:strict-transform/proper-transform}, so $f^{-1}(E_i)\to E_i$ is a double cover of $\PP^1$ branched at two points, hence a $\PP^1$, and the ten $f^*E_i$ together with $f^*H$ are the eleven classes $e_0,e_1,\dots,e_{10}$ that proposition names, with $e_0^2 = 2H^2 = 2$ and $e_i^2 = 2E_i^2 = -2$ by the projection formula (@prop:double-cover-is-k3), all mutually @{term:def:orthogonal-complement/orthogonal}. This sextic is therefore a plane model of the @{term:def:marked-coble-cover}, and its ten nodes are the ten $(-2)$-classes of the marking of @thm:theta-co-coordinates.
:::

::: {.proof}

**The curve and its equation.** Substituting the three forms into $F$ gives $0$, so the @{term:def:codomain-of-a-map/image} lies on $F = 0$; and the sextics through the @{term:def:codomain-of-a-map/image} form a one-dimensional space, since the $37$ coefficient equations in the $28$ coefficients of a degree-$6$ form have @{term:def:rank-of-free-module/rank} $27$ (`computations/reports/coble_explicit-sextic-run.txt`). Thus $F$ is the implicit equation of the @{term:def:codomain-of-a-map/image} and coincides with the pencil member. $F$ is @{term:def:irreducible-closed-subset/irreducible} of @{term:def:degree-of-plane-pencil/degree} $6$, and $\gcd(f_0,f_1) = 1$ gives the three forms no common zero, so the degree-$6$ map is birational onto a degree-$6$ curve. That curve is rational, so the sum of the $\delta$-invariants of its singularities is $(6-1)(6-2)/2 = 10$.

**The ten nodes.** Dehomogenize at $z = 1$ and let $I$ be the ideal of $f, f_x, f_y$ there. Its lexicographic Gröbner [basis]{.other-sense} has leading monomials $x$ and $y^{10}$, so $I$ is zero-dimensional of @{term:def:degree-of-polynomial/degree} $10$ — the number of standard monomials — and the elimination gives $x = -(y^9+3948y^4)/1760$ as a polynomial in $y$, with the $y$-coordinates the roots of the displayed product of three squarefree factors of @{term:def:degree-of-polynomial/degrees} $2$, $4$, $4$. Hence there are exactly ten distinct singular points, and no more. That they are @{term:def:nodal-curve/ordinary-nodes} is decided point by point: at a singular point of a plane curve the lowest term of the local expansion has @{term:def:degree-of-plane-pencil/degree} at least $2$, and the point is a node exactly when that term is a @{term:def:polarization/nondegenerate} quadratic form, whose two factors are then distinct linear forms and give the two smooth branches; the quadratic part is @{term:def:polarization/nondegenerate} exactly when the Hessian determinant $f_{xx}f_{yy}-f_{xy}^2$ is nonzero there. The record evaluates that determinant at each point, in the number field $\Q[y]/(g)$ for each [irreducible]{.other-sense} factor $g$ of the degree-$10$ polynomial, and finds it nonzero on all three factors — so every one of the ten points has a @{term:def:polarization/nondegenerate} quadratic part, hence is an @{term:def:nodal-curve}. With $\sum_p\delta_p = 10$ from rationality and ten distinct singular points of $\delta\geq1$ each, no singular point is unaccounted for.

**The two points at infinity.** $F(x,y,0) = 5x^3y^3$, so $z = 0$ meets the curve only at $(1:0:0)$ and $(0:1:0)$, and in the charts $x = 1$ and $y = 1$ the linear terms at those points are $27z\neq0$: both are smooth, and all ten singularities lie in the chart $z = 1$.

**The double plane.** At an @{term:def:nodal-curve} a linear change of coordinates makes $F = xy + (\text{terms of degree}\geq3)$, so the surface $w^2 = F$ has the quadratic part $w^2-xy$ there, whose matrix $\begin{pmatrix}1&0&0\\0&0&-\frac12\\0&-\frac12&0\end{pmatrix}$ has determinant $-\frac14$: a @{term:def:polarization/nondegenerate} quadric @{term:def:closed-cone/cone}, that is an @{term:def:ordinary-double-point}. The double plane has $K = \pi^*(K_{\PP^2}+3H) = 0$, the branch curve being $6H$, and resolving an @{term:def:ordinary-double-point} is crepant, so the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} has $K = 0$; its exceptional curve over the $i$-th node is $f^{-1}(E_i)$, a $\PP^1$ as computed above, and @{term:not:divisor-adjunction/adjunction} $2g-2 = E^2+E\cdot K$ gives it square $-2$, in agreement with $2E_i^2 = -2$. The @{term:def:pullback-of-divisor/pullback} of a line has square $2\cdot1 = 2$ by the projection formula. These eleven classes are mutually @{term:def:orthogonal-complement/orthogonal}, and they are the ones @prop:coble-cover-marking names.
:::
