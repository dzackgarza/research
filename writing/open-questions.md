---
unit: reference
status: open
tags:
  - open-problems
  - conjectures
  - register
---

# Open questions and conjectures {#sec-open-questions}

[Coble compactification prerequisites](#sec-coble-goals-and-dependencies).

## Category theory

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| The unbounded higher family classifier | @qst:unbounded-higher-family-classifier. The full-slice obstruction is @prop:no-full-slice-cocartesian-classifier; the finite-dimensional strong-map theorem is @thm:strong-cocartesian-classifier. What are the unbounded universe, decoding family, and strong/lax comparison functors? | [research#858](https://github.com/dzackgarza/research/issues/858) |
| Mapping, arrow and truncation constructions in the unbounded model | @qst:higher-arrow-and-truncation-model. A hom-core differs from groupoid completion by @prop:completion-is-not-mapping-core; local cell dimension differs from categorical truncation. | [research#843](https://github.com/dzackgarza/research/issues/843) |
| Canonical identification and its universe | @qst:equality-construction, @qst:canonical-equality-universe. The endpoint quotient retains inertia (@prop:equality-double-quotient-inertia); the fixed-base existence predicate is proved in @prop:slice-equivalence-predicate. | [research#878](https://github.com/dzackgarza/research/issues/878) |
| Stable stems beyond the first worked example | @qst:stable-stem-from-qs, with @ex:qs-zero-first-stem as an input. | [research#879](https://github.com/dzackgarza/research/issues/879) |
| Distributional Gram operators and algebra-valued @{term:def:kernel-cokernel/kernels} | @qst:gram-operator-kernel, with scalar multiplication in @ex:scalar-kernel-multiplication. | [research#880](https://github.com/dzackgarza/research/issues/880) |

## Calculus on schemes

| Remaining question | Exact source | Owner |
|:---|:---|:---|
| Generation of holomorphic modules by holomorphic sections | @qst:calculus-holomorphic-module-generation, on the stated complex scheme and category of modules. | [research#884](https://github.com/dzackgarza/research/issues/884) |

## Lattices, integral forms and reflection groups

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| Finite-order discriminant lifts and geometric finite actions | @qst:coble-exact-order-discriminant-lifts, @qst:coble-finite-automorphism-realization. These concern finite actions; they are independent of the proved integral cusp-orbit lifting. | [research#860](https://github.com/dzackgarza/research/issues/860) |
| Mixed free and torsion isotropic lines and flags | @qst:mixed-isotropic-lines, with the value module, primitivity and allowed maps specified there. | [research#881](https://github.com/dzackgarza/research/issues/881) |
| Square relations retaining embedded integral glue | @qst:lattice-scissors-squares. The rational and integral square models, full zeroth @{term:def:group/groups} and loss of discriminant data are established in @thm:integral-lattice-squares-k0 and @ex:primitive-glue-discriminant-loss. | [research#850](https://github.com/dzackgarza/research/issues/850) |
| Integral higher Jordan comparison | @qst:jordan-higher-gw. The graded functor and the comparison away from the prime at each finite congruence level are @prop:canonical-jordan-graded-functor and @thm:jordan-finite-congruence-higher. The discrete full integral @{term:def:group/groups} and their positive-degree contributions remain. | [research#850](https://github.com/dzackgarza/research/issues/850) |
| Higher adelic descent for the specified form spectrum | @qst:adelic-descent-nonunimodular-forms. Actual groupoid descent and the nonpositive spectral comparison over $\ZZ$ are @thm:adelic-form-groupoid-descent and @thm:adelic-form-spectral-pi0. General-number-ring injectivity and the positive-degree comparison remain open. | [research#850](https://github.com/dzackgarza/research/issues/850) |
| Integral isotropic reduction for every specified @{term:def:group/group} | @qst:isotropic-reduction-fibres. The Coble and Sterk reductions are inputs to the classification for arbitrary specified arithmetic subgroups, isotropic lines, planes and flags. | [research#667](https://github.com/dzackgarza/research/issues/667), [research#836](https://github.com/dzackgarza/research/issues/836) |
| The quartic reflection groups and primary-source comparison | @qst:scattone-quartic-reflection-comparison. Specify the actual cusp @{term:def:group/group} and effective action in AEGS and compare them with Scattone’s asserted six-root completion; @lem:quartic-stable-reflections separates the stable and full reflection groups. | [research#657](https://github.com/dzackgarza/research/issues/657) |
| Exact hyperbolic covolumes and their geometric interpretation | @qst:exact-covolume, @qst:cusp-volume-moduli-invariant. How do reflection-chamber and finite-index-subgroup volumes contribute to a geometric invariant? | [research#660](https://github.com/dzackgarza/research/issues/660) |
| Indefinite theta coefficients, embedding classes and mass | @qst:regularized-theta, @qst:relative-embedding-class-number, @qst:embedding-orbits-arithmetic-subgroup, @qst:primitive-orbit-mass. The local @{term:def:group/groups} are the full local @{term:def:group/groups} or the closures of the chosen arithmetic subgroup; the counts retain stabilizer weights. | [research#660](https://github.com/dzackgarza/research/issues/660) |

## Coble definitions and comparison maps

The fixed family functors are the surface stack $\mathcal C$, branch-pair stack $\mathcal C^{\mathrm{br}}$, cover stack $\mathcal K$, relative degree-two variants $\mathcal C_2,\mathcal K_2$, ample-polarized variants $\mathcal C_d^{\mathrm{amp}}$, bare contracted surface stack $\mathcal V_2$ and resolution correspondence $\mathfrak{Res}_2$. Their definitions and maps are collected in the [goal table](#sec-coble-goals-and-dependencies). A line bundle, relative Picard class, numerical class, marking and plane presentation are specified additions to those objects.

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| Ample and quasi-polarized families; contraction and simultaneous resolution | @qst:coble-ample-quasipolarized-comparison, @qst:coble-relative-degree-two-polarization, @prob:cover-singular-equivalence. The branch-normalized Picard gerbe and the left-hand resolution comparison are proved; the remaining relative comparison with $\mathcal V_2$ must hold on the stated bases. | [research#797](https://github.com/dzackgarza/research/issues/797), [research#666](https://github.com/dzackgarza/research/issues/666) |
| Coverage by the projective presentation | @rmk:direct-coverage-scope, @prob:B21 and @thm:atlas-inputs-for-the-presented-locus. Essential surjectivity is false already on complex points: @thm:presentation-fails-on-complex-points retains a second @{term:def:endomorphism-monoid/involution} $k$ with $K_{Z_k}^2=0$ rather than the presented $K_Y^2=8$, so every tuple of @def:resolved-coble-cover-tuple need not have a presentation and $\mathcal P$ cannot be an atlas of $\mathfrak F_{\mathrm{all}}$. On the actual one-node locus, @thm:larger-fppf-comparison supplies the full arbitrary-base algebraic reconstruction, finite-unramified enhancement scheme, automorphism sheaves and clopen canonical component. Compare the presentation with all double covers carrying a $\tau$-lift, treat off-locus enhancements, construct projective models on the excluded square-$(-4)$ walls, and determine whether another atlas exists for the broader tuple stack. The geometric-point @{term:def:codomain-of-a-map/image} and one-node auxiliary data are @thm:direct-projective-essential-image and @prop:second-involution-fibre; the family comparisons are @thm:unmarked-essential-image-and-two-fibres and @thm:all-isomorphism-target. | [research#665](https://github.com/dzackgarza/research/issues/665) |
| Projectivity after fppf descent | @qst:coble-projective-return. Is the descended proper flat algebraic space a scheme projective over the base for every descent datum in the original flat projective Coble-cover functor? | [research#665](https://github.com/dzackgarza/research/issues/665), [research#797](https://github.com/dzackgarza/research/issues/797) |
| @{term:def:period-map/initial-period} functors and their geometric monodromy groups | @prob:period-diagram, @prob:group-identification. Compare the fixed source and target stacks, inertia, @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} and universal representations; arithmetic stabilizer equalities are established inputs. | [research#663](https://github.com/dzackgarza/research/issues/663), [research#665](https://github.com/dzackgarza/research/issues/665), [research#666](https://github.com/dzackgarza/research/issues/666) |
| The central sign for the particular effective plane parameter base | @qst:gamma-co-sign-is-realised. Its base retains the specified resultant square root; the universal cover stack and the nonzero-equation parameter space have separately proved monodromy @{term:def:codomain-of-a-map/images}. | [research#663](https://github.com/dzackgarza/research/issues/663) |
| Fixed branch incidence and exceptional curves of a plane model | @qst:fixed-incidence-branch-singularities, @qst:quadric-sextic-exceptional-curves. | [research#675](https://github.com/dzackgarza/research/issues/675) |
| A distinguished elliptic fibration and the stable-limit geometry | @qst:distinguished-elliptic-fibration. Which geometric fibration corresponds to the integral arithmetic class? | [research#789](https://github.com/dzackgarza/research/issues/789) |
| Actual Coble–Mukai geometric representations | @qst:coble-mukai-naturality. The abstract $E_{10}$ @{term:def:lattice/lattice}, boundary isotropic subgroup, labelled and setwise Picard extension @{term:def:group/groups}, invariant K3 @{term:def:lattice/lattice} and compatible finite @{term:def:group/groups} are proved. Determine actual automorphism and transport @{term:def:codomain-of-a-map/images} on the same labelled, unlabelled or polarized family stack and compare their @{term:def:kernel-cokernel/kernels}. The unpolarized inertia counterexample has its stated [domain]{.other-sense}. | [research#673](https://github.com/dzackgarza/research/issues/673) |



- The global relative branch locus is @thm:coble-relative-branch-fitting-locus: for $f:S\to B$ in the fibrewise functor it is cut out by $\operatorname{Fitt}_2(R^1f_*\omega_f^{-2})$, compatibly with arbitrary base change. This solves @rmk:coble-relative-branch-locus. The intrinsic and fibrewise functors agree on reduced bases and differ on the explicit transverse dual-number deformation; the smooth codimension-three germ is @prop:coble-one-boundary-deformation-germ.

- $\mathcal C\simeq\mathcal C^{\mathrm{br}}$ (@prop:coble-relative-branch-equivalence), while $\mathcal K$ maps to them by a $\mu_2$-gerbe (@prop:coble-cover-root-gerbe). The complex algebraic models and their exact diagonal properties are @rmk:coble-moduli-functor-five-clauses. The integral anti-invariant VHS does not descend across deck rigidification (@prop:coble-cover-vhs-rigidification).
- The universal monodromy is @thm:gamma-co-is-the-stack-monodromy. The stable positive @{term:def:group/group} is the monodromy of the invariant-lattice-marked problem of @cor:coble-invariant-marking-monodromy.
- The four arithmetic group comparisons and reflected-label compatibility are @cor:four-groups-decided and @thm:reflected-pair-integral-gluing. The memberwise chamber condition is @thm:chamber-subscript-image.
- The classical and wider smooth @{term:def:period-map/period} @{term:def:codomain-of-a-map/images} are @lem:d2-degree-two-base, with the isomorphism-class Torelli theorem @thm:coble-degree-two-torelli.
- The full ten-node sextic parameter space has five irreducible components, with @{term:def:saturation/primitive} hulls and node-permutation stabilizers in @prop:ten-nodal-sextic-marked-glue. The irreducible-sextic component has invariant lattice $S_\Co$ and @{term:def:period-map/period} @{term:def:lattice/lattice} $T_\Co$; its map forgetting the plane presentation is @prop:coble-plane-model-comparison.

## Coble groups, cusps and chambers

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| Explicit generators and the finite short-reflection quotient of the stable positive Coble @{term:def:group/group} | @qst:gamma-co-generators, @qst:gamma-co-reflection-index. Determine the @{term:def:index} and quotient generators for this signature $(2,9)$ @{term:def:group/group}. | [research#876](https://github.com/dzackgarza/research/issues/876) |
| Geometric realization of arithmetic cusp data | @qst:coble-stable-limit-cusps and @prob:B31. The line, plane and flag orbits and the actual cusp-stabilizer @{term:def:codomain-of-a-map/images} are proved. Realize the specified limits and determine the maps that forget their decorations. | [research#789](https://github.com/dzackgarza/research/issues/789), [research#669](https://github.com/dzackgarza/research/issues/669) |
| Geometrically relevant walls | @prob:direct-semifan, @prob:restricted-semifan. Actual stable limits and their component classification are prerequisites for proving constancy and separation on the proposed regions. | [research#768](https://github.com/dzackgarza/research/issues/768), [research#740](https://github.com/dzackgarza/research/issues/740) |

The integral cusp correspondence ([research#658](https://github.com/dzackgarza/research/issues/658)) and completeness of the four arithmetic chambers ([research#781](https://github.com/dzackgarza/research/issues/781)) are established inputs. The Enriques level-two @{term:def:kernel-cokernel} has an effective finite generating family in @prop:enriques-level-two-generators ([research#782](https://github.com/dzackgarza/research/issues/782)). The stable parabolic @{term:def:codomain-of-a-map/image} is computed in @prop:stable-parabolic-image; long-root reflections need not lie in that @{term:def:codomain-of-a-map/image}.

## Stable limits and compactification

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| An unpolarized compactification with a geometric moduli interpretation | @qst:coble-unpolarized-compactification. A chosen polarization or plane presentation supplies a different moduli problem; construct and compare the forgetting map if it is used. | [research#671](https://github.com/dzackgarza/research/issues/671) |
| Integral-affine realization, surgery and @{term:def:endomorphism-monoid/involution} | @prob:affine-realization, @qst:equivariant_triangulation, @qst:ias-sterk-symmetry-realization, @qst:ias-model-correspondence. Specify the singularities, divisor, collisions, affine charts and compatible triangulation. | [research#785](https://github.com/dzackgarza/research/issues/785), [research#655](https://github.com/dzackgarza/research/issues/655) |
| Equivariant Kulikov models and dlt quotients | @prob:algebraic-extension, @prob:dlt-quotient, @qst:coble-dlt-models-pot-geometry. Construct the prescribed adapted equivariant model satisfying @prop:coble-global-dlt-fixed-root, with its nonempty fixed root, full Hurwitz boundary, normalized conductor, discrepancies and stable comparison. | [research#669](https://github.com/dzackgarza/research/issues/669) |
| Specialized root: scheme, cycle, purity and genus | @def:coble-root-specialization-objects, @prop:coble-root-specialization-scheme-facts, @qst:coble-stable-root-purity-and-genus. The flat K3 countermodel with generic smooth rational root and canonical central surface has a length-one embedded central point and pure curve of arithmetic genus one; it lacks the prescribed Coble action, marking and exact labels. Prove $T_0=0$ and the marking/@{term:def:codomain-of-a-map/image}/component comparisons in the prescribed Coble families. | [research#669](https://github.com/dzackgarza/research/issues/669) |
| The full ADE double-quotient classification | @qst:abcde-two-covers. Resolve fixed loci, logarithmic Hurwitz coefficients, branch components and descent; the explicit quadric counterexample only refutes the literal reduced-boundary formula. | [research#875](https://github.com/dzackgarza/research/issues/875) |
| Stable contraction and complete component classification | @prob:stable-proj, @prob:component-classification. Determine component pairs, conductor, branch data, gluing and realizability of every listed limit. | [research#669](https://github.com/dzackgarza/research/issues/669), [research#740](https://github.com/dzackgarza/research/issues/740) |
| Semifan constancy, separation and poset position | @prob:direct-semifan, @prob:restricted-semifan, @qst:semifan-poset-position. The normalized arithmetic restriction is proved; identify the regions of the direct stable-pair construction. | [research#768](https://github.com/dzackgarza/research/issues/768), [research#740](https://github.com/dzackgarza/research/issues/740), [research#679](https://github.com/dzackgarza/research/issues/679) |
| Autonomous KSBA construction and comparison with AEGS | @prob:autonomous-theorem, @prob:comparison-theorem, @qst:ksba_semitoroidal_comparison_residual. Use @thm:coble-semitoroidal-normalized-closure and @cor:coble-polarized-semitoroidal-closures as arithmetic inputs. Determine the actual family interpretation, full boundary and unnormalized comparison. | [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671) |
| Resolved and contracted degree-two KSBA closures | @qst:coble-resolved-contracted-ksba-comparison. The two traitwise models, a common weighted compactification and the normalized-graph @{term:def:base-scheme/fibre} criterion are proved (@thm:coble-two-pair-arcwise-models; @thm:coble-weighted-model-over-graph; @prop:coble-normalized-graph-fibre-criterion). The normalized graph projections have finite @{term:def:base-scheme/fibres} and are @{term:def:isomorphism-of-objects/isomorphisms} near matched endpoints whose contracted surface is normal and geometrically integral, with one $\frac14(1,1)$ singularity and Du Val singularities elsewhere (@prop:coble-quarter-ade-normalized-fibres). A geometrically integral normal klt contracted surface has Type I limiting monodromy; a geometrically integral normal Type II/III endpoint has a strictly lc point off the effective branch support (@prop:coble-normal-klt-contracted-typei). Determine the reduction and graph @{term:def:base-scheme/fibres}, exceptional loci, conductor and gluing, and whether either original closure maps to the other. Their log volumes are @prop:coble-two-pair-log-volumes. | [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671) |
| Decorated stable-pair separation at cusp five | @qst:cusp-five-stable-pairs, @qst:no_moduli_loss. Does common-cusp equivalence hold without restrictions ([research#760](https://github.com/dzackgarza/research/issues/760)), with the other data fixed ([research#759](https://github.com/dzackgarza/research/issues/759)), or under the additional constraints of the third variant? | [research#760](https://github.com/dzackgarza/research/issues/760), [research#759](https://github.com/dzackgarza/research/issues/759) |
| What monodromy determines about the dual complex | @qst:monodromy-recovery-dual-complex. | [research#740](https://github.com/dzackgarza/research/issues/740) |
| Comparison of mirror constructions | @qst:mirror-comparisons. Compare lattice-polarized K3, SYZ, toric, Landau–Ginzburg and categorical constructions on their common [domains]{.other-sense}, beginning with the specified toric examples. | [research#885](https://github.com/dzackgarza/research/issues/885) |
| Cellular attaching maps, stabilizers and affine structures | @qst:cellular-attaching-diagrams. Determine the attaching maps, stabilizers and affine charts for the specified cell incidences. | [research#882](https://github.com/dzackgarza/research/issues/882) |
| A @{term:def:hsd-period-domain/period} compactification for the genus-two specialization poset | @qst:genus-two-boundary-chamber. | [research#883](https://github.com/dzackgarza/research/issues/883) |
| The full $F_2$ rational-curve semifan and the higher-degree cases | @qst:recognizable-semifan and @rmk:missing-stable-limit. Determine the full $F_2$ semifan, including its regions off the unigonal hyperplanes, and the higher-degree cases. Recognizability alone does not imply the extra coarsening property (W); @lem:rcop-refinement-criterion is the $F_2$ counterexample, and @lem:generalized-unigonal-constraint retains the exceptional higher-degree cusp classes. | [research#679](https://github.com/dzackgarza/research/issues/679) |

## Higher-dimensional stable and period moduli

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| General nef/divisor models and complete higher-dimensional boundaries | [The question on general nef, divisor and stable models](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/2-part-moduli/4-chapter-cpt/400-ksba-functor.md#qst:general-nef-divisor-models) and [the explicit-boundary question](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/2-part-moduli/4-chapter-cpt/400-ksba-functor.md#qst:higher-dimensional-ksba-boundaries). The questions include arbitrary-dimensional extension data, exact, torsion and numerical canonical conditions, and complete, realizable boundary classifications for Calabi–Yau threefolds and higher Fano varieties. K3 divisor models and general stable reduction are established inputs. | [research#886](https://github.com/dzackgarza/research/issues/886) |
| Higher-dimensional @{term:def:hsd-period-domain/period} compactifications and stable models | [The higher-dimensional period-compactification question](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/2-part-moduli/4-chapter-cpt/400-ksba-functor.md#qst:higher-dimensional-period-compactifications). Specify the universal variation and actual monodromy, @{term:def:period-map/period} @{term:def:codomain-of-a-map/image}, realized limiting Hodge data and full boundary comparison maps/@{term:def:base-scheme/fibres}. | [research#887](https://github.com/dzackgarza/research/issues/887) |
| KSBA, K-stability and effective boundary constructions | [The KSBA and $K$-stability comparison question](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/2-part-moduli/4-chapter-cpt/400-ksba-functor.md#qst:ksba-k-stability-comparison). Define the different stability functors, prove their comparison/wall crossings and complete boundary behaviour, and give effective constructions on the asserted higher-dimensional classes. | [research#888](https://github.com/dzackgarza/research/issues/888) |

## Degree-two Enriques comparison

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| Global normality, branches and conductor before normalization | [The closure-normality question](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/500-descent-semitor.md#qst:enriques-nl-closure-normality). The interior three-structure and local conductor calculations are proved; determine the global Type II and Type III comparisons. | [research#869](https://github.com/dzackgarza/research/issues/869) |
| The strong family quotient and arbitrary-base-change comparison | [The classifying-family descent question](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/500-descent-semitor.md#qst:enriques-nl-classifying-descent). Construct the family comparison on the specified stack with its @{term:def:endomorphism-monoid/involution} and descent data, inducing the established coarse classifying @{term:def:cells/morphism}. | [research#710](https://github.com/dzackgarza/research/issues/710) |

The normalized semitoroidal comparison and projectivity are established.

## Other surface families

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| All multiple-boundary Coble components | @qst:coble-n-moduli-comparison, @qst:coble-n-boundary-classification. The question concerns every row, its arithmetic group and its full integral cusp incidence. | [research#675](https://github.com/dzackgarza/research/issues/675), [research#870](https://github.com/dzackgarza/research/issues/870) |
| Their polarizing divisors and explicit stable compactifications | @qst:coble-n-polarizing-divisor, @qst:coble-n-semifan-identification, @qst:coble-nonreflective-semifans. Determine recognizable polarizing divisors and the associated stable compactifications for each component. | [research#675](https://github.com/dzackgarza/research/issues/675) |
| Nodal Enriques @{term:def:period-map/periods}, cusps and KSBA limits | @qst:nodal-family-period-comparison, @qst:nodal-cusp-incidence, @qst:nodal-ksba-comparison. The @{term:def:lattice/lattice} embeddings and arithmetic comparisons are proved; the family comparison and geometric boundary remain open. | [research#873](https://github.com/dzackgarza/research/issues/873), [research#871](https://github.com/dzackgarza/research/issues/871) |
| Halphen index-two @{term:def:period-map/periods}, cusps and stable models | @qst:halphen-family-period-comparison, @qst:halphen-cusps-and-stable-models, @qst:halphen-multiple-fiber-divisor. | [research#874](https://github.com/dzackgarza/research/issues/874), [research#872](https://github.com/dzackgarza/research/issues/872) |
| The Dolgachev–Zhang classification and negative curves | @qst:coble-negative-curves-finite and the surrounding classification programme. The finite-automorphism finite-orbit theorem on the reduced-boundary K3-type [domain]{.other-sense} is an input to the classification of all Coble surfaces. | [research#677](https://github.com/dzackgarza/research/issues/677) |


## Literature investigations {#sec-literature-investigations}



| Primary work or subject | Mathematical question or entry point | Owner |
|:---|:---|:---|
| Six-line K3 and cubic-surface moduli [@MN26] | Compare the marked @{term:def:period-map/period-maps}, their inertia and the paired-line Enriques construction; determine which compactification comparisons actually follow. | [research#808](https://github.com/dzackgarza/research/issues/808) |
| Genus-four K-moduli [@ADL+26] | Understand the contraction @{term:def:base-scheme/fibres} and test-curve calculations, and what their @{term:def:period-map/period} targets forget. | [research#809](https://github.com/dzackgarza/research/issues/809) |
| K3 irrationality and Noether–Lefschetz loci [@BCCD26] | Investigate the polarized and unpolarized gonality loci and the exact hypotheses of the rank-three @{term:def:lattice/lattice} criterion. | [research#811](https://github.com/dzackgarza/research/issues/811) |
| Bubble compactifications [@Jia26] | Investigate equivariant index-one-cover smoothing and overlap conditions, and any applicable comparison with KSBA moduli. | [research#812](https://github.com/dzackgarza/research/issues/812) |
| K3 tails in Kunev moduli [@LSS26] | Investigate the boundary classification, branch singularities and gluing for the specified bidouble covers. | [research#813](https://github.com/dzackgarza/research/issues/813) |
| Cox rings of nef anticanonical rational surfaces [@AG24] | Resolve the stated discrepancy in the curve enumeration and understand its effect on the Cox-ring calculation and Halphen examples. | [research#814](https://github.com/dzackgarza/research/issues/814) |
| Paper2Lean [@BLYL26] | Investigate semantic faithfulness of the generated statements and the limits of the paper's compilation and audit evidence. | [research#817](https://github.com/dzackgarza/research/issues/817) |
| Pointless K3 surfaces [@AEKS26] | Investigate the finite-field existence theorem, the rootless-lattice sieve and the exact scope of its definite-lattice reductions. | [research#819](https://github.com/dzackgarza/research/issues/819) |
| Persson-surface moduli [@FNWZ26] | Compare the KSBA quotient, intermediate-cover @{term:def:period-map/periods} and residual labelling ambiguity, retaining their distinct moduli objects. | [research#823](https://github.com/dzackgarza/research/issues/823) |
| [High-Picard K3 Hodge classes](https://www.preprints.org/manuscript/202602.0462/v7) | Determine the exact Hodge-theoretic hypotheses and the special Coble-cover @{term:def:period-map/period} loci on which they apply. | [research#837](https://github.com/dzackgarza/research/issues/837) |
| [Definite-lattice partition backtracking](https://github.com/thofma/Hecke.jl/pull/2681) | Investigate completeness, integral generating sets, marked witnesses and canonical forms in the proposed Hecke implementation. | [research#861](https://github.com/dzackgarza/research/issues/861) |
| Lorentzian and Hermitian @{term:def:lattice/lattices} from graphs [@BM26] | Investigate the radical quotient, coefficient-ring hypotheses and functorial embeddings, distinguishing graph symmetries from full isometry @{term:def:group/groups}. | [research#862](https://github.com/dzackgarza/research/issues/862) |
| Marked Tyurin @{term:def:lattice/lattice} comparisons [@DJPT26] | Investigate exhaustive integral extension of isometries preserving embedded component sublattices and their coupling @{term:def:group/groups}. | [research#867](https://github.com/dzackgarza/research/issues/867) |
| Goncharov coalgebras and mixed Tate motives [@KRS26] | Compare the number-field theorem with the scissors-congruence and rank-filtration constructions, retaining the distinction between multiple and classical polylogarithms. | [research#868](https://github.com/dzackgarza/research/issues/868) |



## Questions with worked answers

For Scattone's odd-prime case, @qst:scattone-prime-boundary-curves asks for the multiplicities of $Y_1(1)$ and $Y_1(q)$ in the boundary. @prop:scattone-prime-boundary-count expresses each as a sum over plane orbits for the specified degree.

For a genus-one degeneration, @ex:genus-one-monodromy-powers answers @qst:genus-one-monodromy-types by expressing the integral monodromy in the generators $S$ and $T$ and computing the @{term:def:nilpotency-index} after base change.

For the specified smooth projective algebraic family, @cons:pf-from-jacobian and @cons:integral-monodromy-by-periods answer @qst:monodromy-from-family-equation: they construct the equation of a chosen de Rham class, give the full connection when that class is not cyclic, and recover $T=P(t_0)^{-1}P^{\ell}(t_0)$ from the @{term:def:period-map} in an integral cycle basis. An arbitrary solution basis gives only the complex conjugacy class; the integral cycle comparison is an explicit input. For $y^2=x^3-t$, @qst:symbolic-family-monodromy is answered by @ex:elliptic-monodromy-from-equation. In the Legendre family the rank-two equation and its logarithmic solution detect nontrivial unipotent monodromy (@ex:legendre-monodromy).

For a fixed projection of a curve, @qst:braid-monodromy-on-homology asks how the braid of the branch values acts on integral homology. The lift uses the permutation of the sheets (@cons:branch-braid-lift). A plane quartic has nontrivial monodromy even though all branch values stay fixed (@ex:fixed-branch-values-moving-sheets).

The change of ambient @{term:def:lattice/lattice} for a polarized @{term:def:enriques-surface} preserves the integral @{term:def:codomain-of-a-map/image} on the anti-invariant @{term:def:lattice/lattice} (@qst:enriques-polarization-ambient-lattice). The distinction between the augmentation @{term:def:codomain-of-a-map/image}, module coinvariants, and orthogonal coinvariants can be seen in a single sign action (@ex:coinvariant-sign-action).

Functoriality of a chosen colimit follows from its universal cocone (@qst:colimit-functor-model). The endpoint @{term:def:base-scheme/fibre} of an arrow category restricts the squares as well as their endpoints (@qst:arrow-fibre-fullness). Looping an object and looping the core at that object give different constructions (@qst:loops-derived-endomorphisms). The walking arrow and a one-object monoid distinguish tests for contractibility (@qst:detecting-contractibility). The square-zero extension in @qst:tangent-slice-first-order recovers the tangent vector at a specified point.


@sec-open-statements gives the literal stabilization functor, a monoidal perfect-line example with nonzero Witt class, and the algebraic discriminant boundary with its even [domain]{.other-sense} and odd quadratic-refinement obstruction. The stronger full stabilized-core assertion is disproved in @prop:stable-realization-of-hyperbolic-localization.

Parabolic enumeration, Galois invariance, and parabolic-count growth are treated in @prop:maximal-parabolic-complexity, @prop:galois-invariance-parabolics and @prop:parabolic-count-growth, with their fixed-dimension, admissible-conjugate and unbounded-rank quantifiers stated separately. Exact covolume and theta/mass questions remain above.

The plane-sextic recovery calculation is @rmk:sextic-moduli-maps. Both forms of the embedding $S_\En\hookrightarrow S_\Nod$ are settled in @sec-nodal-enriques-moduli-program (#685).
