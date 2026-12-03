---
unit: reference
status: open
tags:
  - open-problems
  - conjectures
  - register
---

# Open questions and conjectures {#sec-open-questions}

This register links the mathematical questions to their owning issues. Each cited block fixes the objects, hypotheses and result sought. A proved arithmetic comparison, a coarse period description and a comparison of family stacks are separate results. The [Coble goal table](#sec-coble-goals-and-dependencies) orders the prerequisites of the compactification problem; the independent programmes below retain their own objectives.

## Category theory

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| The unbounded higher family classifier | @qst:unbounded-higher-family-classifier. The full-slice obstruction is @prop:no-full-slice-cocartesian-classifier; the finite-dimensional strong-map theorem is @thm:strong-cocartesian-classifier. Construct the unbounded universe, decoding family and strong/lax comparisons. | [research#858](https://github.com/dzackgarza/research/issues/858) |
| Mapping, arrow and truncation constructions in the unbounded model | @qst:higher-arrow-and-truncation-model. A hom-core differs from groupoid completion by @prop:completion-is-not-mapping-core; local cell dimension differs from categorical truncation. | [research#843](https://github.com/dzackgarza/research/issues/843) |
| Canonical identification and its universe | @conj:equality-construction, @qst:canonical-equality-universe. The endpoint quotient retains inertia (@prop:equality-double-quotient-inertia); the fixed-base existence predicate is proved in @prop:slice-equivalence-predicate. The latter does not construct the intended canonical identification. | [research#878](https://github.com/dzackgarza/research/issues/878) |
| Stable stems beyond the first worked example | @qst:stable-stem-from-qs, with @ex:qs-zero-first-stem as an input. | [research#879](https://github.com/dzackgarza/research/issues/879) |
| Distributional Gram operators and algebra-valued kernels | @qst:gram-operator-kernel, with scalar multiplication in @ex:scalar-kernel-multiplication. | [research#880](https://github.com/dzackgarza/research/issues/880) |

## Calculus on schemes

| Remaining question | Exact source | Owner |
|:---|:---|:---|
| Generation of holomorphic modules by holomorphic sections | @qst:calculus-holomorphic-module-generation, on the stated complex scheme and category of modules. | [research#884](https://github.com/dzackgarza/research/issues/884) |

## Lattices, integral forms and reflection groups

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| Finite-order discriminant lifts and geometric finite actions | @qst:coble-exact-order-discriminant-lifts, @qst:coble-finite-automorphism-realization. These concern finite actions; they are independent of the proved integral cusp-orbit lifting. | [research#860](https://github.com/dzackgarza/research/issues/860) |
| Mixed free and torsion isotropic lines and flags | @qst:mixed-isotropic-lines, with the value module, primitivity and allowed maps specified there. | [research#881](https://github.com/dzackgarza/research/issues/881) |
| Square relations retaining embedded integral glue | @qst:lattice-scissors-squares. The rational and integral square models, full zeroth groups and loss of discriminant data are established in @thm:integral-lattice-squares-k0 and @ex:primitive-glue-discriminant-loss. | [research#850](https://github.com/dzackgarza/research/issues/850) |
| Integral higher Jordan comparison | @qst:jordan-higher-gw. The graded functor and the comparison away from the prime at each finite congruence level are @prop:canonical-jordan-graded-functor and @thm:jordan-finite-congruence-higher. The discrete full integral groups and their positive-degree contributions remain. | [research#850](https://github.com/dzackgarza/research/issues/850) |
| Higher adelic descent for the specified form spectrum | @qst:adelic-descent-nonunimodular-forms. Actual groupoid descent and the nonpositive spectral comparison over $\ZZ$ are @thm:adelic-form-groupoid-descent and @thm:adelic-form-spectral-pi0. Preserve general-number-ring injectivity and the positive-degree comparison. | [research#850](https://github.com/dzackgarza/research/issues/850) |
| Integral isotropic reduction for every specified group | @qst:isotropic-reduction-fibres. Proven Coble and Sterk reductions are inputs; the reusable public operations must retain arbitrary supported arithmetic subgroups, lines, planes and flags. | [research#667](https://github.com/dzackgarza/research/issues/667), [research#836](https://github.com/dzackgarza/research/issues/836) |
| The quartic reflection groups and primary-source comparison | @qst:scattone-quartic-reflection-comparison. Specify the actual cusp group and effective action in AEGS and compare them with Scattone’s asserted six-root completion; @lem:quartic-stable-reflections separates the stable and full reflection groups. The proved $(18,2,0)$ chamber is a distinct result. | [research#657](https://github.com/dzackgarza/research/issues/657) |
| Exact hyperbolic covolumes and their geometric interpretation | @qst:exact-covolume, @qst:cusp-volume-moduli-invariant. Distinguish a reflection chamber, a finite-index subgroup domain and an actual geometric invariant. | [research#660](https://github.com/dzackgarza/research/issues/660) |
| Indefinite theta coefficients, embedding classes and mass | @qst:regularized-theta, @qst:relative-embedding-class-number, @qst:embedding-orbits-arithmetic-subgroup, @qst:primitive-orbit-mass. Specify full local groups or the closures of the chosen arithmetic subgroup and retain stabilizer weights. | [research#660](https://github.com/dzackgarza/research/issues/660) |

The full orthogonal-sum and squares comparisons are independent research objectives. Their computed $\pi_0$ groups do not substitute for the remaining higher or enriched constructions.

## Coble definitions and comparison maps

The fixed family functors are the surface stack $\mathcal C$, branch-pair stack $\mathcal C^{\mathrm{br}}$, cover stack $\mathcal K$, relative degree-two variants $\mathcal C_2,\mathcal K_2$, ample-polarized variants $\mathcal C_d^{\mathrm{amp}}$, bare contracted surface stack $\mathcal V_2$ and resolution correspondence $\mathfrak{Res}_2$. Their definitions and maps are collected in the [goal table](#sec-coble-goals-and-dependencies). A line bundle, relative Picard class, numerical class, marking and plane presentation are specified additions to those objects.

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| Ample and quasi-polarized families; contraction and simultaneous resolution | @qst:coble-ample-quasipolarized-comparison, @qst:coble-relative-degree-two-polarization, @prob:cover-singular-equivalence. The branch-normalized Picard gerbe and the left-hand resolution comparison are proved; the remaining relative comparison with $\mathcal V_2$ must hold on the stated bases. | [research#797](https://github.com/dzackgarza/research/issues/797), [research#666](https://github.com/dzackgarza/research/issues/666) |
| Coverage by the projective presentation | proved on complex geometric points: the essential image (@thm:direct-projective-essential-image(1)), injectivity on isomorphism classes, the Klein-four inclusion, the presented locus with its covering-$g$ arrow sheaf over a base and its deck rigidification (@lem:direct-presented-quotient(2)--(4)), the comparison of that locus with the moduli of all double covers of $Y\times S$ carrying a $\tau$-lift remaining open, the second-involution data on a fixed object (@prop:second-involution-fibre) and the classical noncoverage (@cor:direct-classical-coverage-fails). Open: the family-level statement with the descent of the second involution and contraction and the induced 2-fibres, the full automorphism groups and sheaves, the automorphism sheaf of the geometric tuples of @thm:presented-universal-family (its presented-stack Isom sheaves, the identification of the covering-arrow stack with the presented quotient and the algebraicity of that quotient, and the representability by algebraic spaces of the descended total families are in @thm:presented-family-representability; the comparison of the covering arrows with the automorphism sheaf of the tuples remains open), the descent of its polarization to the Coble quotient and of the family to the intrinsic stacks over a general base, its 2-fibres, the full relative automorphism sheaf, the comparison with the moduli of all double covers of $Y\times S$ carrying a $\tau$-lift (@prob:B21), and a projective model for the periods on the excluded square-$(-4)$ walls. | [research#665](https://github.com/dzackgarza/research/issues/665) |
| Period functors and their geometric monodromy groups | @prob:period-diagram, @prob:group-identification. Compare the fixed source and target stacks, inertia, period image and universal representations; arithmetic stabilizer equalities are established inputs. | [research#663](https://github.com/dzackgarza/research/issues/663), [research#665](https://github.com/dzackgarza/research/issues/665), [research#666](https://github.com/dzackgarza/research/issues/666) |
| The central sign for the particular effective plane parameter base | @qst:gamma-co-sign-is-realised. Its base retains the specified resultant square root; the universal cover stack and the nonzero-equation parameter space have separately proved monodromy images. | [research#663](https://github.com/dzackgarza/research/issues/663) |
| Fixed branch incidence and exceptional curves of a plane model | @qst:fixed-incidence-branch-singularities, @qst:quadric-sextic-exceptional-curves. | [research#675](https://github.com/dzackgarza/research/issues/675) |
| A distinguished elliptic fibration and the stable-limit geometry | @qst:distinguished-elliptic-fibration. Retain the geometric interpretation beyond the integral arithmetic classification. | [research#789](https://github.com/dzackgarza/research/issues/789) |
| Actual Coble–Mukai geometric representations | @qst:coble-mukai-naturality. The abstract $E_{10}$ lattice, boundary isotropic subgroup, labelled and setwise Picard extension groups, invariant K3 lattice and compatible finite groups are proved. Determine actual automorphism and transport images on the same labelled, unlabelled or polarized family stack and compare their kernels. The unpolarized inertia counterexample has its stated domain. | [research#673](https://github.com/dzackgarza/research/issues/673) |

The established foundations are:

- The global relative branch locus is @thm:coble-relative-branch-fitting-locus: for $f:S\to B$ in the fibrewise functor it is cut out by $\operatorname{Fitt}_2(R^1f_*\omega_f^{-2})$, compatibly with arbitrary base change. This solves @qst:coble-relative-branch-locus. The intrinsic and fibrewise functors agree on reduced bases and differ on the explicit transverse dual-number deformation; the smooth codimension-three germ is @prop:coble-one-boundary-deformation-germ.

- $\mathcal C\simeq\mathcal C^{\mathrm{br}}$ (@prop:coble-relative-branch-equivalence), while $\mathcal K$ maps to them by a $\mu_2$-gerbe (@prop:coble-cover-root-gerbe). The complex algebraic models and their exact diagonal properties are @rmk:coble-moduli-functor-five-clauses. The integral anti-invariant VHS does not descend across deck rigidification (@prop:coble-cover-vhs-rigidification).
- The universal monodromy is @thm:gamma-co-is-the-stack-monodromy. The stable positive group belongs to the separately marked problem of @cor:coble-invariant-marking-monodromy. Neither theorem identifies an arbitrary chosen parameter space with that universal stack.
- The four arithmetic group comparisons and reflected-label compatibility are @cor:four-groups-decided and @thm:reflected-pair-integral-gluing. The memberwise chamber condition is @thm:chamber-subscript-image.
- The classical and wider smooth period images are @lem:d2-degree-two-base, with the stated isomorphism-class Torelli theorem @thm:coble-degree-two-torelli. A coarse period theorem does not assert equivalence with an arithmetic quotient stack.
- The full ten-node sextic parameter space has several irreducible components. Its irreducible-sextic component, its K3 lattice and its map forgetting the plane presentation must be kept distinct from the other components and from intrinsic surface moduli.

## Coble groups, cusps and chambers

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| Explicit generators and the finite short-reflection quotient of the stable positive Coble group | @qst:gamma-co-generators, @qst:gamma-co-reflection-index. The finite-index theorem does not give the index or quotient generators. This is a signature $(2,9)$ group, distinct from an Enriques cusp's hyperbolic level-two kernel. | [research#876](https://github.com/dzackgarza/research/issues/876) |
| Geometric realization of arithmetic cusp data | @qst:coble-stable-limit-cusps and @prob:B31. The line, plane and flag orbits and the actual cusp-stabilizer images are proved. Realize the specified limits and retain their decorations; a marked arithmetic cusp count is not automatically an unpolarized surface count. | [research#789](https://github.com/dzackgarza/research/issues/789), [research#669](https://github.com/dzackgarza/research/issues/669) |
| Geometrically relevant walls | @prob:direct-semifan, @prob:restricted-semifan. Actual stable limits and their component classification are prerequisites for proving constancy and separation on the proposed regions. | [research#768](https://github.com/dzackgarza/research/issues/768), [research#740](https://github.com/dzackgarza/research/issues/740) |

The integral cusp correspondence ([research#658](https://github.com/dzackgarza/research/issues/658)) and completeness of the four arithmetic chambers ([research#781](https://github.com/dzackgarza/research/issues/781)) are established inputs. The Enriques level-two kernel has an effective finite generating family in @qst:enriques-level-two-generators ([research#782](https://github.com/dzackgarza/research/issues/782)). The stable parabolic image is computed in @prop:stable-parabolic-image; long-root reflections need not lie in that image. These are not pending geometric realization statements.

## Stable limits and compactification

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| An unpolarized compactification with a geometric moduli interpretation | @qst:coble-unpolarized-compactification. A chosen polarization or plane presentation supplies a different moduli problem; construct and compare the forgetting map if it is used. | [research#671](https://github.com/dzackgarza/research/issues/671) |
| Integral-affine realization, surgery and involution | @prob:affine-realization, @qst:equivariant_triangulation, @qst:ias-sterk-symmetry-realization, @qst:ias-model-correspondence. Specify the singularities, divisor, collisions, affine charts and compatible triangulation. | [research#785](https://github.com/dzackgarza/research/issues/785), [research#655](https://github.com/dzackgarza/research/issues/655) |
| Equivariant Kulikov models and dlt quotients | @prob:algebraic-extension, @prob:dlt-quotient, @qst:coble-dlt-models-pot-geometry, @qst:coble-global-dlt-realization. The literal assertion with empty divisorial fixed locus is refuted by AEGS Example 4.16. Nonempty fixed root forces the no-identification condition (A) and supplies global dlt through the established quotient proof. Construct the actual adapted equivariant model and its full Hurwitz boundary, normalized conductor, discrepancies and stable comparison. | [research#669](https://github.com/dzackgarza/research/issues/669) |
| Specialized root: scheme, cycle, purity and genus | @def:coble-root-specialization-objects, @prop:coble-root-specialization-scheme-facts, @qst:coble-stable-root-purity-and-genus. A flat K3 countermodel with generic smooth rational root and canonical central surface has a length-one embedded central point and pure curve of arithmetic genus one. Thus flatness, positivity and canonical central K3 do not prove purity, but that model lacks the prescribed Coble action, marking and exact labels. Prove $T_0=0$ and the marking/image/component comparisons in the actual prescribed families. | [research#669](https://github.com/dzackgarza/research/issues/669) |
| The full ADE double-quotient classification | @qst:abcde-two-covers. Resolve fixed loci, logarithmic Hurwitz coefficients, branch components and descent; the explicit quadric counterexample only refutes the literal reduced-boundary formula. | [research#875](https://github.com/dzackgarza/research/issues/875) |
| Stable contraction and complete component classification | @prob:stable-proj, @prob:component-classification. Determine component pairs, conductor, branch data, gluing and realizability of every listed limit. | [research#669](https://github.com/dzackgarza/research/issues/669), [research#740](https://github.com/dzackgarza/research/issues/740) |
| Semifan constancy, separation and poset position | @prob:direct-semifan, @prob:restricted-semifan, @qst:semifan-poset-position. The normalized arithmetic restriction is proved; identify the regions of the direct stable-pair construction. | [research#768](https://github.com/dzackgarza/research/issues/768), [research#740](https://github.com/dzackgarza/research/issues/740), [research#679](https://github.com/dzackgarza/research/issues/679) |
| Autonomous KSBA construction and comparison with AEGS | @prob:autonomous-theorem, @prob:comparison-theorem, @prob:ksba_semitoroidal_comparison_residual. Use @thm:coble-semitoroidal-normalized-closure and @cor:coble-polarized-semitoroidal-closures as arithmetic inputs. Determine the actual family interpretation, full boundary and unnormalized comparison. | [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671) |
| Resolved and contracted degree-two KSBA closures | @qst:coble-resolved-contracted-ksba-comparison. The two traitwise models, a common weighted compactification and the normalized-graph fibre criterion are proved (@thm:coble-two-pair-arcwise-models; @thm:coble-weighted-model-over-graph; @prop:coble-normalized-graph-fibre-criterion). The extra-node and quarter-ADE local graph comparisons are finite and, on the quarter-ADE locus, give a common open isomorphism (@prop:coble-quarter-ade-normalized-fibres). An underlying geometrically integral normal klt contracted surface instead has Type I limiting monodromy, so a genuine normal Type II/III endpoint must be strictly lc somewhere off the effective branch support (@prop:coble-normal-klt-contracted-typei). These do not construct those endpoints. Determine the actual reduction and graph fibres, exceptional loci, conductor and gluing, and whether either original closure maps to the other. Their log volumes are @prop:coble-two-pair-log-volumes. | [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671) |
| Decorated stable-pair separation at cusp five | @qst:cusp-five-stable-pairs, @conj:no_moduli_loss. Preserve [research#760](https://github.com/dzackgarza/research/issues/760)'s unrestricted common-cusp equivalence, [research#759](https://github.com/dzackgarza/research/issues/759)'s comparison with the other data fixed, and the constrained variant separately. The arithmetic orbits and common restricted cone do not prove any of these geometric equivalences. | [research#760](https://github.com/dzackgarza/research/issues/760), [research#759](https://github.com/dzackgarza/research/issues/759) |
| What monodromy determines about the dual complex | @qst:monodromy-recovery-dual-complex. | [research#740](https://github.com/dzackgarza/research/issues/740) |
| Comparison of mirror constructions | @qst:mirror-comparisons. Compare lattice-polarized K3, SYZ, toric, Landau–Ginzburg and categorical constructions on their actual common domains, beginning with the specified toric examples. The concrete Coble affine construction remains a distinct question. | [research#885](https://github.com/dzackgarza/research/issues/885) |
| Cellular attaching maps, stabilizers and affine structures | @qst:cellular-attaching-diagrams. Face incidence alone omits attaching and affine-chart maps. | [research#882](https://github.com/dzackgarza/research/issues/882) |
| A period compactification for the genus-two specialization poset | @qst:genus-two-boundary-chamber. | [research#883](https://github.com/dzackgarza/research/issues/883) |
| The full $F_2$ rational-curve semifan and the higher-degree cases | @qst:recognizable-semifan and @rmk:missing-stable-limit. Determine the full $F_2$ semifan, including its regions off the unigonal hyperplanes, and the higher-degree cases. Recognizability alone does not imply the extra coarsening property (W); @lem:rcop-refinement-criterion is the $F_2$ counterexample, and @lem:generalized-unigonal-constraint retains the exceptional higher-degree cusp classes. | [research#679](https://github.com/dzackgarza/research/issues/679) |

## Higher-dimensional stable and period moduli

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| General nef/divisor models and complete higher-dimensional boundaries | @qst:general-nef-divisor-models and @qst:higher-dimensional-ksba-boundaries. Preserve arbitrary-dimensional extension data, exact versus torsion/numerical canonical conditions, full Calabi–Yau threefold and higher Fano boundary classifications, realization and completeness. K3 divisor models and general stable reduction are established inputs. | [research#886](https://github.com/dzackgarza/research/issues/886) |
| Higher-dimensional period compactifications and stable models | @qst:higher-dimensional-period-compactifications. Specify the universal variation and actual monodromy, period image, realized limiting Hodge data and full boundary comparison maps/fibres. | [research#887](https://github.com/dzackgarza/research/issues/887) |
| KSBA, K-stability and effective boundary constructions | @qst:ksba-k-stability-comparison. Define the different stability functors, prove their comparison/wall crossings and complete boundary behaviour, and give effective constructions on the asserted higher-dimensional classes. | [research#888](https://github.com/dzackgarza/research/issues/888) |

## Degree-two Enriques comparison

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| Global normality, branches and conductor before normalization | [The closure-normality question](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/500-descent-semitor.md#qst:enriques-nl-closure-normality). The interior three-structure and local conductor calculations are proved; determine the global Type II and Type III comparisons. | [research#869](https://github.com/dzackgarza/research/issues/869) |
| The strong family quotient and arbitrary-base-change comparison | [The classifying-family descent question](https://github.com/dzackgarza/research/blob/main/writing/dissertation/sections/3-part-main-theorem/6-chapter/500-descent-semitor.md#qst:enriques-nl-classifying-descent). The established coarse classifying morphism does not assert a tautological family on its coarse space. Retain the actual stack, involution and descent data. | [research#710](https://github.com/dzackgarza/research/issues/710) |

The normalized semitoroidal comparison and projectivity are established. Neither the family question nor the direct Coble stable-pair comparison is proved by those coarse theorems.

## Other surface families

| Remaining question | Exact source and established input | Owner |
|:---|:---|:---|
| All multiple-boundary Coble components | @qst:coble-n-moduli-comparison, @qst:coble-n-boundary-classification. Preserve all rows, their exact arithmetic groups and full integral cusp incidence. | [research#675](https://github.com/dzackgarza/research/issues/675), [research#870](https://github.com/dzackgarza/research/issues/870) |
| Their polarizing divisors and explicit stable compactifications | @qst:coble-n-polarizing-divisor, @qst:coble-n-semifan-identification, @qst:coble-nonreflective-semifans. The fixed-divisor ampleness obstruction does not refute recognizability or settle the compactification programme. | [research#675](https://github.com/dzackgarza/research/issues/675) |
| Nodal Enriques periods, cusps and KSBA limits | @qst:nodal-family-period-comparison, @qst:nodal-cusp-incidence, @qst:nodal-ksba-comparison. The lattice embeddings and arithmetic input are proved; retain the full family and geometric boundary target. | [research#873](https://github.com/dzackgarza/research/issues/873), [research#871](https://github.com/dzackgarza/research/issues/871) |
| Halphen index-two periods, cusps and stable models | @qst:halphen-family-period-comparison, @qst:halphen-cusps-and-stable-models, @qst:halphen-multiple-fiber-divisor. | [research#874](https://github.com/dzackgarza/research/issues/874), [research#872](https://github.com/dzackgarza/research/issues/872) |
| The Dolgachev–Zhang classification and negative curves | @qst:coble-negative-curves-finite and the surrounding classification programme. The finite-automorphism finite-orbit theorem applies on its stated reduced-boundary K3-type domain; it does not classify every Coble surface. | [research#677](https://github.com/dzackgarza/research/issues/677) |


## Literature investigations {#sec-literature-investigations}

These are open investigations of the specified primary works. The questions below identify their mathematical motivation; they do not turn optional leads into an exhaustive completion checklist. Each owner retains its full original investigation, the precise source statements and the distinction between an established result and a possible application. A proposed connection becomes a prerequisite of another theorem only after that use is stated and its hypotheses established.

| Primary work or subject | Mathematical question or entry point | Owner |
|:---|:---|:---|
| [Six-line K3 and cubic-surface moduli](https://arxiv.org/abs/2611.26001) | Compare the marked period maps, their inertia and the paired-line Enriques construction; determine which compactification comparisons actually follow. | [research#808](https://github.com/dzackgarza/research/issues/808) |
| [Genus-four K-moduli](https://arxiv.org/abs/2611.10415) | Understand the contraction fibres and test-curve calculations, and what their period targets forget. | [research#809](https://github.com/dzackgarza/research/issues/809) |
| [K3 irrationality and Noether–Lefschetz loci](https://arxiv.org/abs/2611.14294) | Investigate the polarized and unpolarized gonality loci and the exact hypotheses of the rank-three lattice criterion. | [research#811](https://github.com/dzackgarza/research/issues/811) |
| [Bubble compactifications](https://arxiv.org/abs/2611.04154) | Investigate equivariant index-one-cover smoothing and overlap conditions, and any applicable comparison with KSBA moduli. | [research#812](https://github.com/dzackgarza/research/issues/812) |
| [K3 tails in Kunev moduli](https://arxiv.org/abs/2611.17149) | Investigate the boundary classification, branch singularities and gluing for the specified bidouble covers. | [research#813](https://github.com/dzackgarza/research/issues/813) |
| [Cox rings of nef anticanonical rational surfaces](https://arxiv.org/abs/2403.09945) | Resolve the stated discrepancy in the curve enumeration and understand its effect on the Cox-ring calculation and Halphen examples. | [research#814](https://github.com/dzackgarza/research/issues/814) |
| [Paper2Lean](https://arxiv.org/abs/2611.26272) | Investigate semantic faithfulness of the generated statements and the limits of the paper's compilation and audit evidence. | [research#817](https://github.com/dzackgarza/research/issues/817) |
| [Pointless K3 surfaces](https://arxiv.org/abs/2611.08356) | Investigate the finite-field existence theorem, the rootless-lattice sieve and the exact scope of its definite-lattice reductions. | [research#819](https://github.com/dzackgarza/research/issues/819) |
| [Persson-surface moduli](https://arxiv.org/abs/2605.17223) | Compare the KSBA quotient, intermediate-cover periods and residual labelling ambiguity, retaining their distinct moduli objects. | [research#823](https://github.com/dzackgarza/research/issues/823) |
| [High-Picard K3 Hodge classes](https://www.preprints.org/manuscript/202602.0462/v7) | Determine the exact Hodge-theoretic hypotheses and the special Coble-cover period loci on which they apply. | [research#837](https://github.com/dzackgarza/research/issues/837) |
| [Definite-lattice partition backtracking](https://github.com/thofma/Hecke.jl/pull/2681) | Investigate completeness, integral generating sets, marked witnesses and canonical forms in the proposed Hecke implementation. | [research#861](https://github.com/dzackgarza/research/issues/861) |
| [Lorentzian and Hermitian lattices from graphs](https://arxiv.org/abs/2611.35602) | Investigate the radical quotient, coefficient-ring hypotheses and functorial embeddings, distinguishing graph symmetries from full isometry groups. | [research#862](https://github.com/dzackgarza/research/issues/862) |
| [Marked Tyurin lattice comparisons](https://arxiv.org/abs/2611.41585) | Investigate exhaustive integral extension of isometries preserving embedded component sublattices and their coupling groups. | [research#867](https://github.com/dzackgarza/research/issues/867) |
| [Goncharov coalgebras and mixed Tate motives](https://arxiv.org/abs/2608.26392) | Compare the number-field theorem with the scissors-congruence and rank-filtration constructions, retaining the distinction between multiple and classical polylogarithms. | [research#868](https://github.com/dzackgarza/research/issues/868) |

These investigations retain their independent purposes. In particular, the arithmetic lifting, comparison-of-markings and gluing techniques are candidates for application; citing a related lattice or surface does not supply a comparison theorem for Coble moduli.

## Questions with worked answers

For Scattone's odd-prime case, @qst:scattone-prime-boundary-curves asks for the multiplicities of $Y_1(1)$ and $Y_1(q)$ in the boundary. @prop:scattone-prime-boundary-count expresses each as a sum over plane orbits for the specified degree.

For a genus-one degeneration, @ex:genus-one-monodromy-powers answers @qst:genus-one-monodromy-types by expressing the integral monodromy in the generators $S$ and $T$ and computing the nilpotency index after base change.

For the specified smooth projective algebraic family, @cons:pf-from-jacobian and @cons:integral-monodromy-by-periods answer @qst:monodromy-from-family-equation: they construct the equation of a chosen de Rham class, give the full connection when that class is not cyclic, and recover $T=P(t_0)^{-1}P^{\ell}(t_0)$ from the period matrix in an integral cycle basis. An arbitrary solution basis gives only the complex conjugacy class; the integral cycle comparison is an explicit input. For $y^2=x^3-t$, @qst:symbolic-family-monodromy is answered by @ex:elliptic-monodromy-from-equation. In the Legendre family the rank-two equation and its logarithmic solution detect nontrivial unipotent monodromy (@ex:legendre-monodromy).

For a fixed projection of a curve, @qst:braid-monodromy-on-homology asks how the braid of the branch values acts on integral homology. The lift uses the permutation of the sheets (@cons:branch-braid-lift). A plane quartic has nontrivial monodromy even though all branch values stay fixed (@ex:fixed-branch-values-moving-sheets).

The change of ambient lattice for a polarized Enriques surface preserves the integral image on the anti-invariant lattice (@qst:enriques-polarization-ambient-lattice). The distinction between the augmentation image, module coinvariants, and orthogonal coinvariants can be seen in a single sign action (@ex:coinvariant-sign-action).

Functoriality of a chosen colimit follows from its universal cocone (@qst:colimit-functor-model). The endpoint fibre of an arrow category restricts the squares as well as their endpoints (@qst:arrow-fibre-fullness). Looping an object and looping the core at that object give different constructions (@qst:loops-derived-endomorphisms). The walking arrow and a one-object monoid distinguish tests for contractibility (@qst:detecting-contractibility). The square-zero extension in @qst:tangent-slice-first-order recovers the tangent vector at a specified point.


The original three requests in #682 have worked answers in @sec-open-statements: the literal stabilization functor, a monoidal perfect-line example with nonzero Witt class, and the algebraic discriminant boundary with its even domain and odd quadratic-refinement obstruction. The stronger full stabilized-core assertion is disproved in @qst:stable-realization-of-hyperbolic-localization.

The first three Coxeter-diagram questions in #660 are answered in @qst:maximal-parabolic-complexity, @conj:galois-invariance-parabolics and @qst:parabolic-count-growth, with their fixed-dimension, admissible-conjugate and unbounded-rank quantifiers stated separately. Exact covolume and theta/mass questions remain above.

The plane-sextic recovery calculation is recorded in @qst:sextic-moduli-maps. Both forms of the embedding $S_\En\hookrightarrow S_\Nod$ are settled in @sec-nodal-enriques-moduli-program (#685). Neither calculation supplies the remaining surface-family compactification comparisons.
