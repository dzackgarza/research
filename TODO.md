# Preamble TODO

## Execution priorities

Priority one is `effective-categorical-constructions` in M1. Select it before other ready work.
Its missing prerequisites are repaired at their mathematical owners before extending a consumer.
This priority precedes the remaining selection preferences below.

Make the existing preamble reliable for daily mathematics, stabilize its construction language, and prove the frozen API before expanding its required capabilities.
Complete shared mathematical dependencies before extending their consumers.
Within a milestone, geometry has priority over independent arithmetic applications; an arithmetic computation moves earlier only when a named geometric construction needs its result.

First select a ready node from [Immediate priority repairs](#immediate-priority-repairs).
Any actual unfinished prerequisite discovered for those repairs receives the same priority and an explicit Needs edge.
Once that frontier is delivered, select from the earliest unfinished milestone.
Within its ready frontier, fix wrong mathematical answers first, then shared architectural causes, then the remaining owner repairs and exercises.
Preserve the placement and extensibility contract while doing so.
Later capability growth consumes the accepted architecture through explicit gate edges below.
Priority orders ready nodes; it is never an edge.
Milestone acceptance is an actual required output and therefore has a node and dependency edges.

This is an executable work list, not a record of past work.
Remove an item when its stated work is delivered; retain only its unfinished obligations if delivery is partial.
Completion evidence belongs in the implementation commit and its mathematical specimens.
Do not append completed rows, release histories, audit transcripts, or an overall-progress table.

The requirements below specify new deltas from existing constructions.
A source path identifies where to extend or repair, not an instruction to recreate that subsystem.
Inspect the live constructor and its consumers before editing.
Uncertainty explicitly assigned to a source review is not a claim of a runtime failure.
The pending acceptance sessions cover the entire required implementation, including banked proof for constructions no longer listed as source work.
M1 proves the selected daily core, M3 proves the frozen existing API, and M4 proves the required additions.

Follow [CONTRIBUTING.md](CONTRIBUTING.md), especially `DEV-50` through `DEV-68`. Begin new additions with its [mathematical dependency trace](CONTRIBUTING.md#mathematical-dependency-tracing), before selecting an implementation.
Record observed missing foundations and papercuts in [COMPLAINTS.md](COMPLAINTS.md), including independent discoveries.
That file owns the observed need and evidence; this queue owns the selected remaining repair and its acceptance.
Link them instead of copying status.
The [design philosophy](CONTRIBUTING.md#preamble-design-philosophy) and [architecture specification](CONTRIBUTING.md#preamble-architecture-specification) govern how every item is implemented, including already-existing dependencies.
The intended result is one recursively owned mathematical language composed from shared constructions and maintained computations, not a larger local CAS. Read the generated `docs/preamble-megadoc.md` before preamble implementation under the governing `AGENTS.md` prerequisites.
Under DEV-58, only M1 source closure precedes the execution phase.
The daily-core session starts that phase; M2 audits, M3 full acceptance and M4 additions then retain execution of affected proof.

### Select from the live dependency graph

The queue is the scheduling surface.
Completed prerequisite rows and their edge references are removed together, so the ready frontier is precisely the rows with `Needs: none`. Recompute the ready frontier from the current rows before selecting work; do not preserve dated frontier counts or a private list of what was ready in an earlier turn:

```sh
rg -n '^- \[ \] \*\*`[a-z0-9-]+`\*\*\. \*\*Needs:\*\* none\.$' TODO.md
```

Take the ready frontier in dependency order and carry each selected node through delivery before moving on.
A node that closes unblocks its dependents; a node that merely grows does not.
This repository has one worker, so selection has no claim or reservation layer.

## Immediate priority repairs

Repair these existing research computations and dispatch contracts before selecting independent milestone work.
The [boundary assignments](../gitclones/sage-indefinite-port/references/port-design.md#implementation-assignments) and `AGENTS.md`, *Concrete boundary with sage-indefinite-port*, govern the split.
The older issue-401 closure does not establish these currently missing computations.
Preserve the existing lift-torsor implementations; no specialized indefinite algorithm is assigned to research here.
Priority changes selection, not mathematical dependency or the current `DEV-58` execution phase.

- [x] **`bounded-rational-group-integral-structures`**. **Needs:** none.
  **Owner and delta:** `categories/rational_integral_stabilizers.py:IntegralStructureAction`. Given an owned rational isometry group G with supplied generators, i: L -> Res(V), and a justified finite stable containing module bound, compute the invariant module, induced finite residue action, lattice stabilizer generators, equivalence witnesses and right/double cosets.
  Retain the group, lattice inclusions, quotient action and word/preimage maps.
  The port supplies its algorithm-specific group and bound argument; research computes this independent module/action primitive.
  **Cited violation and evidence:** `AGENTS.md`, *Concrete boundary with sage-indefinite-port*, assigns research “invariant-module closure under a justified stable bound and the resulting residue action”.
  The deleted port callback has been removed, but the inspected supplied-data path still does not discharge this contract: `_FiniteIntegralRepresentation.finite_stabilizer()` constructs a subgroup of `rho(G)` and passes it to `rho.preimage_subgroup`, whose constructor requires a subgroup of the literal `rho.codomain()`. Its next call replaces the preimage by an independently generated subgroup, losing the defining map.
  `transporter()` catches both `ValueError` and `TypeError` from intermediate-image construction and reports `None`; this contradicts `DEV-52`'s exact-decision requirement when a computation is unavailable.
  The constructor `with_stable_containing_bound` eagerly checks stability, contrary to `OWN-22`: “Checking that a map preserves structure, is equivariant ... is never eager.”
  These are source-derived failures, not executed specimens.
  **Policy search and bounded supplier delta:** `OWN-08`, `OWN-11`, `OWN-14`, `OWN-22`, `CAT-01`, `DEV-52`, `DEV-67`, `DEV-68`, `ENG-02` and the concrete boundary were checked.
  None permits a false absence answer, mismatched preimage endpoints, or discarding the retained general construction.
  Reuse `OrbitSpanConstructions`, exact module factorization/cokernels, finite G-sets, `finite_image_lifts` and the preimage owner's Schreier generators.
  `OWN-14` requires “composition with an actual instance” of the general construction: the new raw coset-tuple carriers duplicate `LeftCosetGSets` and the orbit quotient.
  Repair that existing supplier's missing finite pointed-action realization and its finite-category join together with this consumer; retain G/G_L, the orbit map, representative section and the H-action quotient for double cosets.
  Preserve the public coset convention and existing finite computations.
  The supplied scalar restriction must remain the actual map of `Res(V)`. No indefinite algorithm or additional prerequisite node is needed.
  **Reached finite-action evidence:** the finite G-set constructor currently converts a supplied exact action into a generator table.
  Evaluating the resulting `GroupMorphism` requests GAP word preimages in its source group, and `rho.image()` likewise requests the source GAP model.
  A generated rational isometry group need not supply that model; its actual elementwise action and selected free-group augmentation already supply the required finite computation.
  Repair this existing action supplier to retain the exact callable morphism, compute the finite permutation image from the supplied generators, and keep free words through the augmentation for source witnesses.
  Compose subgroup inclusions with their actual intermediate endpoints.
  The selected quotient presentation retains M's generator labels, so its existing projection-based quotient automorphism route needs no label repair.
  **Reached map-composition supplier:** the actual word section X -> F followed by its augmentation F -> G, and the generator map into the retained preimage, reach `OwnedSetMorphism._composition`. It replaces those arrows with a lambda whose evaluation re-admits the final point into a generated/predicate subgroup.
  For a known composite word in an infinite generated matrix group this asks a new undecided membership question, despite the augmentation's admitted range.
  `OWN-09` requires the framework's composition and `OWN-14` its actual defining maps; neither permits a consumer membership flag or a second section implementation.
  Preserve the two actual factors at the existing set-map composition owner and delegate their evaluations, leaving ordinary set ingress unchanged.
  Sage's `FormalCompositeMap` was also checked; its Element-typed inner call does not supply this owner's arbitrary-point Python protocol.
  `FiniteGSets` also needs to evaluate its actual permutation morphism at `action_of`: inherited `GObjects.action_of` rechecks membership in G and loses the same supplied word premise.
  Repair this at the finite-action owner once, for its coset, transporter and restricted double-coset consumers.
  Deliver these bounded shared repairs with the Schreier and coset consumers in the same node.
  **Reached quotient-projection supplier:** the retained section c -> pi(w_c) reaches `C.projection()` through the regular G-set on the actual group G. Its underlying set arrow calls `_GSetOnPoints._element_constructor_`, asking membership in G again before applying the coset map.
  For a supplied composite word represented in G's ambient group, this loses the same defining source premise, so the section/projection triangle is not supplied.
  `OWN-14`'s actual-map requirement and `OWN-05`'s protected owner contract require one admitted-source normalization supplier at Sets, specialized by the actual group-carrier G-set through the existing group-map normalizer.
  Search found no existing set-source hook or separate orbit-map supplier.
  `OwnedParent` explicitly distinguishes chain-built objects from native/adopted Sage parents; use that existing representation boundary and Sets placement for dispatch, retaining ordinary native ingress.
  Fresh set membership and construction remain strict.
  This bounded repair serves the quotient map, not a new group-membership algorithm.
  **Normalizer protocol:** `refine.RealizationHook` requires a value hook's default to be “None, which states that no value was supplied and leaves the public operation to its own cases”.
  The first source delivery instead placed ordinary conversion in that default.
  The owner must keep an absent specialized answer as None and perform ordinary source conversion in the set arrow's caller; a group-carrier realization supplies only its actual group normalization.
  This is the same bounded projection obligation, with no new membership decision or prerequisite.
  **Acceptance:** on the formed rational plane with Gram diag(4,1), let L have its standard integral basis and G be generated by e1 -> 2e2, e2 -> e1/2. The stable module M=(1/2)ZZ e1 + ZZ e2 contains L and satisfies 2M subset L. Compute trivial G_L, two right cosets, a witness carrying L to its distinct involution image, and one double coset for H=G. Distinguish 3L, which has no witness.
  On U, the group generated by diag(2,1/2) has no bounded invariant containing lattice: preserve that obstruction rather than manufacture a finite action.
  Close every affected generator, witness and coset route; retain required execution under T. **Source closure:** the least invariant module retains the given scalar map and actual orbit-span construction; the finite action retains the free augmentation and its word lifts; the effective stabilizer remains the literal preimage with a selected generating map into it.
  The existing pointed coset owner retains the finite orbit, subgroup, section and actual projection, and the H-orbit quotient retains that same coset object.
  Exact intermediate containment excludes 3L before orbit comparison.
  The source-word projection triangle uses the shared set-arrow normalizer and existing group carrier, with native ingress and fresh membership unchanged.
  All twelve mathematical closure groups below T are retained unexecuted, including the proper nontrivial H specimen, finite-source and zero-quotient cases, and the unbounded hyperbolic obstruction.
  The complete reached-supplier audit is in the delivery commit; no new prerequisite or external acceptance gate is introduced.

- [x] **`pointwise-perpendicular-kernel`**. **Needs:** none.
  **Owner and delta:** `categories/lattices.py:IsotropicReductions.ParentMethods.pointwise_perpendicular_kernel`. For I -> L, compute ker(r) of r: Stab_O(L)(I) -> Aut(I-perp), using the independently derived formed-module equations and complete integral solution module under their hypotheses.
  Supply the owned kernel group and effective generators.
  Distinguish it from the kernel of the joint action on I and I-perp/I. **Cited violation and evidence:** `AGENTS.md`, *Concrete boundary with sage-indefinite-port*, includes “So does the independently derived `R.pointwise_perpendicular_kernel()`” among research computations.
  That method imports deleted `sage_indefinite_port.indefinite.isotropic_lifts`; the port source has no such module.
  Its call cannot reach the computation.
  The independent equation/kernel contract is in [port design](../gitclones/sage-indefinite-port/references/port-design.md#sections-and-kernels-specify-the-morphism).
  **Policy search:** the concrete boundary and `OWN-08` assign independent exact equation solving and integral module computation here.
  Neither use by an indefinite recursion nor the name “kernel” assigns the whole parabolic stabilizer algorithm here.
  Preserve `rational_lifts(...).integral_members()` and its existing rank-one Witt/transvection torsor.
  **Acceptance:** for L=U and I=ZZ e, this kernel is trivial.
  For L=2U and I=ZZ e1 + ZZ e2, it is the integer skew family fixing e1,e2 and sending f1 -> f1+t e2, f2 -> f2-t e1; retain the complete integer parameter module and generator inverses.
  In 2U+<2>, exclude a nontrivial Eichler transvection that fixes I and acts trivially on I-perp/I but moves its norm-two perpendicular vector.
  Establish restriction equations, integrality and completeness at the primitive owner; retain required execution under T.

- [x] **`lattice-algorithm-dispatch`**. **Needs:** none.
  **Owner and delta:** repair research's public indefinite Isom/Aut, isotropic orbit/witness, perfect-domain and edgewalk calls in `categories/lattice_morphisms.py`, `isotropic_orbits.py`, `reduction_complexes.py` and `hyperbolic_lattices.py`. Pass preamble objects and receive the semantic results through the frozen marked-lattice and traversal entry points.
  Research owns these public calls; the port implements the specialized algorithms.
  **Cited violation and evidence:** `AGENTS.md`, *Concrete boundary with sage-indefinite-port*, says “Replace obsolete imports and Gram-row/dictionary calling conventions”.
  Current isotropic calls import deleted `indefinite.isotropic_flags`; lattice morphisms import obsolete module-level recursive functions.
  `reduction_complexes` passes Gram rows to `perfect_domain_traversal`; `hyperbolic_lattices` passes a Gram matrix to edgewalk and decodes a dictionary.
  The actual frozen entries take semantic lattices and return semantic results.
  **Policy search:** the concrete boundary, `BRG-02` and `OWN-11` require owned boundary data and complete affected-call repair.
  An old convention or frozen public method name does not justify duplicating a port algorithm, recreating a deleted facade or changing the frozen API. Signature amendments require port #33. **Reached residual vector-family violation (`DEV-69`):** the semantic calls are delivered, but `vector_orbit_representatives(0)` converts only primitive marked classes into a finite set although its public result is all vector orbits of square zero.
  `DEV-51` says “A convenient computation cannot silently change the parent, category, or codomain promised to the user.”
  On U, the zero vector and k e1 for distinct positive integers k are pairwise inequivalent because integral isometries preserve zero and content.
  Preserve the complete countable family, with a singleton zero result when no primitive null class exists.
  The actual `OrderedEnumeratedSets` supplier already retains an enumeration and its inverse; content and primitive part give the indexing law.
  Read the finite materializing consumer `orthogonal_quotients._subgroup_vector_orbit_representatives`: it must preserve all contents after finite orbit splitting.
  `OWN-10`, `DEV-52`, `DEV-53` and `DEV-67` require the same exact object through those consumers.
  Preserve the finite nonzero-square and definite cases; do not change frozen signatures or file a prerequisite for this repair.
  **Reached flag-datum violation:** `OWN-14` requires the actual defining maps and `DEV-51` prohibits replacing their object by a computational image.
  The delivered flag converter chooses an arbitrary plane basis vector outside its returned line and reconstructs a flag from the two vectors.
  In the primitive plane ZZ e1+ZZ e2 in 2U, the primitive line ZZ(2e1+3e2) gives index three or two with either standard plane basis vector, so that reconstruction is not the supplied plane and fails the primitive-plane constructor.
  Retain the actual returned line and plane and their inclusion relation, or reuse an actual integral basis-completion map; independence alone does not supply primitivity.
  Complete this converter with its real subobject/flag consumers in this same node.
  **Reached flag-diagram input violation:** `OWN-14` says "Change the shared contract and its dependent consumers together."
  Both the research flag caller and the frozen port construct `Cat().Mor(FiniteOrdinalCategory(3), Lattices(ZZ)).object((j, i))`, but the selected generic functor category accepts only a retained functor, not the supplied adjacent-arrow family; its object also has no `arrows()` operation required by both callers.
  The actual `FiniteSequenceDiagram` already constructs this functor.
  Reuse it in the canonical finite-ordinal functor family, retaining the functor as the one authority and exposing its ordered adjacent arrows without deduplicating repeated arrows.
  Read the factored line-to-plane map in its actual lattice-arrow family.
  The searched `OWN-05`, `OWN-10`, `OWN-14`, `DEV-53` and the concrete port boundary do not authorize a second flag-only diagram or a caller-only adapter that leaves port-produced flags unconstructible.
  This is a reached input of the current flag obligation, not a new prerequisite node.
  **Reached edgewalk sign violation:** `DEV-51` says "A convenient computation cannot silently change the parent, category, or codomain promised to the user."
  `HyperbolicLattices._call_` admits both signatures (1,n) and (n,1), while `_edgewalk` claims only (n,1) and passes a signature-(1,2) lattice to a selected implementation requiring negative index one.
  The hyperbolic lattice with form diag(1,-1,-1), and the protected U+A1 edgewalk specimen, exhibit the lost admitted case.
  `L.twist(-1)` already supplies the semantic form scaling; preserve the original lattice by the actual underlying-module comparison, reversing wall-root signs so half-space inequalities agree, and transport the owned report's rays and isometries.
  The searched `OWN-05`, `OWN-10`, `OWN-14`, `DEV-51`, `DEV-53` and the concrete port boundary permit semantic transport, not a changed input domain, Gram/dictionary restoration, or a requirement that another repository finish its algorithm before this research contract is accepted.
  **Reached public primitive-locus route:** `DEV-53` says "Repair the common mathematical owner where the invariant belongs."
  The existing public `O(L).orbit_decomposition(L.primitive_isotropic_vectors()).representatives()` supplies the finite primitive-null family, but its selected engine calls `locus.universe()` even when rank-two L supplies an actual finite SetSubobject.
  That object retains its ambient through its inclusion/codomain, not the condition-set-only universe accessor; U reaches the wrong accessor before any port computation.
  Validate the literal cached primitive locus already selected by the public group entry and retain its actual lattice.
  The current character-subgroup consumer imports another mathematical owner's private primitive helper.
  The searched `OWN-05`, `OWN-10`, `OWN-14` and `DEV-53` require repair and reuse of the existing public orbit operation.
  Preserve the definite square-zero singleton and the finite nonzero-square covering route.
  The banked all-content enumeration and integral flag complement remain delivered inputs; closure still requires this public route, the canonical flag diagram/embedding ingress, and semantic edgewalk sign transport.
  **Acceptance:** reconcile every affected public route with `marked_lattices.isometry`, `automorphism_group_generators`, `primitive_marking_classes`, `perfect_domain_traversal(lattice,mode)` and `edgewalk_fundamental_domain(lattice)`. Preserve fixed versus movable markings, endpoints, forms, orientation and semantic result types.
  No affected route imports an absent module or uses the obsolete Gram/dictionary protocol.
  A missing specialized implementation remains a port obligation.
  Research closure proves its calls and mathematical boundary, not acceptance of the port algorithms; retain required execution under T. **Closure specimens:** the twelve *Unexecuted lattice algorithm dispatch assertions for T* below state the actual forms and endpoints, pointed versus movable markings, zero and every positive null content, finite primitive consumers, repeated-arrow and empty-diagram boundaries, the primitive (2,3) flag's integral complement, witness orientation, semantic perfect traversal and both edgewalk sign conventions through the original lattice.
  Their construction arguments close this source node.
  Their execution and the explicitly named specialized computation frontiers remain under T; no port acceptance is a research dependency.

- [ ] **`port-group-primitives-with-generators`**. **Needs:** none.
  **Owner and delta:** remaining from supplied generators: (1) `PreimageSubgroups.kernel_image_generating_morphism` (`group/predicate_subgroups.py`) assembles ker(rho) generators and lifts of Schreier generators of H cap image(rho) from three caller-supplied data (kernel generators selected on `rho.kernel()`, a finite `Q.left_cosets(rho.image())` selected with `Q.select_left_cosets`, and `rho.lift`). For an isotropic line, `levi_action()` has a selected section on its image (`GroupMorphism.select_section`) and a lazily selected generating resolution of its kernel, computed from the marked-line lift torsors (`IsotropicReductions._levi_section`, `_levi_kernel_generators`); the finite coset space `O(K)/rho(P)` stays the port's datum (#18), and a higher-rank I asserts, naming port #18. Still owed: the execution of the 2U specimen (O(U) is now placed finite by the rank-2 split-form routing of `LatticeIsometryMor`), and the execution of the line section on an infinite O(K) (U + U + <-2>, where K = U + <-2>) under T. **Cited violation:** `AGENTS.md`, *Concrete boundary with sage-indefinite-port*, assigns research preimages from supplied generators (#396). **Acceptance:** for (1), the 2U parabolic specimen of `port-isotropic-action-maps`. Retain execution under T.

- [ ] **`isotropic-binary-orthogonal-groups-are-finite`**. **Needs:** none.
  **Owner and delta:** `_orthogonal_group_is_finite_by_theorem` (`categories/lattice_morphisms.py`), read by `LatticeIsometryMor.__init__`. Source delivered: Aut(L) is placed in `OwnedFiniteGroups` for definite L of finite rank over ZZ (positive definite by `lean-categories` `orthogonalGroup_finite`, `LeanCategories/Lattices/Valued/Mass.lean:41`; negative definite through the sign twist L(-1), which has the same group), and for L of rank 2 over ZZ with -det G a nonzero square in QQ, citing O'Sullivan, arXiv:2408.14405v3, §8.1, Cor.
  8.2 (SO(L) = {±1}) and the index step [O(L):SO(L)] <= 2 spelled out in the docstring; decided from base ring, rank, signature and the square class of -det G, never by computing the group.
  The former placement of definite lattices over QQ is removed (O(x^2+y^2) over QQ contains the rotation (3/5, 4/5) of infinite order).
  The rank-2 indefinite case with -det G not a square stays unplaced: its infiniteness rests on Pell solvability, for which no source was opened.
  Remaining: execution under terminal T; the `lean-categories` request in COMPLAINTS.md (*Finiteness of O(L) for split binary lattices is not formalized*), which runs beside it; and reconciliation of the routing with `CON-07`, whose wording asks for a `lean-categories` theorem where the rank-2 case cites an arXiv source in its absence (owner ruling 2026-10-14, the precedent of the isometry decision routing on [CS10, Ch. 15, §9.1, Thm.
  14]): when the request is released, the citation moves to it; until then the conflict with `CON-07`'s text is recorded here.
  **Cited violation:** `CON-07` ("A constructor for a specific object may decide the property from a cheap computation that a `lean-categories` theorem makes equivalent, and place the result"); the previous placement omitted the split binary case and placed definite QQ-lattices, which are not finite.
  **Acceptance:** O(U) is in `OwnedFiniteGroups` and has cardinality 4; O(diag(1,-2)) (indefinite, -det = 2 not a square) is not placed finite; O of the QQ-lattice <1> + <1> is not placed finite.
  Retain execution under T.

- [ ] **`rational-definite-orthogonal-groups-are-not-finite`**. **Needs:** none.
  **Owner and remaining delta:** source delivered: every route that computes O(L) as a finite group (`LatticeIsometryMor._assert_definite_over_integers`, read by `_engine_group`, `_cardinality_decision`, `__iter__`, `_computed_group_generators`, `structure_description` and the vector routes), `equivariant_isometry_to`, the `LatticeEmbeddingMor` shell enumeration and `orthogonal_quotients._finite_supergroup_elements` state the hypothesis "definite of finite rank over ZZ", and a definite lattice over another base ring reaches that `CAT-01` frontier; `Lattices.vectors_of_square` enumerates only over ZZ and otherwise returns the complete fibre `square_fibre(square).object()` (`STY-129`). Remaining: execution of `tests/lattices/test_rational_definite_orthogonal_groups.sage` under T. The `lean-categories` request that would let `cardinality()` answer `aleph_0` (COMPLAINTS.md, *`lean-categories` does not state that O(V) is infinite for a definite rational space*) runs beside it and parks nothing.
  **Acceptance:** for the QQ-lattice <1> + <1>, `O(L).cardinality()` is not a finite cardinal and no route returns the 8-element group of ZZ^2; for the ZZ-lattice ZZ^2 the cardinality stays 8. Retain execution under T.

- [ ] **`rational-definite-minima-are-not-integral-minima`**. **Needs:** none.
  **Owner and delta:** `definite_lattices._minimum` (read by `Lattices.minimum()`), and its consumers `shortest_vectors()` and `is_voronoi_perfect()`. `_minimum` computes Sage's `IntegralLattice(...).minimum()` of the Gram matrix for every definite lattice, which over QQ is the minimum of the integral span of the chosen basis.
  Route it by base ring ZZ and definiteness; a definite lattice over another base ring reaches the stated `CAT-01` frontier, never the integral-span minimum.
  **Cited violation:** `DEV-51` ("A convenient computation cannot silently change the parent, category, or codomain promised to the user"). Specimen: `Lattices(QQ)(2).minimum()` answers 1 from source reading, while q((1/n) e_0) = 1/n^2, so the infimum over nonzero vectors is 0 and is not attained.
  Searched: `CAT-01`, `DEF-03`, `ARC-08`, `STY-146`; none sanctions answering the minimum of a different lattice.
  See COMPLAINTS.md, *The minimum of a definite QQ-lattice is computed on its integral span*. **Acceptance:** `Lattices(QQ)(2).minimum()` reaches the frontier and `Lattices(ZZ)(2).minimum()` stays 1. Retain execution under T.

- [ ] **`rational-indefinite-orthogonal-groups-are-not-the-port-integral-group`**. **Needs:** none.
  **Owner and delta:** `LatticeIsometryMor._computed_group_generators` and `_cardinality_decision` (`categories/lattice_morphisms.py`), indefinite branch.
  They pass every indefinite lattice, whatever its base ring, to the port's `automorphism_group_generators(Lattices(R), L)`, whose assigned algorithm is the indefinite O(L) of an integral lattice.
  Route the port call by base ring ZZ; an indefinite lattice over another base ring reaches the stated `CAT-01` frontier.
  **Cited violation:** `AGENTS.md`, *Concrete boundary with sage-indefinite-port* (the port implements "recursive indefinite O(L)" of integral lattices), and `DEV-51` ("a finite group image is not the group"): for a QQ-lattice the group is O(V). Specimen: `Lattices(QQ)("U").O().group_generators()` routes to the port with `Lattices(QQ)` (source reading), while O(U tensor QQ) contains diag(2, 1/2), which preserves no integral span of the chosen basis.
  Searched: `CAT-01`, `OWN-08`, `ENG-09`; none sanctions sending a rational space to an integral algorithm.
  See COMPLAINTS.md, *Indefinite QQ-lattices reach the port's integral orthogonal-group algorithm*. **Acceptance:** `Lattices(QQ)("U").O().group_generators()` and `.cardinality()` reach the frontier without calling the port; `Lattices(ZZ)("U").O().cardinality()` stays 4. Retain execution under T.

- [ ] **`finite-index-orbits-on-projective-line`**. **Needs:** none.
  **Owner and delta:** `ModuleAutomorphismGroup.finite_index_left_cosets(H, n)` (`modules/module_morphisms/module_morphisms.py`) realizes GL(J)/H by GAP Todd--Coxeter for a generated H of caller-stated finite index n, and `OwnedGroups.select_left_cosets` makes it `GL(J).left_cosets(H)`, so `double_cosets(H, B)` answers H \ GL(J) / B. The closure specimen is written (`tests/groups/test_finite_index_cosets_of_gamma_zero_two.sage`, banked under T in `terminal-session`). Remaining: execution of the banked specimen under T. The adapter (`tensors/tensor.py`, `_engine_general_linear_two_coset_permutations`) enumerates in the presentation of GL_2(ZZ) stated by Ram, MAST90030 notes, Section 16, Proposition 16.1(b), cited there with its change of generators.
  The `lean-categories` requests under COMPLAINTS.md, *A finite presentation of GL_2(ZZ) is not formalized* and *Double cosets in GL(J) for the lines of an isotropic plane*, run beside it.
  Port #18 states the finite index at `isotropic_induction.py:84` by selecting the coset space before `double_cosets`; that is not a research dependency.
  **Cited violation:** `AGENTS.md`, *Concrete boundary with sage-indefinite-port* (#396 cosets and double cosets from supplied generators).
  **Acceptance:** the banked specimen executes at T.

- [ ] **`port-isotropic-action-maps`**. **Needs:** `finite-index-orbits-on-projective-line`. **Owner and delta:** remaining: the radical extension Hom(M/R, R) by (O(M/R) x GL(R)) from supplied factor groups.
  No port call site; needs a represented semidirect product at the group owner.
  `lean-categories/LeanCategories/Algebra/GroupTheory.lean` publicly imports Mathlib's `GroupTheory/SemidirectProduct.lean` and uses it for `holomorph`; the general construction there takes groups N, G and an action `G -> Aut(N)`, and supplies `inl`, `inr`, `rightHom` and `lift`. Present that existing formalized construction with its actual action and structural maps; no new foundation request is needed for the group semidirect product itself.
  The product O(M/R) x GL(R) of infinite factors is `OwnedGroups().product_construction`, which realizes arbitrary finite families on families of components.
  **Cited violation:** `AGENTS.md`, *Concrete boundary with sage-indefinite-port* (#398, "radical extensions from supplied factors"). **Acceptance:** for a degenerate M = R + M' with M' nondegenerate, the extension generated from supplied generators of O(M') and GL(R) and the basis of Hom(M', R) preserves the form and maps onto O(M') x GL(R). Retain execution under T.

- [ ] **`port-configurations-cones-and-integral-lifts`**. **Needs:** none.
  **Owner and delta:** stabilizers and transporters of finite (coloured) families of lattice vectors are `L.O().stabilizer(family)` and `L.O().transporter(family, other)`, with `L.O().index_action(family)` for injective coloured families (`coloured_vector_families.py`, `CAT-30`; `VectorConfigurations` and the frozen #399 row `L.vector_configuration` are retired, which the port's #33 amendment records).
  Remaining: execution of the specimens under T (`tests/lattices/test_vector_family_stabilizers.sage`, `test_vector_family_stabilizer_lifts.sage`, and `test_binary_fixed_norm_orbits.sage`, which banks the `diag(1,-2)` SO specimen below), and the performance case below.
  Research cones supply `triangulation()`, `simplicial_subcone_inclusion()`, `ray_span_saturation_index()` and polytopes supply `ConvexPolytopes(L).integral_points()`; the fixed-norm mark enumeration in Lorentzian cells is the port's (port-design, port #15). Owed specimen with no owner yet (moved from the retired `test_configuration_canonization.sage`): the canonical representative of the pulled-back form `b(v_i, v_j)` of a family under `Sym(I)` is invariant under relabelling (the `A3` simple roots framed as `(a2, a1, a3)` and `(a1, a2, a3)` have different pairing matrices and one canonical form); its owner is the `Sym(I)`-set of forms on `I` with a canonical section, not yet presented.
  **Cited violation:** the same boundary section (#399, #401). **Acceptance:** the second isotropic perfect cell of diag(1,1,1,1,1,-1) quoted in #399 is decided without enumerating its graph group; on U, `rational_lifts` of the identity marking has a nonempty integral locus (`integral_members().is_empty()` is `False`); the stabilizer of the coloured family of the two A2 simple roots in two colours is trivial; `binary_fixed_norm_representatives(1, L.SO())` for `diag(1,-2)` is an orbit set whose section lands in the fibre.
  Retain execution under T.

- [ ] **`eichler-transfer-remainder`**. **Needs:** none.
  **Owner and delta:** `categories/eichler_criterion.py`. `TwoUFullGeneratingDatum` (the record of O(L) = <A, P_v, t_i> assembled by the approximate-model theorem) and `TwoUEichlerModel.source_generating_family` (the SL2 x SL2, O(K), K-direction transvection and discriminant-lift family) leave research for port `indefinite/eichler.py`; research keeps the individual transvections, SL2 actions, complement action, discriminant classes and the dispatching `approximate_generating_family`, `covering_vector_representatives` and `full_generating_data`. The port imports `TwoUFullGeneratingDatum` from research (`indefinite/eichler.py:22`), so the port first defines its own datum and stops importing it; only then is it deleted here.
  Owner ruling 2026-10-15: the discriminant lifts and the stable-kernel factorization are research primitives on O(L) (`LatticeIsometryMor.discriminant_orthogonal_group_generator_lifts`, `discriminant_factorization`); their execution is banked under T in `tests/lattices/test_discriminant_lift_archive.sage`. **Cited violation:** port `references/port-design.md`, *Implementation assignments*, row "Eichler approximate groups and covers": "Individual transvections, module/gluing operations and exact solving remain here.
  Move ... `full_generating_data` ... out of `eichler_criterion.py` (#404)"; research #404 *Required transfer* lists "`TwoUFullGeneratingDatum` / `full_generating_data`, ..., source/approximate generating families".
  The datum class and `source_generating_family` remain at `eichler_criterion.py` after #404's covering/stabilizer/isometry removal (2026-10-14). **Port defect on [port #18](https://github.com/dzackgarza/sage-indefinite-port/issues/18#issuecomment-6180253766) (#402 item 7):** `EichlerEnvelope.__init__` takes the complement through the last summand injection (`self.envelope.injection(len(self.envelope.biproduct_factors()) - 1)`), so with four or more factors (U, U, K_1, K_2, ...) it reads only the last; the port must consume the whole complement through `model.complement_inclusion()`. Research's `from_represented_biproduct` already retains every remaining factor.
  **Acceptance:** `eichler_criterion.py` defines neither `TwoUFullGeneratingDatum` nor `source_generating_family`, and no research or port module imports them from research; `full_generating_data` still dispatches and returns the port's datum.
  Retain execution under T.

- [ ] **`norm-two-root-types-of-definite-lattices`**. **Needs:** none.
  **Owner and remaining delta:** source delivered: `Lattices.ParentMethods.norm_two_root_types()` (`categories/lattices.py`), computed by `definite_lattices._norm_two_root_types` from the simple system and ADE recognition that `root_sublattice()` shares (`_norm_two_simple_system`); `IsotropicReductions` objects inherit it.
  Its codomain is the label of the type (COMPLAINTS.md, *The type of a finite root system is answered as a label*). Remaining: execution of `tests/lattices/test_norm_two_root_types.sage` under T. **Acceptance:** `E8(-1) + E8(-1) + <-2>` answers `E8+E8+A1`; `D16(-1) + <-2>` answers `D16+A1`; `E8(-1)` answers `E8`; `D10(-1) + E7(-1)` answers `E7+D10`; `U` and `<-1> + <-1>` assert.
  Retain execution under T.

- [ ] **`arithmetic-centralizers-from-component-gluing`**. **Needs:** none.
  **Remaining:** execution under T of the specimens in `tests/lattices/test_cyclotomic_centralizer.sage`: `L = U + U` with `f` the swap (the cyclotomic summands are `U(2)` each, the cyclotomic sum has index `4`, `L/M` has order `4` in `A_M`, and the glued generators of `Z_{O(L)}(f)` commute with `f` and generate a subgroup containing `f` and `-1`); `f = -1` on `E8(-1)`, whose centralizer generators generate a group of order `696729600`; and the rotation of `A2 + A2(-1)`, an indefinite hermitian lattice over `ZZ[zeta_3]`, whose `group_generators()` asserts.
  The glue is the finite-index inclusion's `extended_subgroup` (`LatticeEmbeddingMethods`). The component restrictions and owned divisor indexing now execute; the remaining glued-generator route exceeds 60 s. Repair the repeated integral-lift normalization at its shared module-morphism owner and diagnose the later divided-square/ranking-map stall, preserving the exact maps and integral-solvability decision.
  COMPLAINTS.md, *Glued centralizer generators repeatedly reconstruct integral-lift comparisons*, records the bounded profile and its coverage boundary.
  The `U + U` specimen reads `O(U(2)).group_generators()`, which the public route dispatches to the port for an indefinite lattice (port #18). The route for an indefinite hermitian component with non-scalar `f_d` stays the port's (#18); it enters research only with an opened source.

## Milestones

| Milestone | Delivered result | Acceptance boundary |
| --- | --- | --- |
| M1 — Daily mathematical work | A broad core of ordinary research workflows works through owned objects, maps and category methods; algorithms can gain cases without narrowing the API | Source repairs and the daily exercises feed `core-usability-session`; the core passes in fresh and composed sessions with usable display and response time |
| M2 — Auditable minimal API | One documented generating construction language, a coherent category graph, highest valid method owners and discoverable constructors | `minimal-api-freeze` closes after the finite source audits and constructor audit; existing capability is preserved |
| M3 — Compact mathematical test suite | The frozen API has substantive exercises, a consolidated suite and explicit meaningful-method coverage | `terminal-session` requires 100 percent pass rate for the retained required suite and greater than 90 percent meaningful method coverage, with performance gates intact |
| M4 — Required mathematical expansion | The pending group, lattice, geometric and automorphic constructions extend stable owners and computational cases | `extended-mathematics-session` proves the required additions together with the retained core |
| M5 — Optional research extensions | Additional named research consumers use the accepted architecture | Each optional node supplies its own mathematics and proof; it never becomes a hidden prerequisite of required work |

A milestone is an acceptance boundary, not a claim that the mathematics outside it is absent.
M1's broad core is chosen from actual mathematical work before its tests run.
Its failures are repaired at their owners.
Failures elsewhere stay visible for M3; they do not justify reducing the core or requiring the entire current suite to pass before ordinary work becomes usable.
M2 freezes independent contracts and their derivations, not today's implementation classes or a reduced feature set.
M3 audits and consolidates the existing suite before making whole-suite success the gate.
M4 retains every required feature obligation and engine decision below.
A feature whose foundation is broken repairs that prerequisite before extending the consumer.
M5 remains optional.
A substantial category-kernel replacement is an explicit architectural revision with renewed affected freeze and proof obligations.

The node sections below are the milestone assignments.
Only their Needs lists define edges; the overview is not a second graph or completion ledger.
Remove completed nodes and their references under DEV-50. Retain a milestone's acceptance node until its evidence is delivered.

### Contents

- [Immediate priority repairs](#immediate-priority-repairs)

- [Execution decisions](#execution-decisions-for-every-item), [workstreams](#workstreams), and [DAG rules](#remaining-workstreams-as-a-dependency-graph)

- [M1: Daily mathematical work](#m1--daily-mathematical-work)

- [M2: Auditable minimal API](#m2--auditable-minimal-api)

- [M3: Compact mathematical test suite](#m3--compact-mathematical-test-suite)

- [M4: Required mathematical expansion](#m4--required-mathematical-expansion)

- [M5: Optional research extensions](#m5--optional-research-extensions)

### Execution decisions for every item

Apply these decisions inside the selected unfinished item, not in a separate audit, readiness registry, or new planning system.
Their durable authority is `OWN-01` through `OWN-23` and `DEV-50` through `DEV-68` in CONTRIBUTING.

1. **Select a remaining mathematical delta.** First express the requested addition in standard mathematics and recursively unfold its dependencies through the source-backed set-theoretic and categorical foundations.
   Separate defining mathematics from computational choices and related extensions.
   Then read the live owner, its immediate structure, the complete relevant methods, and its callers before changing it.
   Record actual gaps under `DEV-59`, linking the complaint to the relevant repair rather than using a missing method name as the mathematical specification.
   Preserve supplied capabilities.
   A source-review task below is a question to settle, not an assertion that the whole subsystem is broken.
   If the current source already meets it, remove the stale task with source evidence in the commit; retain terminal-T execution where still owed (`DEV-50`, `OWN-12`).

2. **Decide the route before adding computation.** Name the sanctioned entrypoint, defining objects and maps, reusable owned operations, and private computation owner in the selected item's contract.
   Use the existing declaration for the durable result (`OWN-02`, `OWN-13`). An owner path in this queue is a place to inspect, not permission to call every importable factory or private method.
   For a specialization, name the actual general construction it inherits or contains and the operations delegated to it (`OWN-14`). A shared name or an isomorphic result does not establish that implementation relationship.

3. **Resolve the actual upstream capability question.** Read the applicable maintained operation's input and result contract, including representatives, maps, hypotheses, and precision.
   Record the selected operation and remaining integration in the item while it is open, then at the adapter declaration.
   Where this queue names candidates, selection is unresolved work, not license to implement the computation from scratch (`OWN-08`, `ENG-06`).

4. **Repair one prerequisite with its real consumer.** Missing inherited data, constructor recursion, inaccessible maps, or awkward engine output belong at the owner that should provide them.
   Complete that repair and route the selected consumer through it; do not create a consumer-specific substitute or prebuild unrelated foundations.
   The first release includes an actual mathematical construction, not just an abstract interface (`OWN-03`, `OWN-07`, `OWN-11`).

5. **Preserve the full public object.** Retain coefficients, component modules, indexing objects, actions, maps, representatives, and results of subsequent arithmetic as owned mathematics.
   Transport through the existing functors with their preservation hypotheses.
   A new wrapper, accessor, category label, or private helper does not discharge these obligations (`OWN-04` through `OWN-09`).

6. **Close against construction and computation together.** Read the complete selected route and affected alternative routes, including inherited methods, notation, catalogue construction, and raising.
   Derive that family from the original requirement and source declarations before comparing it with the delivered routes.
   Read called helpers and overrides; a changed-file list or a set of search matches is not the family.
   Deliver distinguishing mathematical specimens and the required consumer changes.
   Commit specimens unexecuted until T. Neither matching dimensions nor replacing a local loop with a lower-level library call establishes architectural completion (`OWN-12`).

When work changes direction, use the relevant decision below immediately:

| Observable choice in the current task | Decision already made; next action |
| --- | --- |
| A missing method looks like new mathematics | Unfold the requested mathematics first; then search the owned category, structural functors, and maintained implementations. Separate missing exposure, missing transport, and missing computation; record the observed gap and repair its mathematical owner (`OWN-01`, `OWN-08`, `DEV-59`). |
| A foundational gap or papercut appears outside the selected item | Record the observed need and dependency path in COMPLAINTS, with inspected scope and existing partial capability. Link any existing repair item; do not suppress the finding or silently expand the current task (`DEV-59`). |
| A package does not implement the Python class model | Evaluate its concrete computation separately. Generic compilation belongs to `sage-categories`; inability to compile classes does not reject CAP, Sage, or Julia mathematics (`OWN-01`). |
| An engine supplies invariants but the task needs maps | Inspect its representative/presentation operations and established compositions. Keep the map obligation open; do not replace it with a freely chosen space of the same dimension (`OWN-07`). |
| Lowering and raising call each other recursively | Separate computed defining data from the request to compute it at the common owner. Preserve one constructor contract; do not introduce a trusted or unchecked route (`OWN-02`, `OWN-07`). |
| A bridge or dependency is unavailable | Identify the existing bridge or package owner and exact missing capability. Repair that boundary within scope or report it. No new direct engine-to-engine connection or local replacement algorithm is implied (`OWN-08`, `OWN-11`). |
| A generic helper still contains the old bespoke algorithm | Compare the semantic operation with maintained upstream operations. Moving code between files, languages, or repositories is not computational delegation (`OWN-08`). |
| A finite window or a specialized theorem gives the expected answer | Preserve the original object, range, coefficient domain, and comparison hypotheses. Completion is not a quotient; a resolution prefix is not a resolution; a rational answer does not contain integral torsion (`OWN-09`, `OWN-10`). |
| A specialized object has its own general maps or diagram operations | Locate its inherited or composed general construction and delegate those operations. Remove duplicated authority as part of the affected repair; attaching metadata or comparing answers does not establish threading (`OWN-14`). |
| Equality, zero, or membership is not decidable by the selected representation | Preserve the mathematical object and use the declared computational frontier. No guessed boolean, infinite equality loop, or weakened codomain (`DEV-51`, `DEV-52`, `OWN-10`). |
| A review finds the same bypass in another consumer | Repair the shared owner and all consumers depending on that changed contract in the unit; add only independently remaining repairs to their existing items. Renaming the bypass is not resolution (`OWN-11`). |
| An item appears finished because code, a report, or a passing invariant exists | Compare its full construction, maps, recursive ownership, and maintained computation against the source. Remove only delivered obligations; preserve unexecuted proof work under T (`DEV-50`, `OWN-12`). |

These routes address the integration errors discussed in the [sage-categories complaints](https://github.com/dzackgarza/sage-categories/blob/main/COMPLAINTS.md) without importing their historical findings as current preamble defects.
Read the relevant upstream contract at selection; a package catalogue is a discovery lead, not evidence that every coefficient regime or map is implemented.

### Workstreams

The rows group obligations; only unchecked nodes schedule work.
Complexity follows [COMPLEXITY.md](COMPLEXITY.md), measures the assigned responsibility, and is reassessed when a leaf's inputs are settled.

| Work | Shared output and closure boundary | Complexity and reason |
| --- | --- | --- |
| Constructor/admission foundations | One datum and admission authority; framing, tensor, scalar and algebra laws survive all routes | 90: recursive construction and shared mathematical identity |
| Diagrams/rings/geometry | Universal maps, varying-ring descent and projectivization through existing owners | 85: variance, base changes and general-versus-specialized constructions |
| Forms/actions/arithmetic | Exact forms, duals, group actions and owned arithmetic witnesses | 85: weak hypotheses, infinite objects and completeness of algorithms |
| Common categorical authority | Single functor/adjunction/provenance authority, inherited operations and recursive ownership | 90: contracts span multiple consumer families |
| Maintained computation | Complete engine result/maps and exact computational frontiers | 80: upstream capability and representation contracts |
| Public interaction | Mathematical vocabulary, coordinate boundary, codomains and research narrative | 65: coherent migration of all consumers |
| Terminal proof and convergence | Executed distinguishing evidence, then finite whole-repo review and justified typing repair | 15 for execution; score newly observed repairs at their actual owners |

Among ready items, close a shared constructor/admission prerequisite before its dependent API polish.
Within the selected milestone, geometry precedes independent arithmetic.
An already-integrated route is preserved and reviewed against its remaining obligation, not rewritten from its historical complaint.
Carry one node to its full source acceptance before selecting another (`DEV-60`). No workstream gets a separate claim/status ledger.

### Invariants required to close any source node

The node's own contract and `DEV-67` are conjunctive.
Review the complete affected entry and consumer family, not only its first specimen.
Every source delivery must establish:

- **Defining datum:** the exact owned objects, maps, base and hypotheses are fixed by one constructor; structure is the defining morphism, and checks and structure tables are computed only when asked for (`CON-16`, `OWN-22`, `OWN-23`).

- **Inherited structure:** the immediate general construction supplies its actual operations; stronger structure adds only its own data.
  Retained input, free-functor source and underlying object are not conflated (`OWN-14`--`20`).

- **Mathematical maps:** domains, codomains, equations, universal factorizations and transport agree.
  Dimension/rank/cardinality agreement is insufficient.

- **Ownership and computation:** every reachable result is owned; protected access stays at its declared owner; a maintained semantic computation is actually reused (`OWN-04`--`08`).

- **Required generality:** preserve represented infinite objects, nonfree modules, nontrivial coefficients and exact hypotheses.
  `Unknown` is not true, a finite window is not the object, and an abstract placeholder is not a delivered concrete operation.

- **Proof transfer:** bank a positive and a separating nearby invalid/different specimen, and preserve execution under T. Specimens falsify particular substitutes; source coverage must separately discharge every clause and required regime.
  Naming a child or removing an API transfers no burden by itself.
  Aggregate closure requires all required descendants closed.

Writing or revising this DAG records work; it does not execute or close the nodes.
During M1 source implementation, `DEV-58` defers Sage, tests, QC, notebook execution and live megadoc generation until the daily-core session starts T; inspect current source alongside the existing generated reference.
Later milestone repairs keep focused execution active.
Specimens stated below describe mathematics and do not invent callable APIs.

### Delivery and regression boundaries

The unit of source delivery is the repaired owner together with the actual consumers of its changed contract.
At selection, identify that family from declarations, construction routes and callers, and compare it with the original requirement.
At closure, account for every required route and regime in the delivery commit.
Keep only concrete unfinished obligations in the node.
No additional registry or compliance artifact is required.

| Boundary being changed | What must hold before its consumer proceeds |
| --- | --- |
| Admission or a defining equation | The owner distinguishes decided laws, construction-derived laws and unresolved hypotheses on the actual datum. A dependent conclusion carries those hypotheses; a category label or caller assurance cannot turn them into established laws. |
| Mutually recursive constructors | The common repair supplies a well-founded construction on fixed data and a real consuming map. Neither half closes on the promise that the other will later remove the recursion. |
| A producer with private access, placement or inherited-operation defects | Repair those defects on the affected route in this delivery. Later boundary, membership and inheritance sweeps own independently untouched routes only. |
| A later edit to a delivered contract | Preserve its previous equations, generality and separating specimens. Inspect the changed owner and affected callers against the preceding delivery; before T bank the additional evidence, and during T re-execute it. |
| A counterexample to a shared repair method | Inspect its other applications and restore the affected prerequisite before consuming it. Reopen that concrete obligation with its original burden; independently established work stays closed. |
| A whole-family claim | Reconcile the source-derived family with the requirement clause by clause, including helpers, alternate constructors and inherited paths. Passing a specimen or exhausting the first search cannot close an uninspected route. |

For example, an equalizer factorizer delivered by admission cannot retain an unchecked flag or open another object's engine on the ground that `private-owner-boundaries` comes later.
Conversely, an unrelated untouched geometric adapter does not become a prerequisite of this module repair.
The residue sweeps below reconcile that remainder across the full named scope.

### Bounded closure

This queue preserves the full required scope while avoiding repeated whole-tree reconstruction.
Select the earliest ready shared repair with its consumer; then prefer ready geometric work.
Independent arithmetic remains required but does not block a geometric route that does not consume it.

For each subtree or repository sweep, establish its finite source population and obligation family at entry from the live tree, the original requirement and the implicated declarations.
Cover each route once under that sweep's stated questions.
Reuse earlier source evidence only after checking that neither the route nor its dependencies changed.
Record the inspected boundary in delivery commits; keep concrete findings in the existing open node or an actual repair prerequisite.
Search counts are navigation aids, never the progress measure.

A repair triggers review of its diff, its consumer impact and the relevant proof, not another unrelated whole-tree pass.
A newly discovered dependent defect extends that repair's obligations; a newly discovered independent required defect gets its own owner and edge.
Neither creates a new general audit round.
The terminating condition is complete stated coverage, no unresolved required finding, and preserved evidence for every changed route on the closing tree.
It is not a claim that arbitrary future scrutiny could never find another defect.

Every source-backed defect within a sweep's stated obligations is required work.
Severity labels, a new owner or a later audit cannot remove that burden.
Source review must establish a causal reduction: the repaired owner supplies the needed datum, its real consumer uses it, and the former bypass is no longer needed there.
More policies, lower scan counts or a passing specimen alone do not establish that change.

Repeated failure of the same equation or recurrence of the same bypass stops leaf patching: repair the shared cause and review the sibling routes that used it.
If the necessary maintained operation or authority cannot be obtained, leave the exact obligation open, report its missing input and continue independent ready work.
Do not claim convergence, reduce the domain or invent a local replacement to force closure.
New functionality unrelated to these obligations remains outside this convergence pass.

### Remaining workstreams as a dependency graph

The executable DAG is defined by the unchecked items below, not by the workstream table or section order.
Each item begins with a unique stable mathematical ID and a **Needs** list of immediate unfinished prerequisites.
`A` in `B`'s Needs means the edge `A -> B`: deliver A's required output before completing B. `none` means no unfinished queue prerequisite, not no mathematical foundations.
Existing constructions and external input contracts remain in the item's body; inspect them at selection.
All listed prerequisites are conjunctive.

Keep this one edge source.
Do not maintain another hand-written graph, status table or dependency registry.
A visualization, if needed, is generated from the items.
Cross-references explain requirements; they do not create extra edges.
If prose requires an unfinished output, reflect it in Needs or explicitly place the mutually dependent obligations in one coherent node.
Do not conceal cycles behind words such as "with", "later", or "integration".

Select a ready immediate-priority repair first, including any actual unfinished prerequisite explicitly added to its Needs list.
Otherwise select a node with no remaining prerequisites in the earliest unfinished milestone, subject to the existing geometry priority.
Apply `DEV-61` to foreign edits or reservations; do not create a claim layer.
Priority is a preference among ready nodes, not an edge.
File conflicts, shared owners, and related mathematical subjects are not dependency edges either.
Completion does not block ordinary geometry that does not use it; an unrelated arithmetic gap does not block geometry.
Repair a newly discovered prerequisite at its owner and record the actual dependency before extending its consumer.

An edge names the output described by its prerequisite's acceptance contract.
When only an independently deliverable part is needed, split that concrete output into its own node, transfer its obligations intact, and redirect only the affected edges.
Do not force a consumer to await an entire broad workstream.
Do not remove an edge because its prerequisite is inconvenient, deferred, or merely represented by a class.
General module products and equalizers are shared inputs; diagram specialization and completion consume those constructions with their own defining maps.
The general construction does not wait for completion's implementation.

Before committing a queue change, check that every checkbox has exactly one ID and one Needs list, IDs are unique, all references resolve, and there is no self-edge or cycle.
M1 source nodes must feed `architecture-remediation` and its usability session.
Every later required node must reach its milestone acceptance node.
The explicit milestone gate edges keep feature growth after frozen-API acceptance.
Once the daily-core execution phase begins, newly exposed repairs feed the still-open acceptance or audit node that found them, whose acceptance includes re-execution of affected proof.
Do not resurrect closed phase nodes or restart the source-phase execution suspension.
The milestone acceptance nodes form the required delivery chain.
No required or terminal node may depend on an optional node.
Optional work must name its concrete consumer and dependencies before implementation; a required engine repair belongs in the required consumer's dependency path, never in the optional branch.

Remove a delivered node and its incoming/outgoing edge references in the same queue transaction, after inspecting the delivered output.
Preserve unfinished residue under its ID, or split it without dropping any obligation.
An absent ID is never an implicit completion record: dangling references are errors to reconcile against source and git evidence.
Keep completed history in commits.
Repairs and re-execution within terminal verification do not create a back-edge to an earlier terminal node.
New failure-specific work becomes a prerequisite of the still-open terminal repair or final-verification node, with the required re-execution in its acceptance.
Preserve the phase-T execution rules.

## M1 — Daily mathematical work

Repair the existing public construction routes and inherited methods before proving the daily core.
Placement and engine audits cover the existing preamble; the exercise core tests mathematically useful composed pathways.

- [ ] **`effective-categorical-constructions`**. **Needs:** none.
  **Priority:** one.
  **Owner and delta:** the common categorical constructors and their group, module and set owners.
  Deliver effective constructions as actual objects in their mathematical categories, with defining data, structural maps and universal factorizations.
  The [source audit](docs/preamble-expressive-power.md) identifies supplied constructions and the observed gaps; preserve the supplied module image factorizations and other existing cases.
  **Required construction family:**

  - Image factorizations `A ->> im(f) -> B`, with the image an actual subgroup or submodule, its inclusion and the induced surjection.
    Known source generators supply image generators; selected finite presentations supply actual generators and relations where the image is finitely presented.
    Execute under T `tests/groups/test_products_of_infinite_groups.sage::test_images_of_morphisms_out_of_finite_groups_are_placed_finite` (the image of a morphism out of a finite group is placed finite).

  - Finite products and coproducts of finitely generated and finitely presented groups and modules, with projections, injections and universal maps.
    Include empty diagrams and infinite groups with chosen finite presentations.
    Preserve the general module product construction.
    The group product owner realizes every finite family of groups on families of components (`OwnedGroups._componentwise_product_construction`, source delivered 2026-10-16 and executed on `<s> x <s>` and `O(<1> + <-2>) x <s>`); finite permutation and finitely presented families keep the GAP route.
    Presentations of products of finitely presented groups remain with this item.

  - Equalizers, coequalizers, kernels, cokernels and quotients, with their inclusions or quotient maps and universal factorizations.
    Compose them into finite diagram limits and colimits, pullback cones and pushout cocones at the shared owner.
    Set quotients must admit infinite relation diagrams, including those with finite quotients; class sets compose these general quotient maps.

  - Correct category placement and transport of preserved structure through the same construction.
    Retain actual actions, morphisms, functors and embedded subobjects as defining data.
    The `StabilizerSubgroups` action and the restriction of its actual action functor along the subgroup inclusion are now represented by composition `BH -> BG -> C`; the corresponding independent equations remain acceptance obligations for terminal T. The ideal-subobject join/meet structure is now source-implemented through the common module-subobject owner: the commutative-ideal computation specialization retains its inclusion and ideal data without overriding the public join or meet operations.
    The associated ring and module source specimens remain subject to terminal-T execution.

  - Computed group generating data as mathematical families and generating epimorphisms, and chosen preimages as actual sections in sets.
    These outputs must compose with the existing subgroup inclusions and group morphisms.
    **Hypotheses and computation:** retain the ambient category and state the closure hypotheses that place a result in its finitely generated or finitely presented subcategory.
    Read each formal construction at `lean-categories`; request missing mathematics there and park the affected consumer.
    Integrate maintained computations privately at the common construction owner, with their exact input data and effective hypotheses.
    Specializations inherit or compose that owner and preserve its maps.
    **Closure specimens:** products and free products of infinite finitely presented groups carry their canonical maps; a noninjective group map factors through its image subgroup; the cokernel of multiplication by two on `ZZ` is `ZZ/2` with its quotient map.
    For `R = k[x,y]`, the map `R^2 -> R`, `(a,b) -> ax+by`, has image the ideal `(x,y)`, kernel generated by `(-y,x)` and cokernel `R/(x,y)`, with the defining maps and preserved ideal structure.
    Empty products and coproducts give the zero module in finitely generated and finitely presented module categories.
    The set coequalizer of `id_ZZ` and `n -> n+2` has its parity projection and universal factorization.
    Sections satisfy their right-inverse equation; generating epimorphisms land in the computed subgroup; a stabilizer's defining action can be restricted along its inclusion.
    **Acceptance:** independent mathematical assertions establish these objects, maps, equations and category memberships at their formal owners and in the permanent leaf-agnostic `lean-cas-dsl` suite.
    Source closure includes the affected consumer routes and feeds `architecture-remediation`; execution follows the existing M1 and terminal-T rules.

- [ ] **`placement-audit`**. **Needs:** `infinite-index-additive-product-placement`. **Mathematical objective and scope:** globally verify that every introduced public operation and morphism in the live authored category graph is defined at its mathematically weakest sufficient structure, inherits through the actual category/Mor graph, and preserves defining maps, source, selected structure, undecidable properties and former computable cases.
  Under `DEV-58` this is source-only; terminal execution and mathematical exercises remain required at phase T. The category-owner checkboxes were an invalid administrative work decomposition and are retired, **not** declared mathematically complete.
  Earlier real source fixes remain in Git history.
  **Open mathematical prerequisite — `general-minimal-prime-locus`:** The `QuotientRings` category admits non-Noetherian sources, but its `minimal_primes()` and `irreducible_components()` construct `FiniteOrderedSets()` by enumerating `minimal_associated_primes()` of an engine ideal.
  This is false in general.
  The prime spectrum already supplies the specialization relation, but `CommutativeIdeals(R)` currently represents ideals by finite generating families, whereas a general prime ideal of a non-Noetherian ring need not be finitely generated.
  Repair the ideal/subobject owner so all ideals can be represented by their actual membership condition, retain finitely generated ideal presentations as an algorithmic specialization, and make the minimal-prime locus the points minimal under specialization.
  Its irreducible components are the closures of those generic points.
  In a Noetherian case, select the existing finite algorithm without confusing it with the mathematical domain.
  **Acceptance:** For `A = product_{n in NN} F_2`, distinct coordinate-projection kernels are distinct minimal prime ideals and yield distinct irreducible components; no finite placement is asserted.
  For `k[x,y]/(xy)`, the two minimal primes are `(x)` and `(y)` and the two components are their closures, with the finite realization still selected.
  This prerequisite is a genuine mathematical representation change, not permission to reject non-Noetherian inputs or define minimality by a finite search.
  **Inspection surface:** use the opt-in [architecture inspection recipes](docs/architecture-inspection.md) to choose source and live slices, constructor/call evidence, repeated introductions and private-access candidates.
  These tools support mathematical review; their output is not an acceptance gate or a substitute for the category definitions and construction trace.
  **Audit by mathematical invariants, not rows:** derive the actual declared category poset, method introductions, common ancestors, overlaps and Mor inheritance with the existing source/architecture inspection instruments ([docs/architecture-inspection.md](docs/architecture-inspection.md)). Group occurrences by the operation's mathematical definition and data/hypotheses, including incomparable categories, and investigate the shared operation, category relations and actual dependent consumers as one problem.
  The inspection tool detects candidates; the mathematical definition, not the method's currently implemented cases, decides placement.
  A sound category with no discovered fault requires no TODO edit, checked box, commit, record or replacement pseudo-task.
  Newly established defects are repaired at the shared owner; create a separate DAG node only for a real independent mathematical dependency, not for a review.

  **Owner and delta:** every public object and element operation introduced on each owned category, judged by the `CAT-05` placement test: an operation introduced on `C` is misplaced when it is well-defined on a supercategory of `C`, and moves to `max W_f` over the up-set `U_C = {D > C}`. Include arrow operations and inspect the delivered Mor-category inheritance: an arrow operation can move only to an arrow type that the arrow types below inherit.
  At its home an operation decides computability in one `case`/`match` on categorical containment: each case with a known algorithm routes to it, and the final `case _` asserts, naming the missing algorithm (`CAT-01`; AGENTS.md, *Abstract contracts are distinct from partial algorithms*). An operation placed low because only there can it be computed is the commonest misplacement.
  The group operations `conjugacy_classes`, `conjugacy_class`, `conjugation_g_set`, `left_cosets` and `right_cosets` have already moved to `OwnedGroups.ParentMethods` (`categories/group/groups.py`), with finite-group computation selected at that owner.
  Do not move these again; audit the remaining operations and their arrow owners.
  **Global correctness test:** for each distinct mathematical operation, derive the weakest category or legitimate incomparable domains from the *actual* category definitions and all relevant up-sets, then repair any false method owner, missing join, misplaced arrow implementation, missing inherited Mor arrow, inconsistent algorithm applicability, or lost legitimate input.
  Investigate related operations and consumer paths together, not by alphabetical category.
  A move to a weaker owner must retain a valid outside-old-category witness; a stricter actual hypothesis needs a separating counterexample.
  Preserve all existing algorithms as explicitly selected applicable cases; otherwise raise the truthful named missing-computation assertion, not a false negative.
  No result is accepted solely from a mechanical detector, a source pass, or a fraction of inspected categories.

  **Retained mathematical counterexamples and unresolved common-owner defects (not audit subrows):**

  - **Universal algebra and scalar restrictions:** the genuine infinite-index indexed-additive-monoid product is the prerequisite above; an opaque callback or finite sample is not a supplied categorical functor.
    A module coproduct is not necessarily a coproduct in a stronger algebra theory; retain the commutative-unital tensor supplier and the actual algebra maps.
    Freeness and projectivity depend on the associative versus commutative algebra theory: `QQ[x,y]` is not projective relative to the abelianization `QQ<x,y> -> QQ[x,y]`, and `T_ZZ(ZZ/2)` is not projective relative to `ZZ<x> -> T_ZZ(ZZ/2)`. A generating module may yield actual projectivity in its own theory without proving stronger projectivity; preserve generator/extension maps and property qualifiers.
    Restricted-scalar algebras retain the literal coefficient structure map, multiplication and unit even where the selected commutative-polynomial finite-presentation transport does not apply to an associative algebra.
    For Kähler differentials, retain the universal derivation of the actual `R -> A`; an arbitrary index set `I` requires `Omega^1_(R[x_i : i in I]/R) = direct_sum_(i in I) R[x_i] dx_i`, not a fabricated finite frame.
    Unknown presentation finiteness reaches its named computation assertion.

  - **Modules and selected computations:** for a left `R`-module the scalar-action map lands in `End_Ab(U(M))`, not necessarily `End_R(M)`: left multiplication by `E12` on regular `R=M_2(QQ)` does not commute with left multiplication by `E21`. Correct the existing general annihilator formulas.
    A finite coefficient `R`-frame of an `R[G]`-module is not a complete `R[G]`-relation presentation: a trivial `C2` action has relations `(g-1)e_i`. Preserve the represented coefficient action and the true selected-relation frontier rather than an empty or incomplete relation map.
    For a direct `Zmod(4)` module, the kernel of multiplication by `2` is `2R`, neither zero nor a free rank-one module; the Lie-center specimen `R h direct_sum R e` with `[h,e]=2e` requires `2L` with its actual inclusion.
    Complete the exact coefficient-presentation kernel supplier or retain the named computation assertion, not a false kernel.

  - **Morphism categories and formed arrows:** categorical `FormModules.Mono` cannot be defined by injectivity of only its first component: on a zero-form `QQ`-line, `m=(id,0)` equalizes distinct pairs `(id,0)` and `(id,id)`. Reconcile both components, actual value-module entry and composition, preserving the existing valid formed-pair laws.
    Direct `MorCategories().Mor(H,K)` must use the inherited `Cat.object` endpoints and actual functor/natural-transformation carriers rather than incompatible raw fixed-Mor keys.
    `SliceMor` on an arrow of `C=Modules(ZZ)` must actually initialize the inherited `C`-arrow and its linear-map operations: the identity triangle on a rank-one free module over zero is a separating specimen.
    Selected matrix-endomorphism Mor arrows are the existing unital multiplicative algebra arrows over the true centre, not an unselected legacy module-arrow implementation; preserve the proper unit and scalar laws.

  - **Multiplicative laws and general predicates:** the integer multiplicative submonoid generated by `2` contains `8` and excludes `6`; the factor `<4> -> <2> -> ZZ` fixes `4` and requires actual multiplicative membership, not the unrelated additive-generation supplier.
    Reconcile its selected public construction and generator-power computation.
    Public set cardinality remains at the genuine common owner, preserving unknown finite-predicate membership and cardinality.
    General commutative-ring prime/minimal-prime/irreducible-component loci remain defined for arbitrary ideal subsets without pretending finite enumeration; preserve nonfinite ideal, normalization and coefficient frontiers after the selected Noetherian/finite cases.
    Correct any source reference that claims `ZZ` separates group from monoid finite generation: a finite group generating set `S` produces the finite monoid generating set `S union S^(-1)`, and `ZZ` is monoid-generated by `1,-1`. Distinguish existence from an independently chosen generating family.
    The prior implementation commits retain their delivered portions of these cases.
    No former owner checkbox establishes completion of a retained counterexample, supplier, universal property, Mor-inheritance law or phase-T execution.

  **Acceptance:** reconcile the *whole live mathematical operation and Mor graph*, repair every evidenced violation at its correct owner, and preserve existing and extensible cases with source-backed separating specimens; leave actual computational proof and independent meaningful-method coverage for phase T and `core-usability-session`. No number of reviewed/closed categories, mandatory audit receipt, or checklist is a completion condition.
  Only verified mathematical behavior and sound architectural invariants close this objective.

  **Extension contract:** place the mathematical operation at the weakest sufficient structure; keep its signature, defining maps and existing computable cases usable as new cases arrive.
  Use category-aware `match`/`case`, specialization, or an owner-local algorithm registry with explicit applicability and precedence.
  Registration must not make a general category import or enumerate its descendants.
  Overlapping cases must select a mathematically compatible implementation.
  A new backend or case adds capability through this extension point; it must not narrow the old domain or replace inherited semantics.
  A substantial refactor carries an explicit contract change and the affected mathematical proof.

- [x] **`finite-predicate-subsets-retain-undecided-membership`**. **Needs:** none.
  **Closed source piece (2026-10-10):** a finite predicate subset is constructed in FiniteSets without an enumeration when a predicate value is undecided.
  Its owned membership returns that proposition.
  Its actual inclusion and a composite of retained subset inclusions preserve the exact source/image, and finite-subset admission uses finiteness rather than an exact count.
  Finite endpoint bounds construct the required Mor objects without counting the predicate subset; fully decided filters retain their ordered enumeration.
  These are the named closure assertions, traced through the construction and its actual consumers; execution remains in T under DEV-58. **Remainder retained here:** optional exact-cardinality transport for general nonenumerated image/module producers still needs reconciliation with public value overrides.
  The classifier retains the established cardinal bound when no optional size is supplied.
  That broader supplied-size compatibility work is retained in this existing node for placement-audit; it is not another prerequisite to the closed finite-predicate/inclusion piece.
  **Owner and delta:** the set predicate-subset construction retains a subset of a finite universe as finite even when membership is a proposition that is not decided.
  Retain the actual universe, predicate and inclusion without claiming a chosen enumeration or cardinality.
  Decided predicates retain the existing finite ordered filter.
  The owned membership interface preserves propositions; constructing or using the subset must not force its predicate to a boolean.
  **Closure assertions:** the support of a finite vector with an undecided coefficient is a finite predicate subset of the actual basis labels.
  Membership remains the coefficient-nonzero proposition; the ambient inclusion and decided finite subset cases retain their exact maps.

- [x] **`free-module-coordinates-preserve-undecided-scalar-equality`**. **Needs:** `finite-predicate-subsets-retain-undecided-membership`. **Closed source piece (2026-10-10):** the finite containing coefficient family now survives free and presented coordinate ingress, addition and scalar multiplication.
  Equality is a conjunction and inequality its negation; exact support is the finite predicate subset at the set owner.
  Framing, linear-map evaluation, relation transport, biproduct/tensor maps and localization consume the selected coefficient family without enumerating an undecided support.
  The remaining dual-map transpose, orthogonal summand embedding and scalar-extension unit consumers now obey the same rule: discard only proved-zero coefficients and transport the retained finite coordinate family.
  The actual quotient-ideal inclusion uses its exact source presentation: lift the chosen generators, adjoin the defining ideal relations, project the source kernel, and retain the resulting presented ideal and inclusion.
  The polynomial presentation adapter uses a global order on the actual coefficient cover.
  Localized-module equality short-circuits only on proved equalities and preserves undecided finite-orbit comparisons.
  These changes close the named source assertions; their execution stays under T under DEV-58. **Owner and delta:** framed free vectors retain an explicitly finite coordinate family containing their support even when scalar equality is undecided.
  Remove only proved-zero coefficients; addition, scaling, coordinate ingress and the actual morphism-evaluation consumers use that finite containing family.
  Equality and inequality use conjunction and negation.
  Exact support uses its nonzero predicate at the set owner.
  Apply the same distinction to the corresponding presented-module coordinate ingress and actual quotient-ideal inclusion consumer.
  **Closure assertions:** quotient coefficients with undecided equality construct, add and scale finite vectors and presented ideal elements without boolean coercion.
  Equality and inequality retain propositions.
  Decided integer, finite-residue, native polynomial and exact localized examples retain their existing values, supports and parent identities.

- [x] **`normalization-quotient-coefficient-dimension`**. **Needs:** none.
  **Closed source implementation (2026-10-10):** the chosen finite-presentation module owner now caches the dimension and optional actual coefficient-field basis along the retained map.
  It shares exact coefficient lifting and all lifted relations, including every coefficient-ideal relation in every free coordinate, with the existing polynomial algorithms.
  A global standard basis supplies the finite monomial images and inverse coordinates; a missing leading component or infinite staircase retains aleph0 without a finite framing.
  The restriction constructor retains the module, map and result, and the existing finite scalar-ring basis route remains first for the quadratic tower.
  The local-length consumer now reuses this same cached dimension.
  The selected field action is checked as a map, not inferred from the field's identity.
  Zero-variable polynomial covers add no new computation; their existing field/scalar-basis route remains in place.
  The closure assertions below are established at source level and retained for execution under T; no Sage execution is claimed.
  **Owner and delta:** restriction of scalars for the actual normalization quotient module along its retained coefficient map must not require the whole affine ring to be finite over that field.
  Use the module's exact polynomial presentation to select its finite standard-monomial basis and coordinate realization when finite dimensional, and retain infinite dimension otherwise.
  Share exact coefficient lifting and relation construction with the module owner's existing polynomial algorithms.
  A computed delta integer does not supply a basis or a coefficient action.
  **Closure assertions:** for the cusp over a field k, the actual normalization quotient restricts to a one-dimensional k-vector space, with its class of t as basis; after the selected quadratic k/QQ restriction it has dimension two.
  A positive-dimensional quotient module has infinite dimension, and no finite presentation over the coefficient field is claimed for it.

- [x] **`localized-quotient-invariants-use-exact-ideals`**. **Needs:** `free-module-coordinates-preserve-undecided-scalar-equality`. **Closed source piece (2026-10-10):** the named finite integer quotients, their canonical comparisons, and the reduced localized affine component/total-quotient assertions are now supplied by exact source-ideal constructions.
  The finite comparison uses the S-saturated contraction and its actual fraction inverse; it retains the exact quotient parent.
  Nonfinite quotient ideals retain their chosen-generator relation kernel and actual module inclusion.
  Source units now descend with their inverse even without a finite comparison, and the nonunit converse is used only for a proved proper quotient of a local source.
  The exact-ideal and map equations below, with their source correspondence in HANDOFF.md, close this delivered piece; execution remains in T under DEV-58. **Remainder retained here:** general nonfinite dimension, exact cardinality and normality computations outside the supplied cases, and quotient-unit inverses not covered by a native model, finite comparison or source-unit lift, still require their own algorithms.
  The existing proposition/value frontiers are not completion evidence for that remainder.
  Self-realized quotient values now reach the dimension owner's explicit frontier without recursive engine fallback, and nested exact quotient reducedness uses the retained ideal radical.
  This remainder stays inside this node; it is not a newly filed prerequisite.
  **Owner and delta:** `CommutativeIdeals` for ideals of a selected localization and `QuotientRings` for their quotients.
  A source localization can be computed inside a larger fraction field, where a proper ideal becomes the unit ideal.
  Retain and use the actual source ideal, multiplicative system and extension/contraction maps for characteristic, reducedness, primality, maximality, dimension, finite cardinality, unit inverses and finite minimal-prime/component computations of the quotient.
  The general prime/component loci remain available while no exact finite realization is supplied.
  An undecided predicate stays a proposition; an unavailable value algorithm reaches its owner frontier.
  Neither is a completion of this node.
  **Current source boundary:** exact localized-ideal contraction and radical transport are implemented.
  `LocalizationRings` retains the canonical injection from the contracted quotient and, when that quotient is finite, its explicit inverse pair in the owned ring core.
  The original quotient keeps its source, defining ideal and projection while its private computation crossings use that comparison.
  Characteristic uses the injection; cardinality, dimension, unit inverses and normality use the finite isomorphism.
  Field/domain/reducedness use the actual ideal, and finite minimal/associated/primary families transport through owned source and cover operations.
  Exact-result dispatchers retain undecided predicates and assertion frontiers.
  The finite total-quotient map is the identity, including for nonreduced rings.
  For reduced nonfinite localized quotients, the total-quotient map now composes the contracted quotient's retained map through the actual localization; its component rings remain the actual localized quotients.
  The localization universal map uses its owned fraction formula without demanding a morphism from a larger field model.
  Sum, product, finite intersection, colon, saturation and powers now transport through retained source ideals, including nested localizations; quotient-cover colon and saturation use the owned cover algorithms.
  The exact integer polynomial radical, primary-decomposition, colon and saturation cases remain supported by their maintained algorithms.
  Presentation-owned ideals of nonfinite localized quotients now retain the source preimage, the chosen-generator relation kernel and the actual regular-module inclusion; recursive quotient/localization sources reuse their existing exact owners.
  Quotient ideal membership, equality, arithmetic, radicals and finite prime families use that source ideal.
  The correspondence in HANDOFF.md covers the named integer and reduced affine cases; the unsupplied general invariant algorithms remain the remainder recorded in this node.
  Preserve actual parents and do not invent a stronger category from a computed backend answer.
  **Closure assertions:** for `A = ZZ.localize_at_prime(3)`, `A/(3)` has characteristic and cardinality three, Krull dimension zero, one minimal prime/component, is a field and is reduced and normal; its canonical total-quotient map is an isomorphism.
  `A/(9)` has characteristic and cardinality nine, is not a field, domain, reduced or normal, and the class of three is nonzero with square zero.
  The class of two has its inverse in that exact quotient.
  The unit-ideal quotient has one element and characteristic one.
  Retain the canonical comparison with `ZZ/(3)` and `ZZ/(9)`, and the finite-generated case `ZZ[1/2]/(3)`. A localized reduced two-component affine ring keeps the surviving components and the exact total-quotient injection.
  These are unexecuted mathematical expectations, independent of any consumer repository.

- [x] **`normalization-extensions-retain-coefficients`**. **Needs:** `normalization-quotient-coefficient-dimension`. **Closed finite affine source piece (2026-10-10):** the four coefficient-independent operations now belong to commutative rings, while delta belongs to the existing commutative unital algebra owner and uses the retained k->A map, optionally followed by an actual field restriction F->k. The selected affine producer normalizes sqrt(I) in the original polynomial cover and retains A=P/I, its reduction map, the reduced normalization map, their composite, the component maps, N, eta and M=coker(eta).
  Conductor is Ann_A(M), and delta is the dimension of the actual restricted module; native diagnostics are not their mathematical values.
  Proved normal affine inputs retain A itself and its identity map with a coherent realization of the same N. Finite symmetric algebras over a field supply their identity normalization through their existing owner, and the zero ring has its empty component family.
  Original reducedness stays separate from M=0, so dual numbers have reduction delta zero but are not normal.
  All original named affine assertions below remain under T, without a runtime acceptance claim.
  **Closed finite field-tower remainder:** an already represented vector-space dimension now propagates through an actual field map F->k when the field owner supplies its selected finite basis along that map.
  The existing cardinal owner multiplies dim_k(V) by that basis rank.
  The construction retains V, its earlier scalar map, the new field map and selected scalar basis, while finite framing still requires a finite frame of V. Thus the cusp-cylinder coefficient quotient remains dimension aleph0 after a quadratic QQ->k restriction and receives no finite framing.
  No new category, computation hook or prerequisite node is introduced; runtime assertions remain under T. **Closed finite-localization source piece:** for a finite element-generated localization L=S^-1 A whose source retains a finitely presented normalization module, an ordered finite component family and decided component-survival predicates, the localization owner retains the actual product of surviving localized components, B->B_S, the reduction factorization, the exact coefficient map and transported numerator families.
  The existing module-localization functor supplies N_S, eta_S with literal source L_regular, and the retained regular-source and cokernel comparison isomorphisms.
  The module owner transports Ann_A(M) for a finite source, giving the public conductor in the actual L; a proved-zero restriction has coefficient dimension zero without a framing.
  Normality reads L's reducedness and the actual localized cokernel separately.
  Sources: Stacks [localization of integral closure](https://stacks.math.columbia.edu/tag/0307) and [finite annihilator base change](https://stacks.math.columbia.edu/tag/07T8). Source review is complete for this piece; its mathematical assertions remain under T. **Closed localized coefficient-presentation piece:** an admitted first-level finite-generator localization now supplies its existing inverse-variable quotient P[u]/(I,u_i f_i-1) through the ring owner's declared exact coefficient hooks.
  The shared scalar-restriction and preimage routines consume that same owned cover, defining ideal and lift/descent maps; the actual supplied coefficient map is still checked against the descended coefficient inclusion.
  The decoder's shape predicate is shared without changing its precedence, evaluation or fallback.
  For the cusp localized at x-1, the cokernel reduces to k[u]/(-u-1), so the retained coefficient dimension is one; the actual quadratic field restriction gives two.
  The existing eta_S preimage solver distinguishes x/(x-1) mapping to t^2/(t^2-1) from the missing preimage of t. At x it supplies y/x as a preimage of t. Source review covers the selected route, with execution still under T. **Remainder retained inside this node:** literal identity retargeting for a proved-normal localization needs coherent computed maps from the old normalization model; eta_S.lift alone does not provide arbitrary B_model coordinates in N_S. Flattened localization towers, alternate decoder layouts and all-unit source-engine reuse remain outside the newly selected coefficient-presentation regime.
  General nonfinite normalization, non-enumerated or nonfinite localization systems, uncomputed component survival or finite normalization modules, general component selection, and coefficient actions not supplied through the retained field tower retain their algorithm obligations.
  Finite-component data never imply finite normalization.
  The next source work climbs back to the remaining placement-audit category passes; no new prerequisite node is filed.
  **Delivered finite normalization module:** the selected affine packet now retains the finite presented A-module N realizing the existing normalization B, its actual realization into Res_nu(B), the single diagonal map eta:A_regular->N, its cokernel M=B/image(A), the exact coefficient map k->P->A, component numerator families and the unital component projections.
  The numerator generator order, final denominator and ordered normalization-map images are read polynomial by polynomial, avoiding ideal normalization.
  Component numerator kernels and exact division use the shared polynomial module owners already delivered.
  The module-specific coefficient restriction is now closed at its existing dependency.
  The five public operations now consume those retained data at their mathematical owners; raw delta and native conductor remain private diagnostics.
  No execution is claimed.
  **Owner and delta:** supply the mathematical owner for a retained normalization extension and its coefficient action, then move the five remaining quotient introductions together: `normalization`, `normalization_map`, `normalization_components`, `conductor_ideal`, and `delta_invariant`. Keep the selected finite affine computation packet and all its existing consumers.
  Its selected affine source is a quotient of a finite symmetric algebra over an actual field `k`, with the stated reduction convention for nonreduced input; the chosen field map and quotient presentation are defining data.
  A bare commutative ring or arbitrary quotient presentation does not choose `k`. **Full contract:** state the normalization convention and its hypotheses, including the distinction between integral closure in the total quotient ring and normalization after reduction.
  General normalization need not be finite; the current finite affine case must not turn that computation hypothesis into a general finiteness assertion.
  Retain the exact ring extension, component domains, component maps and conductor as an ideal of the original ring, computed as the annihilator of the normalization quotient.
  Define delta as `dim_k(B/A)` for that actual coefficient action, retaining infinite dimension when appropriate.
  Choose the highest category supplying these data and route the existing Singular adapter there through a declared computation contract.
  Normality itself has already moved to commutative rings with its local-normal-domain definition; it is not a synonym for a delta calculation without this data.
  Sources: Stacks [normal rings](https://stacks.math.columbia.edu/tag/037B) and [normalization with finitely many components](https://stacks.math.columbia.edu/tag/035P). **Closure assertions:** a normal affine line has its identity normalization, unit conductor and delta zero.
  The cusp `k[t^2,t^3]` normalizes to `k[t]`, with its exact inclusion, conductor `(t^2,t^3)` and delta one over `k`. For a quadratic field `k/QQ`, the same normalization quotient has dimension two after restriction to `QQ`; retaining only the underlying ring cannot identify these two delta values.
  Reduced multiple-component examples retain each component map and their common normalization target.
  Nonreduced input follows the explicitly chosen reduction convention instead of silently claiming an injective normalization map.
  A nonfinite general normalization is not placed in finite algebras.

- [ ] **`infinite-index-additive-product-placement`**. **Needs:** none.
  **Owner and delta:** An indexed family of additive monoids has a pointwise additive-monoid product for any set-valued index, not only a finite one.
  The current `CartesianProductsOfSets` construction selects `CartesianProductsOfAdditiveMonoids` only when it can inspect every factor of a provably finite index set.
  The opaque callback `indexed_family(NN, lambda i: A)` for a fixed additive monoid `A` yields a product outside both `CartesianProductsOfAdditiveMonoids()` and `AdditiveMonoids()` (focused Sage, 2026-10-10). The mathematically selected constant family `indexed_family(NN, A)` now places the product and its additive projections correctly (focused Sage, 2026-10-10). For nonconstant infinite families, an opaque callback and a declared value category are not a categorical functor: the initial attempted transport was rejected by the evidence-firewall regression (2026-10-10). The prior positive nonconstant specimen used an unchecked `_DiscreteDiagram` from a callback, whose codomain assertion was not verified; this path is now rejected (2026-10-10). A concrete nonconstant infinite family is now obtained by precomposing a finite, pointwise-validated two-object diagram with the parity functor on `NN` (focused Sage, 2026-10-10); arbitrary infinite value families without a mathematically justified functor remain unsupported.
  Do not admit category claims from callback metadata; the supplied functor itself must be established at its formal mathematical owner before counting this as independent acceptance.
  Do not guess from a finite sample or enumerate the infinite index.
  **Closure:** the constant `NN`-indexed additive-monoid family has the correct product placement, its pointwise zero and addition on nonconstant sections, and projections preserving them; mixed nonmonoid families do not acquire the placement.
  This node is a prerequisite for the corresponding set-family portion of `placement-audit`.

- [ ] **`engine-wiring-audit`**. **Needs:** none.
  **Owner and delta:** every owned construction that computes, itself, behaviour a maintained engine provides, starting with the set layer (`categories/sets/`): membership, position and order of finite sets, images, products, coproducts, power sets and function sets, as tabulated in [COMPLAINTS.md](COMPLAINTS.md#set-theoretic-behaviour-is-re-implemented-instead-of-wired-to-a-set-engine), then the whole preamble.
  **Invariants:** public mathematics stays owned; the computation behind it is the engine's, reached privately at its owner (`OWN-06`). A membership decision follows the set's definition -- predicate, identity of listed points, inverse of an image -- and never searches an enumeration.
  In particular, a filtered ordered set retains its defining universe and predicate; its selected point tuple is a ranking cache, not a substitute membership test.
  An enumeration is a chosen bijection from an ordinal, separate from membership.
  In an indexed family's memoized value selection, undecidable equality of two presented labels must not become either a proof of inequality or a `ValueError`: only identity or decided equality may reuse a cached value; an unresolved comparison leaves the newly selected value separate.
  Repair the indexed-family cache consumer of this invariant at its existing owner before claiming its finite/infinite set-family constructions.
  No owned code re-implements what Sage, GAP, SymPy, PARI or the Python standard library computes, unless the engine lacks it, which is then recorded in `TRAPS.md` with the measurement.
  **Coverage:** survey the preamble once for owned code whose body is a general algorithm -- loops that search, compare element by element, enumerate to decide, or rebuild an object to read one value -- and map each to the engine routine that computes it or to the recorded reason there is none.
  The profiled sites of 2026-09-23 are the first evidence, not the population.
  **Closure specimens:** membership of a point in a finite set of SR symbols, an image, a product and a power set answered without comparing against every point; a rank-16 diagonal lattice built in time linear in its Gram entries; each audited family's route read from its public entry to the engine call.

- [ ] **`group-categories-defined-by-data`**. **Needs:** none.
  **Owner and delta:** `categories/group/groups.py`. Source delivered: `SymmetricGroups()(Omega)`, `GeneralLinearGroups()(R, n)`, `FreeGroupQuotients()(F, R)` and `CoxeterGroups()(m)` are categories applied to data (`CAT-28`); one datum gives one object whichever route builds it (`Groups.S`, `Groups.GL`, `Groups.Coxeter` included), with the groups as its ambient category; the first three categories present the arrows induced by morphisms of the data (bijections, ring maps, maps of presentations), asked explicitly as `SymmetricGroups().Mor(A, B)` and so on; `CoxeterGroups()` constructs through `FreeGroupQuotients()` and states no arrows of its own; the `Arithmetic` axiom is replaced by `Subgroups(G).is_arithmetic_group()` for `G` a general linear group, with `Groups.SL(n, ZZ)` the integral points inside `GL_n(QQ)`. `Groups.GL(n, ZZ)` is not yet the integral points of `GL_n` inside `GL_n(QQ)`: it is `GeneralLinearGroups()(ZZ, n)`, a second construction of one group, and is not answered by `is_arithmetic_group`; making it a subgroup changes the general-linear route and is owed with this node.
  The Coxeter finite-type theorem (Humphreys 6.4) is cited without an opened source (`_coxeter_matrix_type`); the citation is owed.
  Remaining: execution under terminal T, and the `lean-categories` requests in [COMPLAINTS.md](COMPLAINTS.md) (symmetric groups, `GL_n`, arithmetic subgroups, morphisms of Coxeter data), which run beside it.
  `remediate/groups` (`bbce862e3`, deleted 2026-09-25) drafted these and was rejected because it replaced working catalogue entries with assertions, and because it gave a number field the automorphism group of the original field as its Galois group.
  **Closure:** `SymmetricGroups()(Sets.Δ[2])` has order 6; `GeneralLinearGroups()(GF(2), 2)` has order 6 and is isomorphic to it; `FreeGroupQuotients()(F_2, {a^2, b^3, (ab)^2})` has order 6; `CoxeterGroups()` of the `A_2` matrix is that same group; `Groups.SL(2, ZZ)` is a subgroup of `GL_2(QQ)` and `is_arithmetic_group()` is `True`; the bijection `Δ[2] -> {a, b, c}` induces an arrow of `SymmetricGroups().Mor(Sym(Δ[2]), Sym({a, b, c}))`, `SymmetricGroups().Mor(A, A)` has 6 arrows while `A.Mor(A)` has 10, and `Groups.S(n)` is `SymmetricGroups()` applied to its point set; reduction `ZZ -> GF(2)` induces `GL_2(ZZ) -> GL_2(GF(2))`; the swap `a <-> b` induces an automorphism of `<a, b | a^2, b^2, (ab)^3>` (`tests/groups/test_free_and_catalogued_groups.sage`, `test_arithmetic_finite_generation_archive.sage`).

- [ ] **`function-spaces-are-subobjects-of-mor`**. **Needs:** `the-real-line-is-a-smooth-manifold`. **Owner and delta:** `categories/functions/real_functions.py`, under `CON-17`. Source delivered: `C(k, X, Y)`, `Lp(p, X, Y)` and `ell(p, X, Y)` are condition submodules of `Y.function_module(X)` (`modules/general_modules.py`) on `Sets().Mor(X, Y)`; a map enters through that Mor's element constructor, which reads a callable, a callable symbolic expression, or a plain symbolic expression with exactly one free variable as the formula binding it (asserting, with the variables named, otherwise); a scalar of `RR` in the unital algebra `C(k, X, RR)` is its image `r * 1` under the structure map (`Algebras.Unital.ParentMethods._element_constructor_`). `ell(p, X, RR)` is defined for any set `X`; its summation and summability decisions hold for `X = NN` and assert or return the proposition elsewhere.
  Remaining:

  - assert at `_differentiability_class` that `X` is a `C^k` manifold, and route the formula decisions of `_differentiability_condition`, `derivative` and `integral_from` on that membership instead of on `domain is RR`; waits on `the-real-line-is-a-smooth-manifold`;

  - `Lp(p, X, Y)` asserts `X = Y = RR` at the space (`_lebesgue_space`), so `L^p(X, Y)` for a measure space `X` and a normed `Y` is not constructed; and `ell(p, X, Y)` asserts `Y = RR`. Both are restrictions of the space, not of a computation; the measure on `X` and the norm on `Y` are not presented, and the remaining work starts with the trace of those notions;

  - `Algebras.Unital.ParentMethods._element_constructor_` would re-enter itself through `scalar_multiple` if an algebra's underlying additive points were elements of an owned ring containing `R` and not placed in `Modules(R)`; at T, confirm no algebra in the suite does;

  - the `lean-categories` request for the module of maps (`COMPLAINTS.md`, *Maps of a set into a module are not presented as a module*), not yet filed.
    **Closure (at T):** `x = var("x")`; `C(Infinity, RR, RR)(x**2 + 1).evaluate_at(RR(2)) == RR(5)`; `C(Infinity, RR, RR)(2)` is the constant map `t |-> 2` and equals the second derivative of `x**2 + 1`; `C(Infinity, RR, RR)(x * var("y"))` raises the assertion naming `(x, y)`; `ell(2, NN, RR).b(a, a) == 4/3` for `a(k) = 2^(-k)`, and the same pairing on `ell(2, Sets.Delta[2], RR)` raises the summation assertion; `test_smooth_functions_on_the_real_line` and every test under `tests/functions/` pass.

- [ ] **`the-real-line-is-a-smooth-manifold`**. **Needs:** none.
  **Violated statement:** `STY-49` ("use them liberally to state category membership ... on which the following derivation relies") and `OWN-03` ("the returned object has every datum required by its actual placement"): `C(k, X, Y)` is defined for a `C^k` manifold `X` and computes the calculus of `RR`, but no category it can assert contains `RR`. **Evidence:** `SmoothManifolds`, `DifferentiableManifolds` and `TopologicalManifolds` are used only in `categories/manifolds.py`, and `RR`'s category (`rings/real.py`, `ExactRealField.__init__`) has no topology; `C(Infinity, RR, RR)` therefore cannot assert its hypothesis without being rejected.
  **Policy searched:** `CAT-15`, `CAT-16` (a placement presents a formalized inclusion; Mathlib's `chartedSpaceSelf` and `modelWithCornersSelf` state that a normed space is a manifold over itself), `CAT-28` (an engine object is threaded into an existing category, and `SmoothManifolds()(1, name)` builds a new manifold, not `RR`); none provides the placement.
  **Owner and delta:** `rings/real.py` and `categories/manifolds.py`. The real field `RR`, as constructed, is also an object of `SmoothManifolds()` of dimension 1, with its identity chart, through the manifold category's construction on the data of `RR` (a placement `lean-categories` states, requested there with the Mathlib locators in `COMPLAINTS.md`, *The real line is placed in no manifold category*); its topology is that of the manifold.
  **Closure:** `RR in SmoothManifolds()` and `RR in DifferentiableManifolds()`, with manifold dimension 1; `C(Infinity, RR, RR)` asserts `RR in SmoothManifolds()` and constructs.

- [ ] **`objects-ask-the-mor-of-their-ambient-category`**. **Needs:** `native-rings-are-constructed-not-adopted`. **Owner and delta:** `A.Mor(B) := A.ambient_category().Mor(A, B)` (`ARC-07`, owner ruling 2026-10-14), asserting `B` lies in that category.
  Source delivered: `Sets.ParentMethods.ambient_category()` reads the constructing category recorded by `_object_of` and by the ring route, without the property axioms that declare no Mor family (`mor_categories._ambient_of`); the root `Mor` uses it; the re-selecting overrides are deleted.
  Remaining:

  - constructors that record no constructing category: `rings/nonnegative_reals.py` (`Parent.__init__`), `group/groups.py` (additive-group facade), `group/g_sets.py` (`Parent.__init__(category=Sets())`), `Cat` objects;

  - orders are constructed by `_order_in` (`rings/number_fields.py`) and placed in `OwnedOrders()`, but record `OwnedRings()` as their constructing category, so `OwnedOrders.ParentMethods.Mor` still selects the order Mor; recording `OwnedOrders()` (whose Mor is the embeddings `OrderMor`) requires the callers that ask an order for ring maps to a non-order (`O.Mor(K)`, `ZZ.Mor(GF(5))` in `tests/objects/test_integers.sage`) to name `OwnedRings().Mor(O, K)`, which the protected expectation does not, so the ambient of `ZZ` and of every order is the owner's to rule on;

  - module subobjects whose construction is not an `_object_of` call: `algebras/derivations.py` meets `ModuleSubobjects` into a restricted Mor parent's category;

  - `Schemes` objects are not sets, so `_scheme_mor_category` (`schemes/schemes.py`) still picks `LocallyRingedSpaces` across bases; the rule is stated at the scheme owner;

  - the `_object_of` call sites that record a computed join (listed in the commit adding `ambient_category`) are read one by one: each records the category whose constructor it is.
    **Cited violation:** `ARC-07` ("the morphisms from `A` to `B` are asked of the endpoints, `A.Mor(B)`, so the owned hook of their category chooses the object") and `CAT-21` (a diamond resolved by C3 linearization).
    **Specimen:** the involution `x -> -x` of `ZZ[x]/(x^2-2)` had parent `Mor_Ring`, and scalar extension along `ZZ -> QQ` rejected it (`functors/core.py:196`). **Closure:** at T, `tests/algebras/test_algebra_base_change_archive.sage::test_archived_algebra_base_change_carries_a_nonidentity_morphism` passes, and `A.Mor(B)` for two unital `ZZ`-algebras, two `GradedAlgebras` objects, a lattice and itself, a G-set and itself, and `ZZ`, `QQ` is the Mor of each one's constructing category.

- [ ] **`membership-replaces-dynamic-peeking`**. **Needs:** none.
  **Owner and delta:** every site in `src/dzack_research/preamble/` that the tell `rg -n 'isinstance\(|getattr\(|hasattr\(|setattr\(|\bcast\(|^\s*try:' src/dzack_research/preamble` lists outside the four exceptions of `AGENTS.md`, *Dynamic peeking is prohibited; the category is the type*. Each such site routes by `case`/`match` on category membership, or the object it inspects is placed in the category whose membership decides the question; a site inside an exception names its protocol and owner at the declaration.
  **Cited violation:** that section: "`getattr`, `setattr`, `hasattr`, `isinstance`, `type(...)` comparisons, `cast`, and instance-dictionary reads are explicitly prohibited in mathematical code in the preamble", and "`try`/`except` is banned in owned runtime code".
  **Specimen:** `LocalGenusSymbol.__eq__` (`categories/lattices.py:413`) decides equality by `isinstance`, and `A2.genus().local_symbol(3)` returns a `LocalGenusSymbol`, a plain Python class in no category.
  **Rules searched:** the exceptions for `__contains__`, `_element_constructor_`, a documented Sage runtime protocol or `OWN-06` adapter, and `TYPE_CHECKING`; none covers `__eq__` on a class outside the category graph.
  On 2026-10-08 the tell listed 467 sites (`COMPLAINTS.md`, *Dynamic peeking stands in for category membership across the preamble*). **Loop body:** one file, all of its sites.
  **Closure:** the tell lists only sites inside the named exceptions, each documented at its declaration; `A2.genus().local_symbol(3)` is an element of the owned set of isometry classes of nondegenerate `ZZ_3`-lattices, and its equality routes by membership in that set.

- [ ] **`construction-is-instant`**. **Needs:** none.
  **Owner and delta:** every constructor in `src/dzack_research/preamble/`, under `OWN-22` and `OWN-24`. The global strict-checking flag exists at one owner, off by default; every well-definedness check is a validator method that construction calls after the object exists and that returns at once while the flag is off; every datum beyond the defining one is computed on first request and cached; every loop over pairings is the tensor equation it states.
  **Population tells (rerun per subtree):** `rg -n 'def __init__|def _element_constructor_' -A40` followed by a check, `assert`, `.inverse()`, `is_injective()` or a generator computation; `rg -n 'check: bool = True'`; `rg -n 'for .* in .*:' ` whose body pairs two elements; a method computing an object's datum without `cached_method`. The first specimens are `lattice_morphisms.py` (eager linearity, injectivity, surjectivity and inverse in `LatticeMorphism`, the embedding and isometry constructors, and eager group generators in `LatticeIsometryMor`) and `form_modules.py` (`_form_square_commutes`, and `b()` at 60 ms a call), and `group/groups.py`, where `_own_group` decides commutativity through `engine.is_abelian()` while it places the group, so that `Groups.Coxeter(["A", 2])` raises `NotImplementedError` from Sage's `CoxeterMatrixGroup`. `LatticeIsometryMethods.__init__` (`lattice_morphisms.py`) routes on a class pattern, `case CategoricalIsomorphism():`, which is `isinstance` under another syntax: an isometry built from a module isomorphism is a construction of the isometry Mor category on that datum, chosen by its category membership, not by the class of the argument.
  Placements that compute sizes at construction, the population of `set_power_category`'s repair: `Cardinalities.set_indexed_category` (`sets/cardinals.py`) asks `f.cardinality()` of every factor of a finite product or coproduct, and `finite_support_power_category` asks `index_set.cardinality()` and decides `one() == zero()` of the coefficient ring; each places from the factors' placements and from sizes an enumeration fixes.
  `LatticeIsometryMor._family_stabilizer` (`lattice_morphisms.py`) computes the stabilizer's generators (`_stabilizer_generators`) while it constructs the subgroup; they are selected to be computed on first read, as `arithmetic_centralizer` (`lattice_centralizers.py`) selects its generators.
  In `group/g_sets.py`, `_permutation_from_point_map` asserts at construction that a point map is a bijection by counting the preimages of every point, quadratic in the number of points; the check belongs in a validator of the permutation.
  `CategoricalIsomorphism.__init__` (`abstract_categories/mor_categories.py`) and `SubobjectMorphism.__init__` (`abstract_categories/arrow_categories.py`) default to `verify=True` and compare composites at construction.
  For an endomorphism of a presented module built from generator images, `==` answers `Unknown`, so a correct inverse pair raises "is not a left inverse": `_module_invariant_factor_form` (`finitely_presented_modules.py`) raised this on `(A1**2).discriminant_group()` until it used `_from_known_inverse_pair`. Each comparison is a validator of the isomorphism.
  Engine answers checked at construction: `lattice_engines.py:589-599` checks the shape, symmetry, unimodularity and evenness of the Leech Gram matrix OSCAR returns; `lattices.py:3014` and `lattice_morphisms.py:1255` check that an embedding OSCAR returns is primitive; `lattices.py:3075` asserts primitivity of each glue summand on every call.
  Each is a validator of the constructed lattice or embedding.
  `GradedModuleMor._element_constructor_` (`modules/graded_modules.py`) routes on `isinstance(images, ModuleMorphismMethods)` and `GradedModuleMorphismMethods`, not on Mor membership.
  **Measured specimen (2026-10-07), the lattice-db card build:** `ZZ.free_module(r).equip_bilinear_form(QQ, G)`, then `.twist(m).gram_tensor()`, then `Lattices(ZZ)(gram)`; the isometry partition of 20 definite cards of rank at most 6 takes 0.11 s. The last step, `Lattices(ZZ)(gram)`, costs 2.5 ms at rank 2 and 8.3 ms at rank 6. Cumulative over those 20 cards, the bilinear-forms space that `twist` constructs costs 0.54 s and `Mor ... Of` 0.74 s. `support()` of a free-module element (`framed_free_modules.py`) costs 1.4 ms at ranks 3 and 6 (it also holds 0.22 s of the 0.42 s first `group_generators()` of `(A1**4).discriminant_group().orthogonal_group()`, over the 72 module-map evaluations that transport the engine generators), part of it constructing `Mor_Set(A, X)` (0.19 ms at `|A|` 3 and 6) for the inclusion of the new finite subset in `_from_finite_members`: the subset's defining datum is that inclusion.
  `NN**2` returns its interned product but costs 3.2 ms for 20 calls, against 0.22 ms for 20 calls of the `cached_function` `_bidegrees()` (`tensors/tensor.py`) that caches it a second time: each call of `Sets.ObjectType.__pow__` builds the constant family over `Δ[n-1]`, passes it through `_finite_factor_family` and the factor membership checks, and forms the key before the lookup; which of these steps holds the cost is unmeasured.
  Closure for this specimen: `X**n` for one set `X` and one `n` reaches its interned product at the cost of a lookup, `_bidegrees` is deleted, and its call sites write `NN**2`. `_MorCategoryOf.Of` (`abstract_categories/mor_categories.py`) builds a fixed Mor category for every supercategory that admits both endpoints and discards all but one: 100 requests of `Sets().Mor(A, X)` built 122 (2026-10-07). It constructs the one Mor category of the requested placement.
  Closure for this specimen: the card build is dominated by reading the card, measured at two ranks.
  **Placement validators need placement-independent statements:** `CategoricalMor.validate_placement` asks each certifying statement of the placement after construction.
  `Modules(R).Projective()` states `projectivity_decision`, which reads the module's data.
  `Modules(R).Torsion()` states `is_torsion` (`modules/pure/modules.py`), which answers `True` by placement, so a validator over that placement cannot fail; `FormModules(R).Nondegenerate()` states `is_nondegenerate` (`framed/formed/form_modules.py:1263`), which does the same.
  Closure: each certifying statement in `modules.py`, `form_modules.py` and `rings/number_fields.py` decides its property from the object's data, so `strict_checking()` falsifies a wrong placement.
  **Closure:** constructing an isometry of `E8` from its matrix runs no check and no inversion while the flag is off and runs its validator, `codomain.gram_tensor().pullback(f)` compared with `domain.gram_tensor()`, when it is on; `O(E6).cardinality()` is 103680 and the group is built in time dominated by the engine's group computation, measured at `A2`, `D4` and `E6` with the curve recorded.

- [ ] **`daily-core-exercises`**. **Needs:** `placement-audit`. **Owner and delta:** a broad, bounded mathematical exercise core under the existing object and session test conventions.
  Select from the live public API and the research notebook before executing; keep its collection explicit in the existing test configuration, with the exercised mathematical contracts in the test files.
  Include rings and their ideals, quotients and localizations; free and nonfree modules, linear maps, kernels, images, cokernels and base change; groups, actions and quotients; forms and lattices; affine and projective schemes, morphisms and basic geometric constructions.
  Use small examples over integers, rationals, finite fields and polynomial or quotient rings, and finite/infinite and degenerate/nondegenerate cases where the operation claims them.
  Construct each selected object through its sanctioned entrypoints and exercise all of its mathematically applicable public object, element and morphism methods.
  Assert independently known values, equations, universal maps and compatibility with change of base.
  Follow the test guidelines and `tests/constructions/CONTRIBUTING.md`; existence, category membership and agreement between two calls alone do not establish a mathematical result.
  Parameterization must vary mathematical cases, not multiply identical witness checks.
  **Acceptance:** the core covers composed day-to-day pathways, including localization followed by module scalar extension, a presentation followed by a quotient and its induced map, a group action followed by an orbit or stabilizer, and a scheme construction followed by its maps.
  Include notebook display and session-order specimens.
  Record genuine unsupported algorithms explicitly; an assertion from an unsupported branch is boundary evidence, not a successful computation.
  A missing operation needed by a selected workflow is an owner repair prerequisite, not grounds to shrink the core.
  Bank these specimens for execution by the usability session; preserve the broader suite for its later audit.

- [ ] **`coxeter-diagrams-construct-from-their-data`**. **Needs:** none.
  **Violated statements:** `API-05` ("a public constructor or method does not accept a raw Sage ... object as an alternate input form"), `CAT-17` ("a chosen datum ... is a class"), `OWN-14`, `STY-174`. **Evidence:** `CoxeterDiagrams._call_` (`categories/coxeter_diagrams.py`) matches `CoxeterMatrix()` and `CartanType_abstract()`; `ParentMethods.__init__` stores `CoxeterMatrix(coxeter_matrix)` as the datum; no `__eq__`, so two constructions of `A_2` compare unequal; `Rooted` is a `CategoryWithAxiom`. **Policy searched:** `OWN-05` (the Satake accessor is declared, and survives through a private adapter), `CON-16`, `CAT-28`; none admits engine input or an axiom for a chosen datum.
  **Owner and delta:** `CoxeterDiagrams` is the constructor of its objects from owned data only: the owned Coxeter matrix `m: V x V -> Card` (an `IndexedFamily`), rows of entries, a family of lattice roots, or a Cartan label given as plain data `[letter, rank(, affine)]`; no Sage `CoxeterMatrix` or `CartanType` is admitted.
  The stored defining datum is `m` (and the roots for a rooted diagram); a Sage `CoxeterMatrix` is computed on request inside a declared private adapter.
  The underlying labelled graph is constructed through `LabelledGraphs.object(...)`. Diagrams are equal exactly when their vertex sets and `m` agree, and for rooted diagrams their roots too; a rooted and an unrooted diagram are distinct objects.
  Rooted diagrams are a data subcategory constructed with their roots, not an axiom.
  `Groups.Coxeter` and `CoxeterGroups` admit no Sage datum, and `lexicon/geometry.py` exports no Sage `CoxeterMatrix`. Complaint: [A Coxeter diagram is not constructed by its category](COMPLAINTS.md#a-coxeter-diagram-is-not-constructed-by-its-category).
  **Closure specimens:** `CoxeterDiagrams()(Lattices(ZZ)([[-2, 2], [2, -2]]).module_generators())` equals `CoxeterDiagrams().from_roots(...)` on the same roots; `CoxeterDiagrams()([[1, 3, 3], [3, 1, 3], [3, 3, 1]])` is the affine `A_2` triangle; `CoxeterDiagrams()(["A", 2]) == CoxeterDiagrams()([[1, 3], [3, 1]])` with vertices relabelled to agree, and neither equals the rooted `A_2`.

- [ ] **`session-objects-are-built-by-their-parents`**. **Needs:** none.
  **Violated rule:** AGENTS.md, *Mathematical Sage API discipline* §3: "An object constructor is the category applied to the object's data", and a free session function that returns a new object is a placement defect (ruled 2026-10-08 for matrices).
  **Specimen:** `matrix([[1, 2], [3, 4]])` (`preamble/language_runtime.py:63`) returns an element of `ZZ.matrix_space(2, 2)`, which `MatrixSpaces` presents as the Mor object `Hom_ZZ(ZZ^2, ZZ^2)`. So the free function builds a linear map from a matrix, and the map `Mat_{2x2}(ZZ) -> Hom_ZZ(ZZ^2, ZZ^2)` is read as an identification.
  **Policy searched:** AGENTS.md §3 and its 2026-10-08 paragraph, `CAT-20`, `OWN-02`. None of them admits a free constructor.
  **Owner and delta:** `preamble/all.py` and `preamble/language_runtime.py`. Delete the session's `matrix`. A matrix is constructed by `tensor.matrix(R, rows)`, by the constructor of `Mat_{n x m}(R)`, or by that of `GL_n(R)`. A linear map is constructed by `M.Mor(N)` applied to its data.
  The same deletion, or a move onto the owning category or object, applies to every other free session function that returns a new object: `finite_ordered_set`, `nikulin_invariants`, `signature_pair`, `signature_pairs`, `reflection_cosines`. The primitives `factorial` and `binomial` stay free, and each reads a method of the number it acts on where that method exists.
  The helpers `lmap`, `lzip`, `zipsum` and `to_var_names` stay, with precise types in place of `Any`, `object` and bare `list`. Run the tell again before the work starts: list the session names that are plain Python functions in `dzack_research.*`. The preparser targets (`Integer`, `RealNumber`, `ComplexNumber`, `ellipsis_range`, `ellipsis_iter`) and the elementary functions ruled on 2026-09-23 are a separate case.
  **Owner decision owed:** `tests/user_simulations/test_newcomer_session.sage:126` and `tests/lattices/test_vinberg_invariants.sage:145` call `matrix(ZZ, ...)`. The first is a protected expectation, so only the owner edits it.
  **Closure specimens:** `matrix` is not a session name.
  `ZZ.matrix_space(3, 3).from_tensor(tensor.matrix(ZZ, [[4, 1, 1], [1, 4, 1], [1, 1, 4]]))` has determinant 54 and kernel zero.

- [ ] **`coxeter-diagram-orders-are-owned-posets`**. **Needs:** none.
  **Owner and delta:** `PartiallyOrderedSets()` (`categories/sets/set_categories.py`) constructs a finite poset from its underlying finite set `X` and its order relation `le`, retaining both; the object answers `le`, `cardinality`, iteration, `maximum` and `minimum`. `CoxeterDiagrams` (`categories/coxeter_diagrams.py`) answers `subdiagram_poset`, `elliptic_subdiagram_poset`, `parabolic_subdiagram_poset`, `subdiagram_orbit_poset`, `elliptic_subdiagram_orbit_poset` and `parabolic_subdiagram_orbit_poset` as such objects (Sage `Poset` today, `OWN-04`): members are induced subdiagrams retaining their vertex inclusion into the diagram; orbits are the orbits of `Aut(D)` acting on the vertex subsets, computed through the owned group action, not by iterating the group (`STY-40`), and an orbit is the orbit, not a representative; `subdiagram_orbit_poset` takes no caller-supplied representatives.
  `Aut` computed by networkx stays inside a declared private adapter that returns an owned group.
  `plot()` returning a Sage `Graphics` is a display artifact (ruled 2026-10-14), recorded in its docstring.
  Complaint: [Coxeter diagrams answer subdiagram orders and drawings as Sage objects](COMPLAINTS.md#coxeter-diagrams-answer-subdiagram-orders-and-drawings-as-sage-objects).
  **Closure specimens:** the `A_2` diagram's `subdiagram_poset()` is an object of `PartiallyOrderedSets()` of cardinality 4 whose maximum is the diagram and whose minimum is the subdiagram on no vertices; `D_4`'s `elliptic_subdiagram_orbit_poset()` has cardinality 8 and the orbit of the centre is not below the orbit of the three outer nodes.

- [ ] **`partially-ordered-sets-have-monotone-maps`**. **Needs:** `coxeter-diagram-orders-are-owned-posets`. **Violated statement:** `OWN-03` and `ARC-21`: a presented category presents its morphisms; `lean-categories` `Orders.lean` re-exports Mathlib `PartOrd`, whose morphisms are monotone maps.
  **Evidence:** `PartiallyOrderedSets` has no `_MorCategory`; only `WellOrderedSets` presents order-preserving maps.
  Also `RegularPolytopes` declares `PartiallyOrderedSets()` and supplies no `le` (`CAT-15`). **Owner and delta:** `PartiallyOrderedSets().Mor(P, Q)` is the monotone maps, constructed from a set map and admitted by `x <= y => f(x) <= f(y)` as a validator; `RegularPolytopes` supplies its face order or stops declaring the category.
  Complaint: [Coxeter diagrams answer subdiagram orders and drawings as Sage objects](COMPLAINTS.md#coxeter-diagrams-answer-subdiagram-orders-and-drawings-as-sage-objects).
  **Closure specimens:** the inclusion of the elliptic subdiagram poset of `A_2` into its subdiagram poset is a monotone map.

- [ ] **`modules-over-a-group-algebra-keep-the-module-axioms`**. **Needs:** none.
  **Owner and delta:** `Modules(R[G])` is the category of modules over the ring `R[G]` (AGENTS.md, *Group modules are `Modules(R[G])`*), so `Modules(R[G]).Free()`, `.FinitelyGenerated()` and every other axiom of `Modules` exist on it.
  `Modules.__classcall__` (`modules/pure/modules.py`) constructs `ModulesOverGroupAlgebra` (`modules/group_modules/group_modules.py:90`), a Python subclass of `Modules`, when the base is a group algebra.
  Sage's `CategoryWithAxiom.__classget__` (category_with_axiom.py) asserts that a nested axiom class is read from its own base class (`TRAPS.md`, *A Python subclass of a category class loses its axiom classes*), so `Modules(ZZ[C2]).Free()` raises `AssertionError: base category class for Modules.Free mismatch`. `_equip_action` (`group_modules.py`, `group_algebra.free_module(labels)`) reaches it, so `Modules(R[G])(M, rho)` fails for every `M`, and with it `Modules(ZZ).trivial_action(G)`. **Ruling owed (`DEV-65`):** the owner chooses the route.
  \(i) `Modules(R[G])` is `Modules(R[G])` itself, and the group-algebra functors (induction, restriction, invariants, coinvariants) are methods of `Modules` that match on the base being a group algebra; this is the route the AGENTS.md ruling states.
  \(ii) The subclass declares its own axiom classes, each a `CategoryWithAxiom` over `ModulesOverGroupAlgebra`. (iii) `ModulesOverGroupAlgebra` is a category with its own class that declares `Modules(R[G])` in `super_categories`, which the AGENTS.md ruling forbids.
  **Closure:** `Modules(ZZ).trivial_action(Groups.C(2))(Modules(ZZ).free_module(("n",)))` constructs; `Modules(ZZ[C2])(ZZ^2, rho)` constructs for the swap action `rho`; `tests/constructions/test_group_module_mor_construct.sage` and `tests/categories/test_adjunctions.sage` run alone with no `AssertionError` from the axiom classes.

- [ ] **`maximal-and-prime-ideals-are-presented`**. **Needs:** none.
  **Source delivered, execution owed (`DEV-58`):** `CommutativeIdeals(R).Maximal()` and `.PrimeAsIdeal()` are axioms on `CommutativeIdeals(R)` (`rings/commutative_ideals.py`), full subcategories (`MaximalIdealCat R`, `PrimeIdealCat R`), with `Maximal` below `PrimeAsIdeal`. Under the owner's `OWN-02` ruling of 2026-10-14 (no convenience constructors) a maximal or prime ideal is constructed by its category applied to its generators, `CommutativeIdeals(R).Maximal()(*generators)`, not by a ring method `R.maximal_ideal(...)`; construction computes nothing.
  `ZZ.ideal(n)` is routed by `Int.ideal_span_isMaximal_of_prime` and `Ideal.isPrime_bot`. Membership of an unplaced ideal in either axiom asks `is_maximal()` / `is_prime()`, which answer `True` by placement before computing; the answer never refines the ideal.
  `CAT-23` ("membership is placement, never a predicate computed at runtime") conflicts with `CON-07`'s asked membership; the node follows `CON-07`, and the conflict is the owner's to rule on.
  **Closure:** at T, `CommutativeIdeals(ZZ).Maximal()(5)` is in the maximal ideals with no computation; `ZZ.ideal(5)` is in them by its routing; `QQ['x'].ideal(x^2 + 1) in CommutativeIdeals(QQ['x']).Maximal()` asks and answers True; `ZZ.quotient(ZZ.ideal(5)) is ZZ.quotient(CommutativeIdeals(ZZ).Maximal()(5))`.

- [ ] **`quotient-ring-placement-follows-construction`**. **Needs:** `maximal-and-prime-ideals-are-presented`. **Violated statement:** `CON-07`: "Construction never forces that computation"; placement comes from construction or theorem-backed routing, and an asked membership answer "goes to the caller".
  `ARC-08`: a backend's answer never changes an object's category.
  AGENTS.md *Construction is instant*: construction "computes no invariant".
  **Owner and delta:** `_quotient_ring` (`rings/commutative_algebra.py`) computes `defining_ideal.is_maximal()`, `is_prime()` and the engine's Krull dimension of the quotient (`_krull_dimension_of_engine`) at construction to choose the placement of `R/I`. `R/I` is one object fixed by `(R, I)`. It is placed where the ideal's own placement already puts it (a maximal ideal gives a field, a prime ideal a domain); otherwise `R/I in OwnedRings().Division()` and the Artinian placement are propositions asked when needed, whose answers never refine `R/I`. The Krull-dimension placement reads an engine answer with no cited theorem and is removed from construction.
  **Evidence:** in source, building `QQ[x]/(x^2 + 1)` through `_quotient_ring` runs `(x^2 + 1).is_maximal()` and the engine Krull dimension before the object exists.
  **Policy search:** `CON-07`, `CON-12`, `OWN-22`, `ARC-08` and AGENTS.md *Construction is instant* were searched.
  **Closure:** constructing `QQ[x]/(x^2 + 1)` runs no ideal predicate and no Krull dimension; `QQ[x]/(x^2 + 1) in OwnedRings().Division()` asks and answers True and leaves the object's category unchanged; the residue field at a maximal ideal is a field with no computation.

- [ ] **`symbolic-expressions-are-no-owned-ring`**. **Needs:** none.
  **Violated statement:** AGENTS.md, *The preamble is a universe over Sage*: "A session's numbers never enter Sage's symbolic ring."
  The owner ruled on 2026-10-08 that Sage's symbolic ring `SR` is not a mathematical object: no formalization defines it, so it is placed in no category, neither as a field, nor as a commutative ring, nor as a ring.
  **Owner and delta:** two private routes adopt `SR` as an owned ring through `_own_ring(SR)`, which places it in `OwnedRings()`. `_manifold_expression_ring` (`categories/manifolds.py`) is the ring into which `_raise_manifold_expression` and `_admit_manifold_expression` raise chart coordinate expressions; a coordinate expression on a chart `U` is an element of the owned ring of functions on `U` that its manifold's structure sheaf assigns.
  `_symbolic_ring` (`categories/sets/enumerated/function_sets.py`) is the facade of the enumerated sets of Laurent monomials, Hermite polynomials, Fourier characters and sinc translates; each of these sets is a subset of the owned object its definition names: `{z^n}` of `ZZ[z, z^-1]`, `{H_n}` of `QQ[x]`, `{e^{inx}}` and `{sinc(. - n)}` of their function spaces.
  `SR` remains a private engine representation inside the adapters that compute with it, and no preamble value is an element of an owned `SR`. **Evidence:** in source, `_manifold_expression_ring()` returns `_own_ring(SR)`, and every chart coordinate admitted by `_admit_manifold_expression` is an element of that owned parent; `_symbolic_ring()` returns `_own_ring(SR)` and is the `facade` of `IndexedSymbolicFunctionSet.__init__`. **Policy search:** `ARC-08` and `CON-07` (placement follows construction), `API-01` and `API-05` (public values and inputs are preamble data), `OWN-01` (public mathematics is presented through preamble objects), `CAT-15` (a category presents a formalized category) and AGENTS.md *A supercategory entry presents a formalized inclusion* were searched; none admits an owned ring whose engine has no formalized referent.
  **Closure:** `rg -n "_own_ring\(SR\)" src/dzack_research/preamble` lists no site; a chart coordinate of the real line is an element of the owned ring of functions on the chart, and `LaurentMonomials()` is a subset of the owned ring `ZZ[z, z^-1]` with its inclusion.

- [ ] **`native-rings-are-constructed-not-adopted`**. **Needs:** `integer-residue-rings-placed-by-their-ideal`, `quotient-ring-placement-follows-construction`. **Violated statement:** `ARC-08`: "category placement follows construction, never a computed answer.
  The backend's class or availability is never category data either."
  `BND-05` names as a violation "retaining `own_ring(raw_sage_ring)` as a notebook-facing adoption constructor".
  `OWN-06`: "Only the designated adapter may inspect foreign representation types or invoke engine-specific APIs after the operation is selected."
  **Owner and delta:** `_own_ring` and `_owned_engine_ring` (`rings/ring_foundation.py`) adopt any Sage ring as an owned ring, cached by the engine, and `_OwnedRingParent.__init__` places it through `_presented_ring_category`, which selects the placement by `match` on the Sage parent class of the engine (`FiniteField()`, `IntegerModRing_generic()`, `PolynomialRing_generic()`, `QuotientRing_generic()`, `FreeAlgebra_generic()`, `MatrixSpace()`, ...). The class is read before any operation is selected, and it is the only record of which construction produced the ring.
  Each public ring constructor -- `GF(q)`, `Zmod(n)`, `R[x]`, `R[[x]]`, `R.quotient(I)`, `Frac(D)`, `T(R^S)`, `M_n(R)`, `K.ring_of_integers()` -- constructs its ring through the owned category its construction places it in, with its defining datum; the engine ring is then selected privately for that object.
  An engine ring met inside an adapter (a `base_ring()`, a `cover_ring()`, a result of a Sage computation) is raised through the owned constructor of the construction it came from, so its placement does not depend on which route first cached it (`ARC-13`). **Evidence:** in source, `_own_ring(SageGF(4))` is placed in `OwnedRings().Division().Commutative()` by the case `FiniteField()`; `rg -n "_own_ring\(" src/dzack_research/preamble` lists 354 sites in about 30 files on 2026-10-08, with 56 in `rings/ring_foundation.py`, 21 each in `polytopes.py`, `geometric_cohomology.py` and `lattices.py`, 20 in `commutative_algebra.py`. **Policy search:** `CON-12` (implementation selection is private and follows construction), `CON-07`, `BND-03` (engine-class matching selects an implementation after the operation is chosen, never a placement), `OWN-01`, `OWN-22` and AGENTS.md *The preamble is a universe over Sage* were searched; none admits a placement read from an engine class or an adoption constructor for raw engine rings.
  **Ambient-category residue (`ARC-07`):** these algebra routes name no constructing category, so `_OwnedAlgebraParent` records `Algebras(R).Associative().Unital()`, read from no engine: `_NativeFreeAlgebraParent` (polynomial and free associative algebras, `algebras/free_algebras.py`), whose ring placement is now stated by its construction and which should record `SymmetricAlgebras(R)` or `TensorAlgebras(R)`; and, with their placement still read from the engine (`_presented_ring_category` decides commutativity), `_PresentedAlgebraParent` from the commutative-presentation route ending at `free_algebras.py` (`return _PresentedAlgebraParent(engine, ...)`); `_finitely_presented_algebra_from_data` from `free_algebras.py` (quotient by algebra elements) and every caller other than `AlgebrasWithChosenFinitePresentation._call_`; `_AdicCompletionAlgebraParent` and `_DualNumbersAlgebraParent` (`rings/commutative_algebra.py`). Each records the category its public constructor is asked in.
  Adopted rings record `OwnedRings()`. **Raising sites (step 4), each to be raised through the construction its engine came from or replaced by owned data the caller holds** (step 1, naming the session rings, is delivered):

  - `_presented_ring_category` reading constituents: `_own_ring(engine.base_ring())` (Laurent, power series, Laurent series cases), `_own_ring(engine.cover_ring())` (quotient); these go with the function;

  - quotient covers: `ring_foundation.py` (`_own_ring(self._preamble_engine_ring.cover_ring())`, `cover = _own_ring(engine.cover_ring())`), `commutative_ideals.py` (`_own_ring(cover.ring())` twice, `_own_ring(left.ring())`): the quotient retains its owned cover at construction;

  - element parents: `ring_foundation.py` and `number_fields.py` (`_own_ring(polynomial.parent())`), `language_runtime.py` and `rings/real.py` (`_own_ring(backend.parent())`, literal ingress), `group_modules.py` (`_own_ring(backend_values[0].parent())`), `tensors/tensor.py` (`_own_ring(module.base_ring())`);

  - engine constructions: `commutative_algebra.py` (the normal cover engine), `number_fields.py` (`galois_closure`, raised through `_number_field_from_engine`), `groups.py` (`engine.number_field()`), `absolute_galois_group.py` (the extension field engine), `schemes.py` (an engine polynomial ring), `ring_foundation.py` (the identity test `_own_ring(engine) is self and _own_ring(base_engine) is base`);

  - number fields and their quotient presentation: `_number_field_of(f)` (`rings/number_fields.py`) is one field per `f` in `QQ[t]`, but `QQ[t].quotient_ring(QQ[t].ideal(f))` is a second object for the same field `QQ[t]/(f)` (`OWN-02`). The merge routes the quotient of `QQ[t]` by an ideal placed maximal to the number field (a routing case in `_quotient_ring`, after `quotient-ring-placement-follows-construction`), and needs the number-field element operations (`norm`, `trace`, `minpoly`, `multiplication_morphism`, embeddings) answered by quotient classes;

  - the integral basis of an order is read from its realization by `_install_engine_selected_ring_data` (`engine.basis()`), selected by membership in `OwnedOrders()`; the order construction `_order_in` fixes it at construction from the lattice it is keyed on;

  - routes that still reach an owned ring by its engine rather than a data constructor: the default adoption `_OwnedRingParent(engine)` in `_owned_engine_ring`; the `_owned_engine_ring.set_cache(self, engine)` seed in `_OwnedRingParent.__init__` (re-entry while the regular module is built; products rely on it to raise a Sage Cartesian-product engine); `_owned_algebra_view` and the direct `_AdicCompletionAlgebraParent`, `_DualNumbersAlgebraParent` and `_PresentedAlgebraParent` constructions, interned by `UniqueRepresentation` on the engine; Laurent polynomial rings (`_own_ring(_SageLaurentPolynomialRing(...))`, `algebras/free_algebras.py`); each is constructed from its defining datum and cached there (`OWN-10`), after which `_OwnedRingParent` need not be a `UniqueRepresentation` keyed on the engine;

  - `ZZ.fraction_field_localization()`, the localization `(ZZ-{0})^{-1}ZZ`, is a second object beside `QQ = ZZ.fraction_field()` (`ARC-10`); one object needs `QQ` constructed as that localization, which is the named-ring construction step (cooperative construction and the `ZZ` bootstrap) and is not started;

  - a second `R[x]`: the one-variable torsion branch of `_symmetric_algebra_of` (`algebras/framed_free_algebras.py`) builds its presentation cover on a one-variable multivariate engine over `module.framing_source()`, a second native free algebra beside the polynomial ring on those labels; the quotient should select that engine privately with the one `R[x]` as its cover;

  - named constructions still adopted: `_own_ring(SR)` (`function_sets.py`, `manifolds.py`, owned by `symbolic-expressions-are-no-owned-ring`). **Closure:** `_presented_ring_category` is gone; no `match` on a Sage ring class decides an owned category; each constructor above places its ring by its own construction, and `rg -n "_own_ring\(" src/dzack_research/preamble` lists only private raising sites that name the owned construction they raise through.

- [ ] **`integer-residue-rings-placed-by-their-ideal`**. **Needs:** `maximal-and-prime-ideals-are-presented`. **Source delivered, execution owed (`DEV-58`):** `Zmod(n)` is `ZZ.quotient_ring(ZZ.ideal(n))`, one object (`OWN-02`), placed where the ideal's routing puts it: a field when `n` is prime (`ZZ.ideal(p)` is placed maximal).
  An `IntegerModRing` engine met in an adapter is raised through `Zmod`; the engine-class case of `_presented_ring_category` is gone.
  Internal callers spell the quotient out (`OWN-02` ruling of 2026-10-14). **Remaining:** `ZZ/(p^k)` is a local ring with maximal ideal `(p)/(p^k)` and residue field `F_p`. No theorem was found by a grep of the pinned Mathlib for `IsLocalRing (ZMod (p ^ k))` (not an exhaustive `FSA-02` search); establish the citation, or request it from `lean-categories`, then route `ZZ.ideal(p^k)`'s quotient by it.
  **Closure:** at T, `Zmod(5)` is in `OwnedRings().Division()` and `Zmod(5) is ZZ.quotient_ring(ZZ.ideal(5))`; `GF(5) is Zmod(5) is PrimeFields()(5)`, it lies in `PrimeFields()`, and `GF(5)(2).multiplicative_order() == 4`, `GF(5)(4).sqrt() ** 2 == GF(5)(4)`; `Zmod(9)` is a local ring whose maximal ideal and residue field `F_3` it answers; `Zmod(6)` is neither.

- [ ] **`rings-of-integers-are-dedekind-by-construction`**. **Needs:** none.
  **Violated statement:** `CON-12`: "A public constructor is the category, presenting a `lean-categories` category, applied to the defining datum the caller has.
  The object is placed where that construction places it".
  AGENTS.md *Every declaration is the immediate one*: a category `A` with `C -> A -> D` that carries operations is presented, "when `A` is not presented in the tree.
  Then presenting `A` is the work."
  **Owner and delta:** `ring_of_integers()` on number fields (`rings/number_fields.py`) returns the maximal order `O_K`, placed through `_presented_ring_category` only as a Noetherian domain with a chosen integral basis.
  `O_K` is a Dedekind domain by construction (Mathlib `IsDedekindDomain`; `NumberField.RingOfIntegers` is an instance), and no Dedekind-domain category is presented between `OwnedRings().Commutative().NoZeroDivisors().Noetherian()` and `OwnedRings().Commutative().NoZeroDivisors().PrincipalIdeals()`. The prior route placed `O_K` in the principal ideal domains when the computed class number answered 1; that is a computed predicate.
  So: present the Dedekind domains (requested from `lean-categories` if it lacks them), construct `O_K` there, place there the ideal arithmetic that holds in every Dedekind domain (invertible fractional ideals, the colon `(I : J) = I J^{-1}`, height of a nonzero prime equal to 1), and place `O_K` in the principal ideal domains only when the caller constructs it there.
  `K.class_number() == 1` answers its caller.
  **Evidence:** in source, `QQ(i).ring_of_integers()` is not in `OwnedRings().Commutative().NoZeroDivisors().PrincipalIdeals()`, so `colon` and `ideal_saturation` (`rings/commutative_ideals.py`) skip their principal-ideal route, and `height()` of a prime of `ZZ[i]` (`rings/commutative_algebra.py`) fails its assertion that the ring is a principal ideal domain or finitely generated over a field.
  **Policy search:** `CON-07`, `CAT-15`, `CAT-17`, `OWN-22` and AGENTS.md *A missing foundation parks the work that found it* were searched; none admits a principal-ideal placement read from a computed class number, and none admits omitting the Dedekind intermediate.
  **Closure:** `QQ(i).ring_of_integers()` is in the presented Dedekind domains by construction; the height of the prime `(1 + i)` of `ZZ[i]` answers 1 through the Dedekind-domain route; no placement reads `class_number()`.

- [ ] **`ring-sizes-follow-construction`**. **Needs:** none.
  **Violated statement:** AGENTS.md *Added structure enriches an object*: "every set-theoretic answer -- cardinality, finiteness, countability, the owned `Sets()` placement ... -- is *inherited through the construction*". `CON-07`: "A computed predicate ... never places or refines an object."
  **Owner and delta:** `_quotient_ring` (`rings/commutative_algebra.py`) and the `QuotientRing_generic()` case of `_presented_ring_category` (`rings/ring_foundation.py`) give a quotient `R/I` only the finiteness of `R`, of an engine `IntegerModRing_generic`, or of a nonzero ideal of an order.
  `|R/I| <= |R|`, so `R/I` is countable when `R` is countable; `k[x]/(f)` for a nonzero `f` over a finite field `k` has `|k|^{deg f}` elements, a fact of the datum `f`. A quotient of an infinite ring by an ideal received as nonzero is not placed infinite, because `ZZ/(n)` is finite.
  The prior route read the engine's own `Sets().Finite()` category and its `is_exact()`, both engine answers.
  **Evidence:** in source, `GF(3)['x'].quotient(x^2 + 1)` and `QQ['x'].quotient(x^2 + 1)` have no size placement (`_placed_size` answers `Sets()`). **Policy search:** `OWN-22`, `CON-12`, `ARC-08` and AGENTS.md *Construction is instant* were searched; none admits a size placement read from an engine category or a computed cardinality.
  **Closure:** `GF(3)['x'].quotient(x^2 + 1)` is a finite set of 9 elements by its construction; `QQ['x'].quotient(x^2 + 1)` is countable by its construction; no size placement reads `cardinality()`, `is_finite()` or `is_exact()` of an engine.

- [ ] **`division-algebras-are-placed-by-construction`**. **Needs:** none.
  **Violated statement:** `ARC-08`: "category placement follows construction, never a computed answer."
  `CON-12`: "placement in a stronger category comes from constructing there".
  **Owner and delta:** the prior route placed a ring in `OwnedRings().Division()` when its Sage category was a subcategory of Sage's `DivisionRings()`. Sage's `QuaternionAlgebra_ab.__init__` places every quaternion algebra in `Algebras(K).Division()` (`sage/algebras/quatalg/quaternion_algebra.py`, line 852), so the split algebra `(1, 1)_QQ`, which is isomorphic to `M_2(QQ)` and has zero divisors, was placed as a division ring: the prior placement was false.
  The branch places no quaternion algebra in `OwnedRings().Division()`. A quaternion algebra is a division algebra when its construction states it: the algebra over `QQ` constructed from a discriminant `D > 1`, which is ramified at the primes dividing `D`; Hamilton's quaternions `(-1, -1)_RR`; a central simple algebra constructed from a nonzero Brauer class of index equal to its degree.
  `is_division_algebra()` of an algebra constructed from `(a, b)` answers its caller through the Hilbert symbols.
  **Evidence:** the preamble has no quaternion-algebra constructor; a Sage quaternion algebra reaches the owned rings only through `_own_ring`. On `fe0b43d923`, `_owned_ring_category` read `engine.category()` and placed `_own_ring(QuaternionAlgebra(QQ, 1, 1))` in `OwnedRings().Division()`; after `abb1dfafc2` the default case of `_presented_ring_category` places every quaternion algebra in `OwnedRings()` alone.
  **Policy search:** `CON-07`, `CAT-15`, `BND-03` and AGENTS.md *A supercategory entry presents a formalized inclusion* were searched; none admits a division placement read from an engine's category, and none admits the false placement of a split algebra.
  **Closure:** the quaternion algebra over `QQ` of discriminant 2 is in `OwnedRings().Division()` by construction; `QuaternionAlgebra(QQ, 1, 1)` is not; no placement reads Sage's `DivisionRings()`.

- [ ] **`centres-of-algebras-on-infinitely-generated-modules`**. **Needs:** none.
  **Owner and delta:** `center()` on `Algebras(R)` (`algebras/algebras.py`) asserts that the underlying module has finitely many module generators.
  The centre `Z(A) = {z : za = az for all a in A}` of an algebra with a set `S` of algebra generators is the kernel of the `R`-linear map `A -> A^S`, `z -> (za - az)_(a in S)`, so a finitely generated algebra whose underlying module is infinitely generated, such as `T(QQ^2)` with its countable word basis, has a centre defined by finite data.
  A graded algebra with homogeneous generators has a graded centre, computed degree by degree on finite pieces.
  **Closure:** `tests/objects/test_tensor_algebra_of_qq2.sage::test_the_centre_of_the_tensor_algebra` passes alone.

- [ ] **`arrows-compare-through-richcmp`**. **Needs:** none.
  **Owner and delta:** every element and arrow type in `src/dzack_research/preamble/` decides equality in `_richcmp_` with a compatible `__hash__` (`STY-167`). The root host `OwnedSetMorphism` (`sets/set_categories.py`) routes `==` and `!=` to `_richcmp_`, so an `__eq__` on an arrow type below it shadows that protocol and makes equality depend on which class realizes the left operand.
  **Population tell:** `rg -n "    def __eq__" src/dzack_research/preamble` lists 88 sites on 2026-10-07, on parents and on elements; each site on an element or arrow type moves to `_richcmp_`. First specimens: `EquivariantMorphismMethods.__eq__` (`group/g_objects.py`) and `RingMorphism.__eq__` (`rings/ring_foundation.py`), which the root routing makes redundant.
  **Closure:** the tell lists no `__eq__` on an element or arrow type; an equivariant map `f` of finite `C2`-sets answers True to `f == f * id` and to `id * f == f`.

- [ ] **`every-arrow-is-an-element-of-its-mor`**. **Needs:** none.
  **Violated statement:** `AGENTS.md` (*All of this holds uniformly across objects, elements and arrows*): "A morphism of $\mathbf{C}$ is an *element of* $\mathrm{Hom}_\mathbf{C}(A,B)$"; `AGENTS.md` (*The category graph generates the implementation types*): the architecture "does not ask contributors to maintain a parallel handwritten class hierarchy".
  **Evidence:** the Mors of sets, injections, surjections, finite `G`-sets, modules, graded modules and the core of a category construct their arrows as `self.element_class(self, datum)`; an arrow those Mors build by an operation (`r . id`, the zero map, sums, composites, projections, composites of isomorphisms) is an instance of the Mor's element class.
  The remaining arrow hosts are instantiated by hand with a Mor parent, so their Mors hold arrows on classes that are not the Mor's element class.
  On 2026-10-08 `rg -n "^class _.*Morphism\((ModuleMorphism|.*Morphism)\)" src/dzack_research/preamble` lists 41 hosts: 24 subclasses of `ModuleMorphism` (`functors/scalar_change.py` 4, `modules/graded_direct_sums.py` 3, two each in `functors/module_localization.py`, `group_modules/group_modules.py`, `functions/lebesgue_quotients.py`, `schemes/gluing.py` and `algebras/algebras.py`, one each in `functors/commutator_lie_algebras.py`, `divisors/invertible_sheaves.py`, `modules/internal_mor.py`, `functions/real_functions.py`, `schemes/ringed_spaces.py`, `modules/connections.py` and `algebras/augmented_algebras.py`), 10 scheme arrow hosts (`schemes/schemes.py` 3, `schemes/relative_proj.py` 4, `schemes/gluing.py` 2, `schemes/quotients.py` 1), 4 tensor-classifier hosts (`modules/tensor_quotients.py` 2, `modules/native_modules.py`, `module_morphisms.py`), `_ConstructedConeMorphism` (`abstract_categories/products.py`), `_ConstructedHorizontalConnectionMorphism` (`modules/connections.py`) and `_FiniteAtlasInverseImageModuleMorphism(Morphism)` (`schemes/gluing.py`). Their bases `ModuleMorphism` and `FramingMorphism` (`module_morphisms.py`), `SchemeMorphism` (`schemes/schemes.py`, 11 constructor sites), `ConeMorphism` (`abstract_categories/products.py`, 6) and `ConnectionMorphism` (`modules/connections.py`, 3) are handwritten hosts beside the generated types.
  `rg -n "class .*\((Sage)?SetMorphism\)" src/dzack_research/preamble` lists `SubgroupInclusion` (`group/groups.py`) and `FiniteGroupClassFunction` (`group/class_functions.py`) outside the generated set arrow type, and `SetInclusion(OwnedSetMorphism)` (`sets/set_categories.py`) is instantiated directly at 8 sites.
  `group_modules.py` (`restrict_to` on the automorphism group, `as_automorphism`) constructs `CategoricalIsomorphism(parent, forward, inverse)` by hand under the plain Mor, with the default `verify=True` that composes both ways at construction (`OWN-22`). **Policy search:** `OWN-14`, `OWN-15`--`OWN-17`, `ARC-07` and the *Runtime classes only realize the presented constructions* section of `AGENTS.md`; none admits a second host for the arrows of one Mor.
  A host whose arrow carries data the Mor's generated type does not declare (a scalar-extension source morphism, a localization) is the datum of a Mor operation, as the module operations above now are.
  **Owner and delta:** each host's arrow is the Mor's element class applied to its defining data, `parent.element_class(parent, datum, ...)`, reached through a private operation of that Mor; linearity, equivariance or invertibility that the construction gives is passed as its premise (`linearity_premises` for module arrows, `_from_known_inverse_pair` for isomorphisms), never checked at construction.
  **Closure:** the two tells list no host instantiated with a Mor parent, and `rg -n "CategoricalIsomorphism\(" src/dzack_research/preamble` lists no construction outside the core Mor.

- [ ] **`classifying-categories-have-an-object-set`**. **Needs:** none.
  **Violated statement:** `lean-categories` FOUNDATIONS, Definition 34.1: an action of `G` on `X` is "a functor `BG -> C` selecting `X`, where `BG` is the one-object groupoid associated with `G`"; `CAT-01`: an operation is placed by its mathematical domain.
  **Evidence:** `BG` is a small category whose object set is the one-point set `{*}`. `ClassifyingCategory` (`group/classifying_categories.py`) has `object()` and `an_object()` but no `object_set()`, which the tree states for discrete categories (`abstract_categories/functors.py`), fixed Mor categories (`abstract_categories/mor_categories.py`) and products (`abstract_categories/products.py`). `Groups.S(3).classifying_category().object_set()` raises `AttributeError` (2026-10-08). `tests/constructions/test_g_object_mor_construct.sage` and `test_group_module_morphism_surface_construct.sage` read the component of an equivariant map's natural transformation at the element of that set.
  **Policy search:** `CAT-01`, `ARC-07` and *A supercategory entry presents a formalized inclusion* in `AGENTS.md`; none places the object set of a small category anywhere but on the category.
  **Owner and delta:** `ClassifyingCategory.object_set()` is the one-point object of `Sets()` whose element is `object()`. **Closure:** `next(iter(Groups.S(3).classifying_category().object_set()))` is `Groups.S(3).classifying_category().object()`, and `tests/constructions/test_g_object_mor_construct.sage` runs alone with no `AttributeError` from `object_set`.

- [ ] **`equivariant-module-maps-give-their-natural-transformation`**. **Needs:** `modules-over-a-group-algebra-keep-the-module-axioms`, `classifying-categories-have-an-object-set`. **Violated statement:** `AGENTS.md` (*Group modules are `Modules(R[G])`*): "`GObjects(G, Modules(R)) ≃ Modules(R[G])` as an explicit equivalence"; `lean-categories` FOUNDATIONS, Definition 34.1 (an action is a functor `BG -> C`). **Evidence:** a map of actions is a natural transformation between the action functors `BG -> C`. `EquivariantMorphismMethods.natural_transformation` (`group/g_objects.py`) returns that `NaturalTransformation`, whose `source()`, `target()` and `component()` the expectation files read; `GroupModuleMorphismMethods.natural_transformation` (`group_modules.py`) returns `NaturalTransformation(...).morphism()`, the arrow of the functor category, so one notion answers two kinds of object across the equivalence.
  Its one consumer, `_RestrictionAlongGroupInclusionFunctor._apply_morphism` (`group_modules.py`), applies the `GObjects` Mor to that arrow.
  Unprobed: no `R[G]`-module constructs while `modules-over-a-group-algebra-keep-the-module-axioms` is open.
  **Policy search:** `ARC-07`, `OWN-14` and *Group modules* in `AGENTS.md`; none admits a second result kind for the same transformation.
  **Owner and delta:** `GroupModuleMorphismMethods.natural_transformation` returns the `NaturalTransformation` between the action functors; the restriction functor constructs the arrow of `GObjects(G, Modules(R))` from the equivariant map's underlying module map.
  **Closure:** `tests/constructions/test_group_module_morphism_surface_construct.sage::test_group_module_identity_gives_the_identity_natural_transformation` passes alone.

- [ ] **`graded-modules-ask-their-mor-of-the-endpoints`**. **Needs:** none.
  **Violated statement:** `ARC-07`: "The morphisms from `A` to `B` are asked of the endpoints, `A.Mor(B)`, so the owned hook of their category chooses the object.
  A category is named at the call site only when the morphism deliberately lives in a coarser owned category."
  **Evidence:** a morphism of graded modules preserves degree: `lean-categories` presents graded `R`-modules as `GradedObject ι (ModuleCat R)` (`LeanCategories/Modules/Graded.lean`). For `M = GradedModules(QQ).an_object()`, `M.Mor(M)` is `OwnedModuleMor`, the Mor of `Modules(QQ)`, while `GradedModules(QQ).Mor(M, M)` is `OwnedGradedModuleMor` (2026-10-08). The hook `Modules.ParentMethods.Mor` (`modules/pure/modules.py`) names `Modules(self.base_ring())`, and no graded level declares its own hook, as the lattice level (`lattices.py`) and `Modules(R[G])` (`group_modules.py`) do.
  **Policy search:** `ARC-07`, `CAT-01` and `OWN-14`; none makes the ungraded Mor the answer of a graded module's endpoint hook.
  **Owner and delta:** the graded-module level declares the endpoint hook, so `M.Mor(N)` for graded modules is `GradedModules(R).Mor(M, N)`; the ungraded maps are asked as `Modules(R).Mor(M, N)`. **Closure:** `M.Mor(M) is GradedModules(QQ).Mor(M, M)` for `M = GradedModules(QQ).an_object()`, and `2 * M.Mor(M).identity()` preserves degree.

- [ ] **`objects-of-sets-answer-their-endomorphisms`**. **Needs:** none.
  **Violated statement:** `ARC-07` (quoted above); `End(X) = Mor(X, X)` and `Aut(X) = Map_{C^≃}(X, X)` (`lean-categories` FOUNDATIONS, Definition 2.4) are asked of `X`. **Evidence:** `Sets.Δ[0].End()` raises `AttributeError` (2026-10-08). Objects of `Sets()` have the hook `Mor` (`sets/set_categories.py`, `ParentMethods`) but no `End` or `Aut`; objects of `Modules(R)` (`modules/pure/modules.py`), `Groups()` (`group/groups.py`) and `Modules(R[G])` (`group_modules.py`) declare both.
  `tests/constructions/test_mor_categories_construct.sage` builds every specimen from `Sets.Δ[0].End()`. **Policy search:** `ARC-07`, `CAT-01`; the category form `Sets().End(X)` names the category at the call site, which `ARC-07` reserves for a coarser category.
  **Owner and delta:** an object asks its endomorphisms and automorphisms through the same hook that chooses its Mor, so `X.End()` and `X.Aut()` are those of the category that `X.Mor(X)` selects.
  **Closure:** `Sets.Δ[0].End()` is `Sets().End(Sets.Δ[0])`, and `tests/constructions/test_mor_categories_construct.sage` runs alone with no `AttributeError` from `End`.

- [ ] **`algebra-arrows-are-ring-arrows`**. **Needs:** none.
  **Owner and delta:** a unital associative `R`-algebra is a ring, and the forgetful functor `Alg^ua_R -> Rings` sends an algebra map to a ring map.
  The arrow type of `Algebras(R).Associative().Unital().Mor` does not inherit the arrow type of `OwnedRings().Mor`, so `is_group_algebra_augmentation` and `is_group_algebra_subgroup_inclusion` are stated twice: on `RingMorphism` (`rings/ring_foundation.py`) and on `UnitalMultiplicativeAlgebraMorphism` (`algebras/algebras.py`), where the restriction and induction functors of `Modules(ZZ[G])` read them from the augmentation `ZZ[G] -> ZZ`. **Closure:** the two predicates are stated once, on the ring arrow type, and the augmentation of `ZZ[C2]` answers both through inheritance.

- [ ] **`power-algebra-identity`**. **Needs:** none.
  **Owner and delta:** `Mor(A, A).identity()` of a power algebra (`algebras/power_algebras.py`, `identity`) builds the identity from the identity of the generating module and fails, because the power algebra has no chosen module resolution; observed on the exterior algebra on 2026-10-07. The identity of `A` is an arrow of the algebra Mor that needs no chosen resolution.
  **Closure:** `E.Mor(E).identity()` of the exterior algebra of `QQ^2` constructs and composes with itself to itself.

- [ ] **`modules-call-on-a-set-is-the-free-module`**. **Needs:** none.
  **Owner and delta:** `Modules(R)(S)` for an object `S` of `Sets()` is the free `R`-module on `S`, the value of the free functor, the same object as `Modules(R).free_module(S)`. `Modules._call_` (`modules/pure/modules.py`) reads its one argument as a scalar action and fails on a set with `AttributeError: codomain`. The routing is a `match` on `datum in Sets()` against a scalar action.
  **Closure:** `tests/groups/test_g_objects.sage::test_the_averaging_operator_of_s3_squares_to_six_times_itself_and_kills_augmentation` passes alone.

- [ ] **`unital-algebras-supply-their-unit`**. **Needs:** none.
  **Owner and delta:** a unital algebra's unit is part of its defining data, established at construction.
  The contract `one` is stated once, on unital magmas (`Magmas.Unital.ParentMethods.one`, `group/magmas.py`), which monoids and unital algebras declare, so `Algebras.Unital.ParentMethods.one` precedes it in every unital associative algebra.
  The closure test now reaches the unit of the centre of `QQ.matrix_space(2)` (`_center_algebra`, `algebras/algebras.py`) and fails there: `inclusion(center.one())` raises `TypeError: [0] fails to convert into the map's domain Free module on {0,...,0} over Rational Field` (observed 2026-10-07), so the centre's `one` is not an element of the module its inclusion starts at.
  Not yet observed: whether `de_rham_algebra` (`algebras/restricted_graded_algebras.py:195`) reaches a concrete `one`; it raised `NotImplementedError: abstract method one` while the abstract contract sat on monoids.
  **Closure:** `tests/algebras/test_algebra_preservation.sage::test_center_of_the_two_by_two_matrix_algebra_is_the_scalars` passes alone, and `de_rham_algebra` constructs.

- [ ] **`derivation-spaces-read-declared-data`**. **Needs:** none.
  **Owner and delta:** `DerivationSpace` (`algebras/derivations.py`) reads `_selected_module_presentation`, which no level declares (`modules/finitely_presented_modules.py`); it asks the module for its selected presentation through the public resolution accessor.
  The graded derivation `_element_constructor_` (`algebras/derivations.py`) constructs a derivation from a dict of generator images, as every other Mor of the tree does.
  **Closure:** a derivation space of a finitely presented algebra constructs, and a graded derivation is constructed from `{generator: image}`.

- [ ] **`group-resolution-augmentation-terminates`**. **Needs:** none.
  **Owner and delta:** the augmentation of the selected resolution of a group is a morphism of `Modules(ZZ[G])` from its degree-0 term to `ZZ`. `Groups.C(2).selected_group_resolution().augmentation()` raises `RecursionError` in the cardinality of a `FiniteOrderedSet`. **Closure:** that call returns the augmentation, whose image is `ZZ`.

- [ ] **`resolution-truncations-in-the-session`**. **Needs:** none.
  **Owner and delta:** a chosen resolution is truncated at an index in `ℕ ∪ {∞}`, where `∞` is a cofibrant replacement (`CAT-29`). `Resolutions` takes `Infinity` (`abstract_categories/resolutions.py:25`), but the session star import binds neither `Infinity` nor `oo`. So `tests/categories/test_resolution_categories.sage:9` imports it from `sage.rings.infinity` (TL01). The truncation index is an ordinal `<= omega`, and the session binds the ordinal `omega` (`sets/cardinals.py`); `Resolutions` takes the session ordinal, not Sage's `Infinity`. **Closure:** `tests/categories/test_resolution_categories.sage` passes the test lint.

- [ ] **`prime-prolongations-from-p-adic-embeddings`**. **Needs:** none.
  **Violated statement:** `CON-08`: a Frobenius element at a specific prime of `Kbar` is selected by its selecting datum, and the preamble has no stateless constructor of that datum.
  A Frobenius element is determined only up to that choice (`IsArithFrobAt`, `Mathlib/RingTheory/Frobenius.lean`). `frobenius(p)` without one restricts only to abelian stages.
  **Evidence:** a query-order-dependent default prolongation was rejected on review: on two stages that are not nested and share a subfield `M`, the two contractions to `M` can differ, and then no prime of the compositum lies over both.
  A stateless coherent prolongation needs an embedding `iota: Kbar -> Qbar_p`, with `P_L = {x in O_L : |iota(x)|_p < 1}`. COMPLAINTS.md, *No embedding of the algebraic closure into Qbar_p is represented*. **Policy search:** `CON-08` (a choice is represented by its selecting datum) and `ARC-13` (no structure from call history) were searched; both forbid a hidden or history-dependent default.
  **Owner and delta:** `PrimeProlongation` constructed from a represented `iota: Kbar -> Qbar_p`, stateless and coherent under contraction by construction.
  **Closure:** `G.frobenius(7, prolongation=PrimeProlongation.from_p_adic_embedding(iota))` constructs and restricts to a non-abelian stage such as the splitting field of `x^3 - 2`.

- [ ] **`adopted-rings-declare-their-construction-data`**. **Needs:** none.
  **Violated statement:** `AGENTS.md`, *Dynamic peeking is prohibited*: "Every use of `setattr` is suspect ... declare the datum at the category level that introduces it, establish it in that level's constructor"; *How the preamble presents the mathematics*: "a constructor that calls `Parent.__init__` instead of `super().__init__`". **Evidence:** `_OwnedAlgebraParent.__init__` (`algebras/algebras.py:3239`) stores each entry of `construction_data` with `setattr`, so a level's datum on an adopted ring is a field no class declares.
  `_OwnedRingParent.__init__` (`rings/ring_foundation.py:3820`) calls `Parent.__init__` directly.
  **Policy search:** `OWN-06` declares the adopted engine ring as a private adapter; it does not permit undeclared fields.
  The root alone owns host initialization (*Addendum: private Sage-runtime realization*); whether `_OwnedRingParent` is that root or a level below it is not stated at the class.
  **Owner and delta:** each datum of an adopted ring or algebra is established by the constructor of the level that introduces it and threads by cooperative `super().__init__`; host initialization happens once, at the root.
  **Closure:** `rg -n "setattr\(self" src/dzack_research/preamble/categories/algebras/algebras.py` lists no site in `_OwnedAlgebraParent`, and `_OwnedRingParent.__init__` reaches `Parent.__init__` only through the root.

- [ ] **`an-object-lies-in-several-slices`**. **Needs:** none.
  **Violated statement:** `OWN-16`: "Construct `X=(M,d)` through the immediate category owner on the data of the exact `M` received"; `CAT-20`: a construction on a category is parameterized by it and declares it, so `C/X` and `C/Y` are two constructions on `C`, each adding its own arrow.
  **Evidence:** with `X = QQ["x"].affine_spectrum()` and `Y = X.relative_spectrum(id)`, an object of `Schemes(QQ)/X`, `Schemes(QQ).as_slice_object(Y)` raises `AssertionError: cannot add the data ['slice_arrow', 'slice_category'] to ...` (`Objects.ParentMethods._with_structure`, `abstract_categories/objects.py`). Every slice level stores its arrow under the one name `slice_arrow` (`SliceCategory.ParentMethods`, `abstract_categories/arrow_categories.py`), and every coslice level under `coslice_arrow`, so an object of `C/X` cannot also be constructed as an object of `C/Y`, and `slice_arrow()` on such an object could name only one of its two arrows.
  The same holds for `arrow()`, which the protected expectations ask of slice and coslice objects: the finite Galois stage `F_q -> F_{q^d} -> Fbar_q` (`group/profinite/galois_quotient.py`) is an object of a coslice and of a slice, and `arrow()` on it names one of the two arrows only by the method resolution order.
  **Policy search:** `CON-16`/`OWN-15` make `(A, p)` its own object on the data of `A`; neither limits `A` to one chosen arrow.
  `CAT-16` places `C/X` over `C` by its projection; nothing in it identifies the slices over different objects.
  The placement ruling of 2026-10-07 (`C/X` declares `C`) does not state how two slice levels share one object.
  **Owner and delta:** `SliceCategory` and `CosliceCategory` record the arrow of each slice level with its slice category, so that one object is an object of `C/X` and of `C/Y` at once and the arrow it has as an object of each is asked of that slice category.
  **Closure:** `Schemes(QQ).as_slice_object(Y)` is an object of `Schemes(QQ)/Spec(QQ)` and of `Schemes(QQ)/X`, and as an object of each slice it answers the arrow of that slice: `Y -> Spec(QQ)` and `Y -> X`.

- [ ] **`slice-objects-answer-the-set-invariants-of-their-underlying-object`**. **Needs:** none.
  **Violated statement:** `AGENTS.md`, *How the preamble presents the mathematics*: "every set-theoretic answer — cardinality, finiteness, countability, the owned `Sets()` placement, membership, enumeration — is *inherited through the construction*"; `SetSubobjectCategory`: "its points, membership and cardinality are those of `A`". **Evidence:** with `points = Sets.Δ[2]`, `points.power_set()((points(0), points(1))).cardinality()` raises `AssertionError: cannot compute the cardinality`, while its domain is in `FiniteSets` and has cardinality 2; the protected expectation `tests/objects/test_power_set_of_a_three_element_set.sage::test_the_boolean_operations` asks for 2. `520ffee4d8` removed the categories of `A` from `(A, p)` under the owner's ruling of 2026-10-08, and no level of `C/X` answers the set invariants of `U(A, p) = A`. **Policy search:** the ruling of 2026-10-08 (`module-and-algebra-slice-objects-lie-in-their-slice`) places `(A, p)` in `C/X` and its supercategories only; it does not state how the set invariants of `A` reach `(A, p)`. `CON-07` keeps a computed membership answer out of placement; finiteness of `A` is placement by `A`'s construction.
  **Owner and delta:** `SliceCategory` (`abstract_categories/arrow_categories.py`) or the root route `Objects.ParentMethods._with_structure`, as the owner rules: an object `(A, p)` of `C/X` answers cardinality, finiteness, countability, membership and enumeration as `A` does.
  `Lattices(ZZ).represents` then asks `vectors_of_square(value)` directly.
  **Closure:** `test_the_boolean_operations` passes; `Lattices(ZZ)([[-1,0,0],[0,-1,0],[0,0,-1]]).vectors_of_square(-6).cardinality()` is 24.

- [ ] **`module-and-algebra-slice-objects-lie-in-their-slice`**. **Needs:** `an-object-lies-in-several-slices`. **Violated statement:** `ARC-08`: "category placement follows construction, never a computed answer"; `CON-07`: "A property is placement: the object is constructed in the property category".
  The owner's ruling of 2026-10-08 applies both to slices: an object of `C/X` built from an arrow `p: A -> X` lies in `C/X` and its supercategories only, and the finer categories that hold `A` are facts about `A`. **Evidence:** on 2026-10-08, `AbsoluteGaloisGroup(GF(5)).finite_extension(3).category()` is the join of `(GF(5)/Fields)/R`, with `R` the algebraic closure of `GF(5)`, with `CommutativeAlgebras`, general modules and `FiniteSets`. The algebra owner's `_with_structure` (`algebras/algebras.py`) builds the slice and coslice object through `_algebra_structure_on` with the algebra's own categories, and the module owner's `_with_structure` (`modules/pure/modules.py`) builds it through `_module_with_structure` on the module's presentation route, so both place `(A, p)` in the meet with the categories of `A`. The root route (`Objects.ParentMethods._with_structure`) places it in `C/X` alone.
  **Policy search:** `OWN-16` constructs `(A, p)` on the data of `A`, which the owners keep; no rule places `(A, p)` in a category of `A` finer than `C`. **Owner and delta:** the `_with_structure` of the module and algebra owners.
  The object they construct for a slice or coslice level is an object of the added categories and their supercategories only; the realization of `A` stays its private computation.
  **Closure:** `AbsoluteGaloisGroup(GF(5)).finite_extension(3).category()` is `(GF(5)/Fields)/R`, where `R` is the algebraic closure of `GF(5)`, and `test_galois_construct.sage::test_the_absolute_galois_group_of_a_finite_field` passes.

- [ ] **`cat-declares-the-owned-objects`**. **Needs:** none.
  **Violated statement:** `AGENTS.md`, *The preamble presents categories through its own classes*: "Sage's classes stay unmodified and are consumed, not extended"; *How the preamble presents the mathematics*: "A non-root level that imports/names an implementation base from below ... has broken the construction chain"; `CAT-15`: the declaration is the immediate category one step down.
  **Evidence:** `Cat.super_categories()` (`abstract_categories/cat.py:289`) returns Sage's `Objects()`. So `CategoryObject` (`cat.py`) names the owned root `Objects.ParentMethods` as its base, and `_implementation_with_engine` (`owned_category.py:1310`) reads Sage's `_doccls` record and anchors by `issubclass` to place that engine in the MRO of a Sage-built owner.
  Declaring the owned `Objects` recurses at import: `_init_cat_object` calls `CategoryObject._init_category_(self, _cat())`, and `Objects()` records `Cat()` while `Cat()` is still under construction.
  **Policy search:** the *Addendum: private Sage-runtime realization* permits one host mapping at its owner; it does not permit an owned category to declare a Sage category.
  `DEV-65` asks for an owner ruling where the bootstrap order and the declaration rule conflict.
  **Owner and delta:** `Cat` and the bootstrap in `owned_category.py`. `Cat` declares the owned `Objects`, the objects of `Cat` inherit the root through that declaration, and the `_doccls` read and the `issubclass` anchor in `_implementation_with_engine` are deleted.
  **Closure:** `Cat().super_categories() == [Objects()]` with the owned `Objects`; `_implementation_with_engine` (`owned_category.py`) anchors the engine at the owner's MRO alone, with no read of `_doccls` and no `issubclass(engine, base)` anchor.

- [ ] **`covering-families-cover-their-space`**. **Needs:** `an-object-lies-in-several-slices`. **Violated statement:** `tests/constructions/test_locally_ringed_space_covering_family_construct.sage::test_affine_line_builds_its_identity_covering_family`: `line.covering_family((line,), (identity,), {}, ambient_chart_index=0).covered_object() is line`. **Evidence:** `LocallyRingedSpaces.ParentMethods.covering_family` (`schemes/ringed_spaces.py`) builds the family in the site `LocallyRingedSpaces().SliceOver(line)`, and `_ringed_covering_family` (`schemes/covering_families.py`) takes `site_category.an_object()` as the target.
  That target is the slice object `(line, id)`, a new object, so `covered_object()` is not `line`. The assertion also fails on `a4184c5ebd`. **Policy search:** `CON-16` and `OWN-15` make `(X, id_X)` an object of its own; `an-object-lies-in-several-slices` owns how one object is an object of several slices.
  **Owner and delta:** `covering_family` and `_ringed_covering_family`, with the gluing and Čech consumers.
  A covering family of `X` answers `X` as its covered object, the image of the terminal object `(X, id_X)` of the site under the projection to `LocallyRingedSpaces()`. **Closure:** the test passes.

- [ ] **`gluing-accepts-isomorphisms-on-overlaps`**. **Needs:** none.
  **Violated statement:** `tests/constructions/test_distinguished_affine_cover_cech_and_gluing_construct.sage::test_cover_restricts_and_glues_polynomial_algebras` glues along the identity `z -> z` of `R_{x(1-x)}[z]`, and `test_cover_restricts_and_glues_modules` glues along multiplication by `x`, a unit on the overlap `D(x(1-x))`. **Evidence:** `_verify_pairwise_transitions` (`schemes/gluing.py:4403`, `5404`) asks `transition not in source.module_category().Core().Mor(source, target)` and `transition not in Algebras(R).Associative().Unital().Core().Mor(source, target)`, and raises `TypeError: cannot glue along Generic morphism` for both transitions, on the branch and on `a4184c5ebd`. The membership of an isomorphism in the Mor of the core is not decided from the morphism.
  **Policy search:** `DEF-06` decides a predicate on the data that determines it; *Construction is instant* makes a well-definedness check a validator that bails unless strict checking is on.
  No rule refuses an isomorphism because a membership test cannot see it.
  **Owner and delta:** the gluing constructions in `gluing.py` and the core `Mor` membership.
  Gluing stores the transitions; the isomorphism condition is a validator, and the membership of an isomorphism in the core's `Mor` is decided from the stated inverse.
  **Closure:** both tests construct their sheaves.

- [ ] **`base-change-structure-morphisms-land-in-their-mor`**. **Needs:** none.
  **Violated statement:** `tests/schemes/test_base_change_of_affine_schemes.sage::test_base_change_sends_the_identity_to_the_identity` and the three sibling tests in that file.
  **Evidence:** `_structure_morphism_rule` (`schemes/schemes.py:5488`) returns `mor(mor.domain().structure_morphism())`; the structure morphism lies in another `Mor` than `mor`, so the rule check at `schemes.py:1620` raises `AssertionError: cannot make a morphism ... from the construction rule`. **Policy search:** `OWN-16` and the threading rule under *How the preamble presents the mathematics* require endpoints and arrows to agree with their construction; no rule admits a realization rule that answers in another `Mor`. **Owner and delta:** `_structure_morphism_rule` and its callers in `base_change.py` and `complete_intersections.py`. The structure morphism of a base-changed scheme is constructed in the `Mor` of the base change square.
  **Closure:** the four tests of `test_base_change_of_affine_schemes.sage` pass.

- [ ] **`native-free-algebras-answer-their-variable`**. **Needs:** none.
  **Violated statement:** `AGENTS.md`, the banned-language replacement index: a bare `generators` is banned, and the replacement is `algebra_generators`; *Every name states the structure it belongs to*: "A bare `generators` or `dual` is ill-defined the moment an object sits in more than one category".
  The session spelling of the variable of a polynomial algebra is `algebra_generator`. **Evidence:** `test_distinguished_affine_cover_cech_and_gluing_construct.sage` spells the variable `ring.algebra_generator("x")`, and its route raises `AttributeError` inside `distinguished_open_cover`, which asks the owned `QQ["x"]`, a `_NativeFreeAlgebraParent` (`algebras/free_algebras.py`), for `.gen()`. The tell `rg -n "\.gen\(\)" src/dzack_research/preamble` lists the population, among them `schemes/cyclic_covers.py:603` and `schemes/geometric_cohomology.py:1384`; each site is read for whether its receiver is an owned algebra.
  `tests/schemes/test_cover_atlas.sage` calls `QQ["x"].gen()`, the banned spelling.
  **Policy search:** the banned-language index and *Every name states the structure it belongs to* decide the spelling; no rule keeps a bare `gen` on an owned algebra.
  **Owner and delta:** the preamble callers of `.gen()` on owned algebras ask `algebra_generator`, and `tests/schemes/test_cover_atlas.sage` uses `algebra_generator`. **Closure:** `rg -n "\.gen\(\)" src/dzack_research/preamble` lists no call on an owned algebra, and `test_distinguished_affine_cover_cech_and_gluing_construct.sage` passes its cover construction.

- [ ] **`literal-sets-route-by-membership`**. **Needs:** none.
  **Violated statement:** `AGENTS.md`, *Dynamic peeking is prohibited*: "`isinstance` ... explicitly prohibited in mathematical code in the preamble"; "Categorical containment is typing information.
  Write `assert X in C`". **Evidence:** `Set()` (`sets/set_categories.py:1844`) routes by `isinstance(source, _FiniteLiteralSet)` and `isinstance(source, Parent)`, and `_FiniteLiteralSet.__eq__` (`set_categories.py:1820`) by `isinstance(other, _FiniteLiteralSet)`. The tell `rg -n "isinstance" src/dzack_research/preamble/categories/sets/set_categories.py` lists 19 sites on 2026-10-08. **Policy search:** the exceptions are `__contains__`, `_element_constructor_`, a declared host protocol and `TYPE_CHECKING`; `Set()` is a public constructor and none of them.
  **Owner and delta:** `Set()` and the finite literal set.
  The route matches on membership in `Sets()`, `FiniteSets()` and `EnumeratedSets()`, and equality of literal sets is decided in `__eq__` on their points.
  **Closure:** the tell lists no site outside the permitted exceptions.

- [ ] **`marked-schemes-construct-on-the-owner-route`**. **Needs:** none.
  **Violated statement:** `OWN-16`: "Construct `X=(M,d)` through the immediate category owner on the data of the exact `M` received".
  **Evidence:** `log_pairs.py:45`, `log_pairs.py:130` and `ade_surfaces.py:274` construct through `_scheme_with_structure` (`schemes/schemes.py:1734`), a second construction path beside `Objects.ParentMethods._with_structure`, which slices and `Schemes` objects use.
  **Policy search:** `OWN-14` keeps one authority for the general construction; no rule keeps a scheme-specific copy of it.
  **Owner and delta:** log pairs and ADE surfaces add their datum through the owner's `_with_structure`, and `_scheme_with_structure` is deleted.
  **Closure:** `rg -n "_scheme_with_structure" src/dzack_research/preamble` lists no site.

- [ ] **`arrow-class-subcategories-admit-their-arrows`**. **Needs:** none.
  **Violated statement:** `tests/constructions/test_slice_coslice_archive.sage::test_superobjects_coverings_and_covered_objects_keep_distinct_arrow_classes`: `Sets().CosliceUnder(one)(inclusion) in Sets().Superobjects(one)` for the injection `inclusion: {*} -> {a, b}`. **Evidence:** the membership is `False` on the branch and on `a4184c5ebd`; the cause is not located.
  **Policy search:** `CAT-29` and *Property subcategories vs data subcategories* make the arrow class a property of the coslice object, which its arrow decides.
  **Owner and delta:** `Superobjects`, `CoveringObjects` and `CoveredObjects` in `abstract_categories/arrow_categories.py`. An object of `C/X` or `X/C` lies in the arrow-class subcategory when its arrow lies in that class.
  **Closure:** the test passes.

- [ ] **`restricted-algebras-are-restricted-modules`**. **Needs:** none.
  **Violated statement:** `AGENTS.md` (*Threaded specialization and universal constructions*): "A specialization inherits or composes the general construction; it never maintains a parallel implementation"; `AGENTS.md` (*Enrichment is of two kinds*): "The construction chain makes the structured object an object of its weaker categories."
  **Specimen (2026-10-08):** `ZZ.fractional_ideal(2).inclusion()` raises `AttributeError: '_RestrictedScalarsAlgebraParent_with_category' object has no attribute 'module_over_extension'`. `_fraction_field_as_module` (`modules/fractional_ideals.py`) forms `QQ.regular_module().restrict_scalars(ZZ -> QQ)`; the regular module of `QQ` is `QQ` itself, so `restrict_scalars` resolves to the algebra operation (`algebras/algebras.py`), whose result `_RestrictedScalarsAlgebraParent` (`algebras/restricted_scalars.py`) is built beside the restricted module and does not answer the restricted-module operations `module_over_extension`, `wrap` and `extension_ring` of the module route (`modules/pure/modules.py`). The inclusion of every fractional ideal into `Frac(R)` reads `K` over `R` through those operations and so does not construct.
  **Policy search:** `OWN-14`, `OWN-15`--`OWN-17`, `CAT-16` and the *Every declaration is the immediate one* section of `AGENTS.md`; none admits a restricted algebra whose underlying `R`-module is not the restriction of the underlying `S`-module.
  **Owner and delta:** for `f: R -> S` and an `S`-algebra `B`, `Res_f(B)` is constructed on `Res_f(U_S B)`, the restricted module, and adds only the multiplication of `B`, so its underlying `R`-module answers `module_over_extension()` with `U_S B`. **Closure:** `ZZ.fractional_ideal(2).inclusion()` constructs, sends `6` to `6`, and its `lift` sends `4` to the ideal element `4` and `1/2` to no preimage.

- [ ] **`internal-mor-inclusion-starts-at-the-mor-module`**. **Needs:** none.
  **Violated statement:** `AGENTS.md` (*Mathematical model before representation*): "A presentation is not the object that it presents"; the expectation `tests/constructions/test_internal_mor_modules_construct.sage` asserts `inclusion.domain() is homs` for `homs = ZZ.free_module(2).Mor(ZZ.free_module(1))`. **Specimen (2026-10-08):** `homs.inclusion_into_generator_maps()` is an element of `Emb(Free module on {0,...,1} over Integer Ring, ...)`; its domain is the presented model that `_internal_mor_model_data` (`modules/internal_mor.py`) computes as a kernel or a cokernel, not `homs`, so `inclusion(homs.zero())` raises `NotImplementedError: please implement _an_element_ for Mor(...)` while converting `homs.zero()` into the model.
  **Policy search:** `OWN-14`, `OWN-15`--`OWN-17` and the *Runtime classes only realize the presented constructions* section of `AGENTS.md`; none admits a presentation standing as the domain of an operation of the object it presents.
  **Owner and delta:** `inclusion_into_generator_maps()` (`modules/pure/modules.py`) is the monomorphism `Mor_R(M, N) -> N^{gens(M)}` sending a linear map to its generator images, with domain the Mor module itself; the presented model is reached from the Mor module through its selected presentation, never in its place.
  **Closure:** for `homs` above, `inclusion.domain() is homs` and `inclusion(homs.zero()) == inclusion.codomain().zero()`.

- [ ] **`brauer-characters-are-maps-on-p-regular-elements`**. **Needs:** none.
  **Violated statement:** `AGENTS.md` (*All of this holds uniformly across objects, elements and arrows*): "A morphism of $\mathbf{C}$ is an *element of* $\mathrm{Hom}_\mathbf{C}(A,B)$"; an element of `Sets().Mor(G, A)` is a function defined at every element of `G`. **Specimen (2026-10-08):** for `G = Groups.S(3)`, `G.class_function(QQ, [1, 1], representatives=[1, (1 2 3)])` returns an element of `Mor_Set(Symmetric group S_3, Rational Field)` whose value at `(1 2)` raises `ValueError: the class function on Symmetric group S_3 has no value at (1 2)`. `brauer_character()` (`modules/group_modules/group_modules.py`) builds its value this way, on the conjugacy classes of the `p`-regular elements only, so its result is an arrow `G -> A` that is undefined at every `p`-singular element.
  **Policy search:** `OWN-14`--`OWN-17`, the *Runtime classes only realize the presented constructions* section of `AGENTS.md` and *Construction is instant* (a construction trusts its caller's data, and a check is a validator); none admits a partial function as an element of `Sets().Mor(G, A)`. **Owner and delta:** the finite-group operation `class_function` (`group/groups.py`) receives values on representatives of every conjugacy class of `G`, and its validator states that the representatives meet each class once; the Brauer character of a finite-dimensional `kG`-module is an element of `Sets().Mor(G_{p'}, A)` on the subset `G_{p'}` of `p`-regular elements of `G`, reached through the subset construction of `Sets`. **Closure:** the class function above fails its validator under strict checking, and the Brauer character of a `GF(3)[S_3]`-module has domain the subset of `3`-regular elements of `S_3`.

- [ ] **`restricted-mors-decide-membership-by-their-predicate`**. **Needs:** none.
  **Violated statement:** `AGENTS.md` (*Dynamic peeking is prohibited; the category is the type*): "`getattr`, `setattr`, `hasattr`, `isinstance`, `type(...)` comparisons, `cast`, and instance-dictionary reads are explicitly prohibited in mathematical code in the preamble", and "Categorical containment is typing information.
  Write `assert X in C`. Never write `isinstance(X, SomeClassRelatedToC)`." **Evidence:** a derivation `A -> M`, a connection and a horizontal map of connections are linear maps satisfying a condition, so their Mors are restrictions of a module Mor by a predicate.
  `RestrictedMorCategoryParent` (`abstract_categories/mor_categories.py`) leaves membership to each restriction, and each one answers it by the class of the arrow: `isinstance(arrow, DerivationUnderlyingLinearMorphism)` (`algebras/derivations.py:607`), `isinstance(arrow, GradedDerivationUnderlyingLinearMorphism)` (`:1042`), `isinstance(arrow, ConnectionUnderlyingLinearMorphism)` (`modules/connections.py:538`) and `isinstance(arrow, HorizontalConnectionUnderlyingMorphism)` (`:770`), with the same test on the constructor input at `derivations.py:550`, `:959` and `connections.py:514`, `:741`. A linear map built by the module Mor that satisfies the Leibniz rule is therefore not a derivation, and the four classes must stay handwritten hosts so that the test can see them.
  Specimen: on `A = QQ[x]` the module Mor element `d/dx`, built by `A.Mor(A)` on its generator images, is not a member of the Mor of derivations `A -> A`. **Policy search:** `OWN-05`, `OWN-06`, `CON-07`, `ARC-07` and *Dynamic peeking is prohibited* admit `isinstance` only in `__contains__` on a genuinely arbitrary argument, `_element_constructor_` on permitted literal data and a documented host protocol; none admits a membership decision by the arrow's class.
  **Owner and delta:** each restricted Mor decides membership of an arrow of the module Mor by the predicate that defines the restriction (the Leibniz rule, the connection rule, horizontality), returned as the proposition when undecided; its arrows are elements of the module Mor carrying the premise that the construction gives.
  **Closure:** `rg -n "isinstance\(.*(UnderlyingLinearMorphism|UnderlyingMorphism)" src/dzack_research/preamble` lists no site, and `d/dx` built on `QQ[x]` by the module Mor is a member of its Mor of derivations.

- [ ] **`lattice-mor-stays-in-the-preamble`**. **Needs:** none.
  **Violated statement:** `OWN-03`/`OWN-04` and *The preamble is a universe over Sage* (`AGENTS.md`): "Sage objects are an implementation detail.
  The crossing happens inside owned code, at the point of computing, never in what a session receives"; the banned-language index: "`X.Mor(Y)` ... `Hom` names Sage's construction and appears only inside a private adapter that calls Sage".
  **Evidence:** `Lattices.ParentMethods.Mor` (`categories/lattices.py:1444`) returns `sage.categories.homset.Hom(self, codomain, category)` when `category` is not a subcategory of `Lattices(R)`. Specimen: for `L = Lattices.U`, `L.Mor(L, Modules(ZZ))` is a Sage `Homset`, a raw engine object in the session, where the preamble presents `Modules(ZZ).Mor(L, L)` through its own Mor category.
  **Policy search:** `ARC-07`, `API-01`, `BND-02`, `BND-05` and *Raise every constituent* (`AGENTS.md`); none admits public raw-engine egress.
  **Owner and delta:** `L.Mor(N, C)` is `C.Mor(L, N)` of the preamble category `C`, whatever `C` is; the method names no Sage construction.
  **Closure:** `rg -n "SageHom|homset import Hom" src/dzack_research/preamble/categories/lattices.py` lists no site, and `Lattices.U.Mor(Lattices.U, Modules(ZZ))` is `Modules(ZZ).Mor(Lattices.U, Lattices.U)`.

- [ ] **`augmented-algebras-retain-their-defining-data`**. **Needs:** none.
  **Violated statement:** `AGENTS.md` (*Object, structure, and representation*): "An object in a structured category must carry the data required by that category" and "Do not refine an existing object into a data-bearing category without constructing the required data."
  **Evidence:** `_augmented_algebra` (`algebras/augmented_algebras.py`) builds a new algebra on the module of the augmentation's domain and places it in `SymmetricAlgebras`, `TensorAlgebras`, `FreeAlgebras` or `AlternatingAlgebras` when the domain is in them, with the construction data of the augmentation and the algebra framing only.
  The free-algebra data those categories read, such as the generating module of `Sym_R(M)`, is not passed.
  Specimen: `AugmentedAlgebras(ZZ).an_object().augmentation()` raises `AttributeError: ... has no attribute '_generating_module'` in `SymmetricAlgebras.ParentMethods.generating_module` (`algebras/free_algebras.py`), reached when the algebra Mor of `R[x]` reads its generator images.
  **Policy search:** `CON-16`, `OWN-14` and `CAT-29`; none admits a placement in a data-bearing category whose datum is absent.
  **Owner and delta:** the augmented algebra is the augmentation's domain with its selected augmentation added, and keeps every datum its placements read.
  **Closure:** `AugmentedAlgebras(ZZ).an_object().augmentation()` returns the algebra morphism `R[x] -> ZZ`, which sends `x` to `0`.

- [ ] **`finite-galois-stages-answer-as-their-fields`**. **Needs:** none.
  **Violated statement:** `OWN-15`: "construct the weaker object first and retain that exact object as part of the stronger object's defining data"; `AGENTS.md`, *Added structure enriches an object; it never wraps one*: "every set-theoretic answer -- cardinality, finiteness, ... -- is *inherited through the construction*". **Evidence:** over `F_q` the degree-`d` stage of `G_{F_q}` is the field `F_{q^d}` with its maps `F_q -> F_{q^d} -> Fbar_q`, an object of the slice `(F_q / Fields) / e` (`group/profinite/galois_quotient.py`, `FiniteGaloisExtension`). `AbsoluteGaloisGroup(GF(5)).finite_extension(3).cardinality()` fails: the stage object (`SliceCategory.parent_class[_FiniteGaloisExtensionEngine].ObjectType`) has no `cardinality`, so the operations of `F_125` do not reach it.
  **Policy search:** `CON-16`/`OWN-15` (chosen enrichment) make the stage its own object constructed on `F_{q^d}`, which is what the code builds; neither permits the stage to lose the operations of the field it is built on.
  `CAT-15`/`CAT-16` place the slice over `Fields` by its projection, which carries no rule that hides the field's operations.
  **Owner and delta:** the stage retains `F_{q^d}` as defining data, and the operations of that field reach the stage through the construction chain of the slice.
  **Closure:** `tests/constructions/test_galois_construct.sage::test_the_absolute_galois_group_of_a_finite_field` passes.

- [ ] **`named-notions-unfolded-population`**. **Needs:** none.
  **Cited violation:** `CONTRIBUTING.md` `CAT-30` (a named notion is unfolded before it is given a category), whose violation example `VectorConfigurations` (`0a9d7f4dc9`) is being retired on branch `port/families-of-lattice-vectors`. A read-only population audit (2026-10-14; rerun: `grep -rnE -A2 "^class \w+\((Owned(Parameterized)?Category|OwnedCategoryOverBaseRing)\)" src/dzack_research/preamble/categories | grep -iE 'r?""".*(chosen|selected|family|families|subset|marked|pointed|together with|equipped|carrying|with (a|one) |label|tuple|point)'`) found category classes whose own docstrings unfold to families, subsets, markings or decorated data.
  **Clear candidates (families or decorated data):** `CoxeterDiagrams` (`coxeter_diagrams.py:318`; a symmetric family `V x V -> Card`, isomorphisms the transporter under `Sym(V)`; used by the port's `edgewalk_extensions.py` and 11 protected test files), `RootedCoxeterDiagrams` (`:1481`; a family `V -> L`, the `VectorConfigurations` shape), `SatakeDiagrams` (`satake_diagrams.py:110`; a subset and an automorphism of `D`), `LabelledGraphs`/`LabelledDigraphs` (`graph_categories.py:313/369`; colourings `V -> Lambda`, `E -> Lambda`). **Owner ruling (2026-10-14, now in `CAT-30` and `AGENTS.md`):** an object with an arrow IS a slice or coslice object, several arrows via (co)slicing over pullbacks/pushouts, and pairs \((X, x\in F(X))\) are objects of the Grothendieck construction \(\int F\) with element properties as full subcategories.
  So the chosen-datum entries below are in scope of this node as well: `CyclicGroups` (coslice under \(\mathbb Z\)), `PermutationGroups`, `GeneratedSubgroups`, `NumberFieldsWithChosenPrimitiveElement`, `OrdersWithChosenIntegralBasis`, `RootLattices`, `PositiveConeComponents`, `OrbitRepresentativeSets`, `LogPairs`, `CoveringFamilies`, and the subobject categories `ModuleSubobjects`, `Subgroups`, `PredicateSubgroups`, `PredicateSubrings`, `ClosedSubschemes`, `PrimitiveIsotropicSubobjects`, `DiscriminantSubmodules`, `OpenAbsoluteGaloisSubgroups`, `IdealMetricDuals`; uncertain: `GroupsWithChosenFreeBasis`, `AbsoluteGaloisGroups`, `InvertibleSheavesWithChosenTrivialization`, `ZariskiCoveringFamilies`, `DirectSumObjects`, `IsotypicDecompositions`, `ProjectivePointBlowups`, `ToricFixedPointBlowups`, `FixedCardinalitySubsetSets` (the last three are `CAT-28` territory).
  Each is checked against whether `lean-categories` formalizes the (co)slice / Grothendieck construction it needs, requested there if not.
  **Delta:** after the ruling, retire each confirmed class into the owner its unfolding names (families + group-action stabilizers/transporters, subobjects, coslices, comma objects), with its protected-test lines corrected only where the ruling declares their mathematics wrong.
  Out of scope for the sage-indefinite-port work except `CoxeterDiagrams`, whose port consumer must migrate with it.

- [ ] **`realization-methods-reach-their-category-operations`**. **Needs:** none.
  **Violated statement:** `OWN-14` ("A leaf may not hide an inherited operation ... or add a second implementation") and the contract of `refine.RealizationHook`: the owned runtime puts the category's method classes before the realization, so a realization supplies a value through a hook, never through a same-named public method.
  **Evidence:** the population tell executed 2026-10-15 over lattice isometry, embedding and marked-lattice core Mors, set and module Mors and automorphism groups, rings and finite groups (COMPLAINTS.md, *A realization's class method is unreachable behind a category operation of the same name*, which lists the dispositions).
  The centralizer, the core count of bijections, and the duplicated module-automorphism identities and Mor-module linear combinations are repaired.
  **Policy searched:** `OWN-05`, `OWN-14`, `OWN-22`, `CAT-01`, `ARC-07`, `LEX-11`, `DEV-65`. **Remaining delta:** the residue of the two readings (`ARC-07`, owner ruling 2026-10-16; the dispatch is delivered: each object-level owner of `Mor`, `End`, `Aut`, `Mono` and the identity of every Mor realization is declared `@object_level` (`mor_foundation.ObjectLevelOperation`), which sends a call whose arguments are objects of its receiver regarded as a category to the category-level packet operation): calling a fixed Mor on one of its own arrows, `end(f)`, answers `f` itself, which the owner ruling of 2026-10-16 at `CON-17` confirms (a Mor admits its own arrows unchanged and the defining data of new ones; an arrow of another Mor arrives only through a functor).
  The protected `tests/constructions/test_mor_categories_construct.sage` asks `end(identity) is end.object(identity)` and then asks `arrow.arrow()`, `arrow.source_object()` and `arrow.Mor(arrow)` of that value (lines 27-61), which presumes a separate arrow-object of the category `End(Δ0)`; whether an object of a Mor category is the arrow itself or such a wrapper is not decided by the ruling and stays a question for the owner, recorded here with the lines that ask it.
  Objects of `Cat` that represent a category (`Cat().object(H)`) and objects of discrete categories keep their undecorated object-level `Mor`. Every fixed Mor is placed in the owned `Sets()` (`CategoricalMor.__init__`), and `LatticeIsometryMor`, `LatticeEmbeddingMor` and `CoreMor` supply only `_emptiness_decision` and `_cardinality_decision`; their execution, with the specimens below, stays under T. **Closure:** the population tell lists no realization method that a category of its objects shadows; `Isom(L, M).cardinality()` and `O(L).cardinality()` are answered by one `cardinality` (`tests/lattices/test_isometry_mor_cardinality_archive.sage`, `tests/lattices/test_isometry_decision.sage`), and the moved routes keep their specimens (`tests/lattices/test_cyclotomic_centralizer.sage`, `tests/categories/test_arrow_category_archive.sage`).

- [ ] **`architecture-remediation`**. **Needs:** `effective-categorical-constructions`, `prime-prolongations-from-p-adic-embeddings`, `placement-audit`, `engine-wiring-audit`, `coxeter-diagram-orders-are-owned-posets`, `coxeter-diagrams-construct-from-their-data`, `session-objects-are-built-by-their-parents`, `group-categories-defined-by-data`, `function-spaces-are-subobjects-of-mor`, `membership-replaces-dynamic-peeking`, `construction-is-instant`, `daily-core-exercises`, `modules-over-a-group-algebra-keep-the-module-axioms`, `quotient-ring-placement-follows-construction`, `symbolic-expressions-are-no-owned-ring`, `native-rings-are-constructed-not-adopted`, `integer-residue-rings-placed-by-their-ideal`, `rings-of-integers-are-dedekind-by-construction`, `ring-sizes-follow-construction`, `division-algebras-are-placed-by-construction`, `centres-of-algebras-on-infinitely-generated-modules`, `arrows-compare-through-richcmp`, `every-arrow-is-an-element-of-its-mor`, `restricted-algebras-are-restricted-modules`, `internal-mor-inclusion-starts-at-the-mor-module`, `brauer-characters-are-maps-on-p-regular-elements`, `restricted-mors-decide-membership-by-their-predicate`, `lattice-mor-stays-in-the-preamble`, `augmented-algebras-retain-their-defining-data`, `finite-galois-stages-answer-as-their-fields`, `classifying-categories-have-an-object-set`, `equivariant-module-maps-give-their-natural-transformation`, `graded-modules-ask-their-mor-of-the-endpoints`, `objects-of-sets-answer-their-endomorphisms`, `algebra-arrows-are-ring-arrows`, `power-algebra-identity`, `modules-call-on-a-set-is-the-free-module`, `unital-algebras-supply-their-unit`, `derivation-spaces-read-declared-data`, `group-resolution-augmentation-terminates`, `resolution-truncations-in-the-session`, `an-object-lies-in-several-slices`, `adopted-rings-declare-their-construction-data`, `module-and-algebra-slice-objects-lie-in-their-slice`, `cat-declares-the-owned-objects`, `covering-families-cover-their-space`, `gluing-accepts-isomorphisms-on-overlaps`, `base-change-structure-morphisms-land-in-their-mor`, `native-free-algebras-answer-their-variable`, `literal-sets-route-by-membership`, `marked-schemes-construct-on-the-owner-route`, `arrow-class-subcategories-admit-their-arrows`, `normalization-extensions-retain-coefficients`, `partially-ordered-sets-have-monotone-maps`, `realization-methods-reach-their-category-operations`, `objects-ask-the-mor-of-their-ambient-category`, `rational-definite-orthogonal-groups-are-not-finite`, `rational-definite-minima-are-not-integral-minima`, `rational-indefinite-orthogonal-groups-are-not-the-port-integral-group`, `named-notions-unfolded-population`. **Invariants:** every M1 source descendant closes before this node; introducing a residual child keeps this node open.
  **Steward closure scope:** the four named chain nodes retain [x] markers for their explicitly closed source pieces, as requested on 2026-10-10. Their named remainders remain required M1 work inside those same nodes; the marker alone does not discharge that remainder or authorize T. The existing normalization node is a direct dependency here so its ready coefficient-dimension work remains on the executable frontier.
  No new prerequisite node is introduced.
  Each complaint's entire burden is discharged or retained in a required prerequisite.
  All alternative construction routes affected by a repair are inspected.
  No numerical answer, renamed field, new wrapper, source count or administrative record substitutes for delivery (`DEV-67`, `DEV-68`). **Closure comparison:** reconcile the original complaint/requirement clauses with the delivered owner and consumer routes, including the generality beyond their first specimens.
  Review later changes to each shared contract against its delivery evidence.
  In particular, an "assumed linear" rename, a framing proof depending on its own Mor placement, or a private access deferred from a delivered producer fails this comparison and reopens that exact repair.
  Existing evidence for unaffected routes remains usable.
  **Closure evidence:** bank falsifying specimens for every repaired obligation, including inherited operations, wrong nearby inputs and relevant infinite/nonfree/base-change cases.
  Commits record source coverage and unexecuted proof.
  Review composed consumers after their prerequisites, without rerunning an unrelated whole-tree inventory after every leaf.
  Source closure authorizes T; it does not claim runtime success.

- [ ] **`core-usability-session`**. **Needs:** `architecture-remediation`. **Pending prime-localization owner execution:** in L=ZZ_(3), retain m=(3)L, residue field ZZ/(3), residue(a/s)=abar/sbar, kernel m, the source/residue triangle, fraction field QQ and intrinsic dimension one.
  For L=ZZ.fraction_field_localization(), the nonzero-element construction is outside PrimeLocalizations; its residue field is literally L, its residue map is the owned ring identity, and source_residue_map is the retained ZZ->L localization map, with no finite ZZ-module presentation requested.
  For k[epsilon]/(epsilon^2) at (epsilon), epsilon stays nonzero nilpotent, maps to zero in the residue field, and the localization map is injective although the source is not a domain.
  For (k[x,y]/(xy))*(x), the actual maximal ideal vanishes because y annihilates (x) and is inverted; the field decision returns True without claiming new domain/field category recognition.
  For k[x,y]*(x), retain dimension one under the actual finite-type source placement.
  Requesting a maximal ideal must not compute its residue field.
  Undecided ideal-zero predicates stay propositions; legacy absent residue maps and unsupported annihilator or intrinsic-dimension calculations retain their named frontier.
  Both field residue_map and the field branch of fraction_field_map use literal ring identities.
  These are source-backed mathematical assertions, unexecuted during M1/DEV-58. **Pending localization-map owner execution:** for L=ZZ.fraction_field_localization() and F=L.fraction_field_realization(), its comparison L->F and inverse F->L are ring arrows with literal endpoints, send 1/2 to the corresponding represented fraction, and satisfy both identity composites.
  ZZ.fraction_field_map() is that comparison after the retained localization map.
  For A=ZZ[1/2] and B=ZZ[1/6], restriction A->B sends 1/2 to B's corresponding fraction and commutes with the source maps; composition through ZZ[1/30] agrees with the direct restriction.
  A localized-module restriction retains this exact ring map as its scalar arrow.
  For p=(0) contained in q=(2), the map ZZ_q->ZZ_p respects both source maps; an undecided prime containment or unit-image predicate remains an unestablished construction hypothesis, without Boolean coercion or a nonexistence claim.
  Constructor-selected coefficient bases, including a polynomial source over an actual field, agree by identity with the inherited algebra_base_ring and base_ring. These assertions remain unexecuted during M1/DEV-58. **Pending localization predicate/scalar execution:** the selected nonzero-element localization of ZZ and localization at its zero prime both satisfy the mathematical fraction-field predicate, while only the former supplies the selected comparison presentation.
  Localizing k x k at (1,0) gives a field but has a non-domain source, so the predicate is False.
  Preserve an undecided domain or field predicate without Boolean coercion.
  For ZZ[1/2], both the actual field predicate and the extensional fraction-field predicate are False by the selected finite-integer-module source theorem.
  The same negative field result holds for finite localizations of represented number-field orders and finite free non-domain integer algebras; a zero localization is also excluded from fields.
  Predicate nonzero-element localizations retain their existing positive field placement, and prime localizations retain their actual maximal-ideal field decision.
  In ZZ[1/6], a stored denominator 2 for 1/2 is compatible with inverted_element returning the selected generator 6. For a localization L and a represented L-module M, scalar multiplication by a in L agrees with M.scalar_multiple(a,v), keeps M as parent, and agrees on the right in the commutative case; same-parent fraction multiplication retains its selected numerator/denominator law.
  These source-backed assertions remain unexecuted during M1/DEV-58. **Pending localization universal-map execution:** L.induced_morphism(L.localization_map()) is the ring identity.
  For L=ZZ_(3) and the retained projection q:ZZ->ZZ/(3), the induced ring arrow sends 1/2 to 2 and composes with the localization map to q. A selected finite generating family is admitted precisely after all its unit-image hypotheses are established; a proved nonunit refutes factorization, while an undecided image reaches the named computation boundary.
  Every map to the zero ring factors.
  Exact canonical maps to an identical inverted system and between nested prime localizations retain their source triangles.
  Prime residue maps and localized-quotient total maps use the same fraction evaluator under their nonzero-image and S-saturation theorems.
  Maximal completion comparisons retain both inverse triangles; reusing the original (x)-adic completion of k[x,y] for the completion of k[x,y]_(x) reaches the named missing construction instead of inventing a map that sends the unit y to a nonunit.
  An arbitrary predicate alone never admits that false universal arrow.
  These assertions remain unexecuted during M1/DEV-58. **Pending public normalization execution:** literal k[t] and a normal affine quotient retain their identical original ring and identity normalization map, unit conductor and delta zero.
  The cusp retains its map into k[t], conductor (t^2,t^3) and delta one; supplying an actual quadratic QQ->k map gives delta two.
  For k[x,y]/(xy), both component maps factor through the common target k[x] x k[y], the single diagonal image gives conductor (x,y) and delta one, and each projection triangle commutes.
  For k[epsilon]/(epsilon^2), the retained factorization through k kills epsilon, has unit conductor and delta zero, while is_normal is False.
  The zero quotient has identity normalization and an empty component family.
  Over k[x,y,z]/(y^2-x^3), the normalization quotient has coefficient dimension aleph0 with no finite framing; a further selected quadratic QQ->k restriction keeps aleph0, both actual scalar maps and the original scalar action, without a finite framing.
  Ann_A(0)=A also holds for a selected presentation on an empty set of module generators.
  These assertions remain unexecuted during M1/DEV-58.

  **Pending localized normalization execution:** for the cusp x=t^2,y=t^3 localized at x, retain k[t,t^-1], the exact localized module and zero cokernel, unit conductor, delta zero and normality.
  At x-1, retain the actual component map, coefficient action and conductor (x,y)L; its coefficient-dimension calculation is covered by the following closed source piece.
  For k[x,y]/(xy) localized at x, discard exactly the (x) component and retain the (y) component with its original label, zero diagonal cokernel, unit conductor and delta zero.
  Unit localization of dual numbers retains nonreducedness and nonnormality despite zero cokernel; inverting epsilon yields the zero ring and an empty component family.
  Check every component projection triangle, rho*nu=nu_S*lambda, the reduction factorization, the literal regular-source comparison and the isomorphism S^-1(coker eta)->coker(eta_S). These are unexecuted mathematical assertions under M1/DEV-58; literal identity retargeting retains its named map obligation.

  **Pending localized coefficient execution:** for an admitted first-level finite-generator localization L=S^-1(P/I), its selected P[u]/(I,u_i f_i-1) cover has descent(u_i)=1/f_i, descent(lift(a))=a, and lift(descent(p))-p in its defining ideal.
  At the cusp localized at x-1, M is k[u]/(-u-1), delta_k=1 and the actual quadratic QQ->k restriction gives delta_QQ=2. Eta_S sends x/(x-1) to t^2/(t^2-1), while t has no preimage; at x the preimage of t is y/x. The retained field-map equality check must reject an incompatible scalar action.
  Non-admitted flattened towers, decoder overrides and all-unit engine reuse do not claim this exact-coefficient capability, and their existing element-decoder branches remain unchanged.
  These mathematical assertions remain unexecuted during M1/DEV-58. **Pending coefficient-dimension execution:** restrict the actual cusp normalization cokernel along its retained k->A map; its dimension is one, the class of t is a basis, and the retained basis-image and coordinate maps are inverse.
  Restriction of that actual vector space along a selected quadratic QQ->k map has dimension two.
  Positive-dimensional polynomial quotient modules and P^2/<e_0> have dimension aleph0 and receive no finite framing over k; the latter checks the trailing ambient component that Singular's staircase may otherwise omit.
  A zero module has dimension zero and its empty basis.
  Over P=k[x,y], P/(x(x-1),y) has dimension two under the common global-order computation, and P/(x^2,y) has coefficient dimension and local length two at (x,y), sharing the cached calculation.
  An alternate coefficient automorphism is not silently identified with the selected coefficient action.
  Keep all these assertions under T during M1/DEV-58. **Pending normalization module execution:** for the cusp, the retained N realizes B with its generators corresponding to the returned ordered U/c family; composing eta with that realization agrees with the retained normalization map on the original regular module.
  Its actual cokernel is B/image(A), not a scalar delta.
  For a reduced crossing with two components, eta(1) has one in both factors and the cokernel retains the intersection contribution; each retained projection composed with normalization_map equals the corresponding component map.
  Preserve the final U generator as denominator, and preserve ordered source-variable images t^2,t^3 even when the normalization cover is univariate.
  These assertions remain unexecuted under DEV-58. **Pending finite-coordinate execution:** retain quotient coefficients whose equality to zero is an AtomicProposition.
  Form finite free vectors, add and scale them, compare equality and inequality, and evaluate their actual linear maps without coercing that proposition to bool.
  Their selected finite coordinate family contains the support, whose owned membership is the exact nonzero proposition.
  Repeat coordinate ingress and inclusion evaluation for presented ideal elements.
  Dualization retains an undecided transpose entry, orthogonal summand embedding preserves it at the retained offset label, and a scalar-extension unit maps it through the actual ring map without enumerating exact support.
  Preserve decided ZZ, finite-residue, native polynomial and exact localized values and parents.
  For localized modules, undecided cross-difference or finite-orbit comparisons stay propositions; proved-zero and decided finite-orbit cases retain their answers.
  **Pending nonfinite quotient-ideal execution:** let P=QQ[x,y], L=P_(x,y), Q=L/(x^2), I=(xbar) and M=(xbar,ybar).
  I is prime but not maximal, M is maximal, I^2=0, radical(0)=I, (0):I=I and (0):I^infinity=Q. The minimal-prime family of zero contains the actual I. The presented inclusion of M has images xbar,ybar and respects xbar*e_x=0 and ybar*e_x=xbar*e_y. Q/I retains Q as its quotient source and I as defining ideal.
  Q is infinite; the contracted affine quotient is only an injective comparison, and 1+y becomes a unit only after the selected localization, and its inverse in Q is the quotient image of its inverse in L. The class of y remains a nonunit in the proper local quotient.
  A missing Krull-dimension computation on a self-realized quotient reaches the owned assertion without recursion.
  These are unexecuted M1 assertions.
  **Pending finite-predicate execution:** for a retained two-point set X and predicate p with one AtomicProposition value and one True value, A=X.condition_set(p) lies in FiniteSets without EnumeratedSets placement, A.is_parent_of returns the original undecided proposition on that point, and its inclusion has exact endpoints A and X and exact image A. Admit A as a finite subset without requesting its cardinality.
  Compose this inclusion through the retained finite subset of an infinite ambient label set; the composite retains A as source/image and the original ambient target.
  A fully decided predicate retains the existing ordered subset and its expected members/cardinality.
  These assertions also serve the finite-support consumer and remain unexecuted under DEV-58. **Pending polynomial-module execution:** over A=k[x,y]/(xy-1), multiplication by the class of x on the regular module lifts 1 to the class of y; the coefficient relation is essential.
  Over the polynomial cover itself, 1 is outside multiplication-by-x's image.
  For A=k[x,y]/(y), the class of 1 remains nonzero in the module A/(x), while x acts by zero.
  Kernels over k[x,y]/(xy) retain their presented-module inclusions without a free-module placement.
  Include zero source and zero target maps and preserve selected framing/lift precedence.
  These expectations remain unexecuted under DEV-58. **Pending localized-ideal execution:** in `ZZ_(3)`, the extensions of `(18)` and `(9)` are equal and contract to `(9)`; in `ZZ[1/2]`, the extension of `(6)` contracts to `(3)`. Unit ideals contract to the unit ideal and a zero ideal in a domain contracts to zero.
  In `k[x,y]/(xy)` localized at `(x)`, the contraction of the zero ideal is `(x)`, not zero.
  In `k[x,y]` at `(x,y)`, the embedded primary component of `(x^2,xy) = (x) intersect (x^2,y)` survives; contraction recovers the whole ideal.
  PID primary components reconstruct the source ideal by intersection, including zero and the empty unit-ideal family.
  Radicals and primary components are transported into the actual localization.
  These are unexecuted M1 assertions.
  **Pending localized binary-ideal execution:** in `L = ZZ_(2)`, `(2)+(4)=(2)`, `(2)*(4)=(8)`, `(2) intersect (4)=(4)`, `(4):(2)=(2)`, `(4):(3)^infinity=(4)` and `(4):(2)^infinity=L`; `(2)^0=L` and `(2)^2=(4)`. Repeat in `L[1/3]` with the exact outer parent, and with distinct retained source ideals having equal extensions.
  In `ZZ/(4)`, `(0):(2)=(2)` and `(0):(2)^infinity` is the unit ideal, using the owned integer cover.
  In the selected exact integer polynomial ring, `(2*x):(x)=(2)` and `(2*x):(x)^infinity=(2)`; rationalizing the coefficients would incorrectly give a unit ideal.
  Retain the existing integer polynomial radical and primary decomposition of `(x^2,x*y)`. Unsupported exact decisions keep their declared proposition/assertion frontier.
  These are unexecuted M1 assertions.
  **Pending finite localized-quotient execution:** for `A = ZZ.localize_at_prime(3)` and `Q = A/(d)` with `d = 3, 9, 1`, retain `B = A.quotient_contraction_map(Q).domain()` and the ring-core comparison with exact codomain `Q`; its forward arrow is the cached canonical map, both composites are identities on their actual parents, and the source ideal/projection of `Q` are unchanged.
  For `d = 9`, the inverse sends the class of `1/2` to `B(5)`, and the class of two has inverse five in `Q`. Exercise zero and unit ideals and the ideal generated by the class of three: its relation `3 * [3] = 0` must survive the ordered integer-cover kernel construction.
  Assert the node's characteristic/cardinality/dimension/field/domain/reduced/normal values, minimal primes and actual localized component parents.
  The finite total-quotient arrow has domain and codomain exactly `Q`, including the nonreduced nine-element ring.
  Repeat the finite comparison for `ZZ[1/2]/(3)`. Cover the owned PID source of ideal families in `ZZ/(4)` and retain propositions when a selected source decomposition, radical or component-survival decision is unavailable.
  These are unexecuted M1 assertions.
  **Pending localized component-map execution:** take `R = QQ[x,y]`, `A = R_(x,y)` and `Q = A/(xy)`, and separately `A = R[1/(1+x+y)]`. The two component rings keep `quotient_source() is A`; the total-quotient arrow starts at the exact `Q`, and its codomain is exactly the object returned by `Q.total_quotient_ring()`. With `B = R/(J contracted to R)`, its value on each of `1,x,y,1+x+y` agrees with the retained `R -> B -> Q(B)` factorization.
  The images of `[x]` and `[y]` are nonzero with product zero; the image of `[1/(1+x+y)]` times the image of `[1+x+y]` is one.
  Localizing at `x` removes the `(x)` component and retains the single-field target.
  The universal localization map also retains the residue map `ZZ_(3) -> ZZ/(3)` on fractions.
  These assertions are unexecuted; a larger field model cannot replace the actual localization in these maps.
  **Pending quotient-owner execution:** exercise inherited monoid unit inversion and `divide_by_unit` on `ZZ` and on `ZZ/(8)`, retaining both inverse equations, the exact parent, and nonunit rejection.
  Quotient/localization slash notation uses this same ambient operation; `ZZ(1)/ZZ(2)` still has its rational result.
  In `ZZ[1/2]`, two is a unit and three is not.
  Subtraction agrees with addition of the inverse.
  Native, completion, exact-real and prime-localization computations must still fulfil their declared realization hooks; `RR.characteristic()` is owned zero and a decided nonzero exact real retains its inverse.
  An undecided unit predicate is not coerced to false.
  **Pending characteristic/cardinality execution:** the zero quotient has characteristic one and cardinality one; `ZZ/(6,4)` has characteristic two independently of a written generating family.
  Native `ZZ`, `QQ`, `GF(5)` and exact `RR` retain their characteristics through the semiring owner.
  An unavailable value hook is not characteristic zero.
  The Boolean semiring distinguishes characteristic zero from injectivity of the natural-number map.
  Localized quotient assertions remain in their required source node.
  **Pending prime/component execution:** call the three general locus methods on a commutative ring with no selected quotient presentation.
  In `product_{n in NN} F_2`, distinct coordinate kernels are distinct minimal primes and yield distinct components; no finite placement or finite generation is presumed.
  In `k[x,y]/(xy)`, the two minimal primes are `(x)` and `(y)`, and their closed components agree with the retained finite component domains.
  `k[e]/(e^2)` has one irreducible component despite nilpotents.
  Normality on a field is true, on this nonreduced quotient is false, and on an uncomputed general ring remains a proposition.
  **Pending total-quotient execution:** the domain route retains its fraction-field map; the zero ring retains its identity.
  For `k[x,y]/(xy)`, the target of the canonical injection is the product of the component fraction fields, with the images of x and y in their respective components.
  The target is commutative and Artinian, without a field/domain placement, and is literally the codomain retained by `total_quotient_map`. A one-component realization returns a field element without a singleton-tuple coercion.
  Reducedness and finite-component hypotheses bound the product computation; they do not bound the existence of a total quotient ring.
  **Pending indexed-label execution:** extend the existing unhashable-index specimen to a tuple containing a list, and check repeated evaluation returns the identical chosen value.
  The singleton Čech cover with that retained chart label reaches its member-to-target arrow.
  Errors raised by a value constructor propagate and do not trigger a second construction.
  Source changes `49407e4b5d` and `998b290927` record this route without claiming execution.
  **Pending finite-cardinal consumer execution:** retain the exact assertions retired from the source queue by `00abc78e95`: `ZZ(finite_ordered_set((4, 3)).cardinality()) == 2` and `RegularPolytopes().from_schlafli_symbol("{4,3}").dimension() == 3`. The ring constructor reads a finite `Cardinalities` object before element-parent dispatch, and the polytope dimension uses that conversion.
  Removing the orphaned source dependency records that delivered route; it does not claim a new execution.
  **Pending Čech-cover execution:** run the unchanged `tests/constructions/test_distinguished_affine_cover_cech_and_gluing_construct.sage::test_cover_chart_metadata_overlap_and_cech_family`, retaining `family.members().cardinality() == cardinal(2)`, `family.covered_object() == site(())`, and all its other Čech assertions.
  Source repair `6052a639a2` places the common construction on `CoveringFamilies.ParentMethods`, preserves the arbitrary chart index set, and uses tuple labels for the selected Čech site objects.
  A covering family's labels need not be objects of the site; its member arrows have typed endpoints there.
  The former reindexing proposal was false.
  Runtime acceptance remains unexecuted under `DEV-58`. Include a singleton family whose retained label is unhashable: its member-to-target incidence arrow must still exist, since incidence uses equality, not a hashability hypothesis.
  **Pending finite-atlas composition execution:** exercise the module and algebra descent Mor routes on the same two-chart atlas, with exact original chart indices and distinct outer datum objects.
  On rank-two local modules, let `s(a)=b, s(b)=a` and `p(a)=a, p(b)=0`; assert `(s*p)(a)=b` and `(p*s)(a)=0` chartwise.
  On local polynomial algebras, let `t(z)=z+1` and `d(z)=2*z`; assert `(t*d)(z)=2*z+2` and `(d*t)(z)=2*z+1`. The composite's outer parent must be the selected descent Mor of its exact endpoints, its local maps must remain in the original fixed-scalar module/algebra Mor, and its local-map family and discrete diagram must retain `atlas.chart_index_set()` by identity.
  Assert that a local natural-transformation component is the original local map, that literal and owned chart labels select the same component, that the existing identities and a translation/inverse pair satisfy both laws, and that composing an ordinary descent arrow with a represented Core arrow agrees with composing its forward arrow.
  Include a self-based scalar algebra to distinguish its algebra Mor from its unqualified ring Mor, finite component equality/inequality, rejection of a same-endpoint map outside the required scalar Mor, and the existing sheaf/descent composition assertions with their distinct endpoints.
  These are unexecuted mathematical assertions for T; the source phase neither runs nor claims them.
  **Pending function-module and condition-submodule execution:** for `M = ZZ.function_module(NN)`, `f = M(lambda n: ZZ(n))` and `g = M(lambda n: ZZ(1))`, `(f + 2*g)(3) == 5`, `M.zero()(7) == 0` and `M.underlying_set() is Sets().Mor(NN, ZZ)`; the product `Modules(ZZ).product` of two copies of `ZZ` keeps its componentwise sum through the shared pointwise law.
  For `N = M.condition_submodule(lambda f: f(1) == 0)`, `N.inclusion()(N(lambda n: ZZ(2*n - 2)))(4) == 6`, `M(lambda n: ZZ(1)) in N` is `False`, and `N(lambda n: ZZ(1))` raises `ValueError` under `strict_checking(True)` and constructs without it.
  Source delivered by the commit that removed the nodes `set-maps-into-a-module-form-a-module` and `condition-submodules`; unexecuted under DEV-58. **Pending function-space execution:** `C(Infinity, RR, RR)`, `Lp(p, RR, RR)` and `ell(p, NN, RR)` are condition submodules of `RR.function_module(RR)` and `RR.function_module(NN)`: for `g(t) = exp(-t^2)`, `C(Infinity, RR, RR)(g)(0) == 1`, `(gaussian * gaussian)(0) == 1`, its derivative is `t |-> -2t exp(-t^2)`, and `Lp(2, RR, RR).b(Lp(2, RR, RR)(g), Lp(2, RR, RR)(g)) == sqrt(pi/2)` with the formula surviving the module sum `g + g`; `k |-> 2^(-k)` in `ell(2, NN, RR)` has `b = 4/3`; `t |-> t^2`, `t |-> sin(t)` are not in `Lp(2, RR, RR)` while their admission constructs unless strict checking is on; `t |-> 1/(1 + t^2)` is in it; `Lp(1, RR, RR).integration_morphism()` sends the Gaussian to `sqrt(pi)`; `Lp(2, RR, RR).integration_morphism()` raises `TypeError`; `Lp(2, RR, RR) is GradedLebesgueAlgebra.graded_piece(1/2)`. The protected lines corrected by the owner's 2026-10-14 ruling and every test under `tests/functions/` run at T. Source delivered with the rebuild of `real_functions.py`; unexecuted under DEV-58. **Pending tool execution:** regenerate the live survey with its source fingerprint and method source locations; exercise the Sage topology report on a triangle boundary versus its filled flag/order complex and on an isolated vertex (`tests/engineering/test_category_inspection_topology.sage`). Source-only queries and saved-snapshot queries have separate plain-Python CLI specimens.
  Keep these opt-in inspection utilities outside automated architecture gates.
  **Owner and delta:** start the execution phase defined by `DEV-58` and establish a preamble usable for ordinary mathematical work.
  Run the daily core in a fresh process and in composed sessions; use japi to execute the research notebook and inspect its rendered mathematics.
  Confirm startup, object display, tab/help discovery, maps and results through the owned interface.
  Regenerate the megadoc and category graph at this point and reconcile them with the live API. **Acceptance:** the selected workflows and their mathematical assertions pass, standard small constructions and displays respond within the applicable existing budgets, and session order does not change results.
  Diagnose failures by shared mathematical owner and repair the affected routes.
  Preserve every failure outside the core under `triage-long-tail` or its concrete repair node.
  Broad-suite failures do not prevent this milestone if they neither invalidate the core's mathematics nor expose an unresolved shared defect on its routes.
  This is executed usability evidence, not a claim that the whole suite passes.
  Runtime repairs and focused re-execution remain active after this node closes.

## M2 — Auditable minimal API

Use the executed core to settle the construction language and finite source audits.
Carry forward unchanged placement evidence; repair each new finding at its owner.

- [ ] **`refactor-audit`**. **Needs:** `core-usability-session`. **Goal:** After the repaired mathematics runs end-to-end, audit the repository for duplicated authority, poor organization, and maintainability defects that survived the architecture work.
  Audit the whole repository for messy, disorganized or duplicated code after the complaint-derived architecture has been exercised through the daily public session.
  The public mathematical API need not change and should not change incidentally; this pass is about internal sources of truth, ownership and maintainability that survive the mandatory architecture repairs.

  Fix the whole-repository source population at entry and cover it once for organization, sources of truth, ownership and duplication.
  Inspect the authored owners of generated projections and any participating local changes; preserve unrelated foreign work.
  Review concrete declarations and consumers, not only search matches.
  Apply the bounded-closure rule above: a repair revisits its changed route and affected uses, without restarting the repository survey.

  Repair a bounded finding at its owner.
  If it crosses independent owners, give its concrete repair a DAG row with source-backed acceptance and make this node depend on it.
  Re-execute affected proof in the active terminal phase.
  Newly observed required findings are repaired by the same rule; they do not initiate another general audit.
  Do not create rows whose deliverable is only a report, inventory, approval or proof that the audit ran.

  **Acceptance:** the stated whole-repository coverage is complete, every resulting required finding is repaired, and the changed routes and their consumers have been reviewed and re-exercised on the closing tree.
  Unchanged, unaffected coverage carries forward; no second whole-repository discovery pass is required.
  Record the inspected coverage and residual uncertainty without claiming that no future defect can exist.
  A clean pass requires no receipt commit.

- [ ] **`type-paydown`**. **Needs:** `refactor-audit`. **Goal:** Improve static type information only where it clarifies the mathematics and makes correctness easier to reason about; do not contort code merely to lower an error count.
  Pay down type errors where doing so is reasonable, and not one step further.
  **Acceptance:** inspect the diagnostics from the prescribed typing boundary once, resolve their shared causes at the mathematical or typing owner, and give every retained diagnostic an evidence-backed disposition there.
  Check changed declarations and affected uses after each coherent repair; broaden only for a demonstrated new effect.
  No required behavior or proof is bypassed.
  Re-execute affected mathematical specimens after behavioral changes under the already-active terminal phase.
  Every typing decision must improve the legibility of the code, the ability to understand what it does, and the ability to reason statically about whether it is correct.
  That is the standard the change is judged against, not the error count.
  A retained false positive needs source-backed justification; a missing mathematical contract remains required work.

  Golfing the code into oblivion -- distortions that exist only to silence a checker -- is the failure mode.
  Where a contortion is genuinely warranted, it must be judged as significantly serving the goal above, and the argument for it recorded explicitly in the commit message.
  A type annotation nobody can read has made the code worse even when the checker is quieter.

- [ ] **`bloat-audit-loop`**. **Needs:** `type-paydown`. The legacy identifier is retained for stable references, but this is a finite terminal convergence pass, not a permanently open audit loop.
  Read the governing `AGENTS.md`, `CONTRIBUTING.md` and this DAG at entry.
  Use `policy-index` to select the review skill for the actual boundary, and load narrower skills only for findings that need them.
  Loading another skill supplies a method for the stated obligations; it does not create another workstream, proof requirement or repository-wide round.

  Fix the source population at the post-typing tree.
  Cover categorical/math owner placement; duplicate or derivable retained state; public type/API design; tests as behavioral proofs rather than implementation mirrors; dead compatibility bridges and validation-evasion fallbacks; dependency offload to Sage, GAP/CAP, OSCAR, SymPy, Python or another mature owner; import/lazy-import and module-cycle structure; notebook/session usability; generated/static projection boundaries; and AI-slop or locally tidy code that violates the architectural contract.
  Reuse the preceding audit's coverage for overlapping questions only where the route and its dependencies remain unchanged; complete the other questions across the whole repository once.
  Protected mathematical expectations retain their own correction rule.
  Search the dependency or upstream owner before improving a local mechanism that may not need to exist.

  Repair a small, well-supported finding and commit the behavioral regression or mathematical consumer that proves it.
  If a finding spans several owners, add a concrete repair row with the necessary edges; this node cannot close until that repair closes.
  Revisit the repaired route, affected callers and evidence.
  A repeated finding with the same cause requires shared-owner repair and review of its sibling uses, not another whole-tree search.
  Never create a node merely to say that an audit ran, and never leave a required finding in COMPLAINTS as a substitute for repair.

  **Acceptance:** every stated question has complete coverage, every resulting required finding has been repaired, and each subsequent change has its affected source and proof revalidated on the closing tree.
  Re-execute affected mathematical proof after repairs and confirm the final public session after bootstrap/export changes.
  Stop at that condition; there is no repeat-until-empty whole-repository discovery step.
  A clean pass makes no receipt commit.
  Later regressions are new owner-local defects and do not retroactively turn this completed convergence pass into a perpetual queue.

- [ ] **`constructor-discovery`**. **Needs:** `core-usability-session`. **Owner and delta:** audit the existing public construction families and give each one a single discoverable mathematical owner, defining datum and map contract.
  Direct construction, object methods, functor images, catalogue examples and raised results use that owner.
  Help, signatures and the generated reference lead a user from the category or object to the constructor; private implementation classes and global factory aliases are not competing entrypoints.
  **Core integration boundary:** use the [sage-categories constructor design](docs/constructor-architecture.md) to map module, formed-module and subgroup routes to the backing core before freezing a shared constructor mechanism.
  Constructor inheritance and implementation registration belong to its `construction_owner()`, selected `structure_functors()` and `Cat().implement(...)` interfaces.
  Missing generic introspection or binding belongs at that core owner; the preamble supplies mathematical leaves and private computation adapters.
  Report both current constructor/provider evidence and the target functor declarations through the existing opt-in tools.
  Full runtime replacement remains separately scheduled; this design constraint applies now.
  Compare ordinary method introspection, declaration decorators and owner-local implementation registries using the [constructor discovery assessment](docs/architecture-inspection.md#constructor-discovery-decorators-and-registries).
  Cover sets, rings, algebras, modules, formed modules and lattices.
  Select a mechanism from concrete routes in at least two families; distinguish collecting public constructor declarations from dispatching computational cases.
  Derive the catalogue from authoritative declarations, preserve category parameters and exact signatures, and expose source locations, inherited availability and any dispatch ambiguity through the existing opt-in tools.
  Establish reproducible provider loading without making general categories import their descendants.
  Record the selected architecture in CONTRIBUTING before changing runtime construction.
  **Acceptance:** for each family in the freeze scope, inspect the full route and exercise representative consumers.
  In particular a commutative ring owns `localization(S)` for its multiplicative submonoid, with the structure map and universal factorization; inversion, prime localization and fraction fields specialize it under their hypotheses.
  The owner is the commutative-ring category (or its equivalent refinement in the declared graph), not an arbitrary noncommutative ring with an unsupported generic promise.
  Constructor centralization retains current mathematical generality and maps.

- [ ] **`mor-hom-expectation-ruling`**. **Needs:** `core-usability-session`. **Owner and delta:** resolve the direct conflict between the protected-expectation rule in `AGENTS.md` and `ARC-07`. The protected `tests/constructions/` and `tests/user_simulations/` files currently contain global `Hom(...)` expectations and may not be edited merely to match an implementation; `ARC-07` simultaneously states that `Mor` is the only owned spelling and `Hom` names Sage's private construction and may appear nowhere in the public preamble universe.
  The long-tail catalogue records these missing `Hom` calls as failures.
  Per `AGENTS.md`, *if two rules conflict, the conflict is recorded for the owner to rule on*; no implementation choice is authorized until that ruling determines which prescription is corrected.
  **Acceptance:** one owner ruling makes the prescriptions consistent and names the required source delta: either the protected mathematical expectation is explicitly corrected under its sole allowed exception, or `ARC-07` is explicitly revised to require a public owned `Hom` spelling with the Sage-boundary consequences repaired.
  Apply that ruling across the whole named population, not only the three currently visible calls, then return the resulting source obligation to `triage-long-tail` for terminal verification.

- [ ] **`minimal-api-freeze`**. **Needs:** `bloat-audit-loop`, `constructor-discovery`, `mor-hom-expectation-ruling`. **Owner and delta:** publish an auditable minimal generating API and category graph in the existing architecture specification and generated reference.
  For every public construction and operation record its mathematical owner, defining data, hypotheses, domain/codomain, induced maps and computational cases.
  Distinguish primitive construction contracts from methods derived through them; minimality concerns independent authorities, not removal of useful capabilities.
  **Acceptance:** the graph expresses inheritance and structural forgetful maps; every operation is at the highest mathematically valid owner under `CAT-05`; constructors have one discoverable authority; derived conveniences compose that authority.
  Resolve duplicate meanings, incomparable-owner collisions and hidden representation requirements.
  Reuse M1 placement evidence on unchanged routes and inspect subsequent changes instead of restarting an unrelated sweep.
  The freeze captures the complete existing public surface and its minimal generating contracts, including supported and explicitly unsupported computational regimes.
  It supplies the denominator for the method audit in M3. Adding an algorithm case preserves these contracts.
  A substantial architectural revision explicitly revises the freeze and reopens only the affected acceptance and proof.
  The daily core remains usable throughout.

## M3 — Compact mathematical test suite

Consolidate the suite around the frozen API, retaining distinct mathematical obligations.
The historical runtime catalogue is evidence to refresh here, not a current count of defects.

- [ ] **`suite-compactification`**. **Needs:** `minimal-api-freeze`. **Owner and delta:** audit the whole existing suite against the frozen mathematical contracts and the test guidelines.
  Consolidate repeated setup and duplicate mathematical cases, replace vacuous checks with distinguishing results, use small specimens with the same mathematical force, and organize exercises by object/category and composed workflow.
  Preserve each distinct mathematical obligation and its generality when consolidating files or parameter families.
  Protected expectation files retain their mathematical correction rule: consolidation preserves the statements and hypotheses; a changed expectation needs a mathematical justification, never agreement with the implementation.
  Unresolved specification conflicts are settled at their owner before editing those statements.
  **Acceptance:** every existing obligation has a retained exercise or a source-backed disposition in the delivery commit.
  Separate exercises of the frozen API from specifications of genuinely new M4 capabilities by their mathematical contracts, before execution.
  Retain the latter with their required feature nodes and expose their collection separately; a failure of an existing frozen contract cannot be moved there.
  The default frozen-API suite collects every retained test of that API. Real product failures remain required repairs; no skip, expected failure, changed oracle or reduced parameter domain obtains a green result.
  Coverage follows meaningful assertions about results and maps, not incidental execution, introspection or counts of inhabited categories.

- [ ] **`category-method-coverage-sweep`**. **Needs:** `suite-compactification`. Write and audit the exercises against the frozen API and category graph, retaining valid daily-core and existing mathematical specimens.
  **Owner and delta:** for every category in the live session, construct its objects on small specimens and call every public method of the object, its elements and its morphisms, asserting the mathematical value (owner, 2026-09-24). The categories and operations come from a regenerated `just preamble-megadoc` survey; one test file per category, written to `tests/constructions/CONTRIBUTING.md`'s session standard.
  Loop body: one category, its whole public surface in one pass: every operation of its objects, elements and morphisms, from the survey's listing of what the category introduces, written into that category's one file and banked in one commit.
  A file or commit per method or per surface is not the unit; the category is.
  **Closure:** every category of the survey has its file, and `just coverage-report` shows no public method of the preamble that no passing test calls, other than those whose failure is a recorded node.
  **Measurement:** reconcile the frozen public object, element and morphism methods with actual mathematical assertions.
  Count each semantic method contract once at its declaring owner; inherited copies, aliases, private helpers and generated accessors do not inflate the denominator or numerator.
  Account separately for distinct coefficient, representation and hypothesis regimes.
  A method is meaningfully covered only when a passing exercise establishes an independently justified result or map property; mere execution or an unsupported-case assertion is insufficient.
  Publish numerator, denominator, uncovered methods and the inspected regimes with the existing coverage report.
  The acceptance threshold is strictly greater than 90 percent meaningful method coverage, with all core contracts covered; retain the stronger survey obligation to exercise every available public method and disposition every gap.
  Line/branch coverage is supplementary evidence.

- [ ] **`triage-long-tail`**. **Needs:** `minimal-api-freeze`. **Form-module specification reconciliation:** the protected `tests/modules/test_bilinear_form_modules_a2_and_u.sage` retains the true failure of the doubled-root equation 2=8 and the true form square for (id,3):A2->A2(3). The former needs an explicit check under OWN-22; the latter has a nonidentity value map, so its `preserves_form_exactly()` expectation is false.
  The protected `tests/constructions/test_forms_construct.sage` and `test_bilinear_form_modules_construct.sage` expect construction to discover symmetry from a Gram table.
  Preserve their true symmetric-form assertions through the explicit Symmetric constructor and the actual value-module representation.
  The q-placement, extensional-form and fraction-field-quotient distinctions remain true.
  These files are unchanged and unexecuted; the full bilinear-owner bank below T retains the positive and separating equations.
  **Direct tensor predicate remainder:** `Tensor.is_symmetric` in `tensors/tensor.py` still uses Python all on component equalities.
  For G=[[0,a],[0,0]] with undecided a=0, its exact symmetry question is that owned equation, not a Boolean failure.
  The completed generic formed constructor no longer invokes this predicate to infer placement; its own exact-predicate repair remains here at the Tensor owner, with no prerequisite edge added to the closed bilinear pass.
  **Aut representation reconciliation:** `tests/objects/test_isomorphisms_of_a_two_element_set.sage` retains the true equations |End(X)|=4 and |Aut(X)|=2 for a two-element X, and the mathematical group isomorphism Aut(X)=C2. Its calls to ordinary group-engine `.order()`/`.is_isomorphic_to()` on the fixed categorical Aut object require an explicit group realization; the family compatibility correction does not supply that extra representation.
  Its no-argument `.identity()` spelling must also distinguish the underlying automorphism `.one()`/`identity_automorphism()` from the fixed category's two-arrow `.identity(arrow_object)`. Retain the swap-square and identity-square equations when reconciling these protected spellings.
  The file is unchanged and unexecuted; all true mathematical assertions remain below T. **Well-order diagnostic timing reconciliation:** `tests/sets/test_cardinal_and_ordinal_order_morphisms.sage` expects default construction of the three-point reversal to raise.
  Its true failed implication, `0<=1` but `r(0)=2` not `<=r(1)=1`, belongs to an explicit `check=True` request or the arrow's `validate_order_preservation()` under `OWN-22`. Default construction retains the proposed map without proving its law.
  The protected file is unchanged and unexecuted; T retains the positive monotone maps, the failed reversal and the true identity composite of two reversals.
  **Arrow specification reconciliation:** the protected `test_arrow_slice_and_core_categories_of_sets.sage` expects eager rejection of a false square/triangle; preserve its actual failed equations through an explicit diagnostic check under `OWN-22`. Its plain arrow objects do not gain endomorphism/isomorphism-arrow placement without the corresponding stronger constructor.
  The protected `test_linear_constructions.sage` uses old arrow-category `kernel_functor`/`cokernel_functor` spellings; retain its matrix equations through the actual module-category `kernel_arrow_functor` and `cokernel_arrow_functor` entries.
  No protected file was changed or executed.
  The true square, finite-set and module assertions remain under T. **Power augmentation spelling reconciliation:** `tests/algebras/test_power_algebras.sage` calls `divided.augmentation(value)` for a scalar.
  The existing `AugmentedAlgebras.augmentation()` supplies the actual map, so preserve the true equation `epsilon(1+x+gamma_2(y))=1` by evaluating that map when this protected specification is reconciled.
  The file is unchanged and unexecuted; the mathematical assertion is retained under T. **Lie ingress reconciliation:** `tests/algebras/test_lie_cokernels.sage` still passes bare product tables to root `Algebras(QQ)` and expects implicit Lie placement.
  Its Cartan-ideal assertion is true over `QQ`; preserve it using the actual tensor-classified bracket and explicit Lie entry when its protected specification is reconciled.
  Do not reintroduce implicit axiom inference or treat a table as the defining module morphism.
  **Mathematical specification reconciliation:** `test_algebra_preservation.sage` describes the commutant of the nonassociative commutative table `x^2=y, xy=yx=x, y^2=0`, but its centre assertion is false: the commutant is the whole module and the nucleus/centre is zero.
  The same archived test still passes a bare multiplication table where the current constructor requires its actual bilinear map.
  `test_native_free_algebra_module_factor.sage` asks the root commutative-algebra category for the polynomial tensor coproduct, whose stated universal property instead needs the associative-unital commutative category.
  Reconcile these protected specifications at their governing owner, retaining both true distinctions and the existing valid constructions.
  The tests were read, not modified or executed; see COMPLAINTS, “Generic commutative-algebra specimens impose stronger laws.”
  **Catalogue origin:** the suite run recorded on 2026-09-23 used `--no-time-gates --timeout=1 -o timeout_func_only=true` to locate failure sites.
  Refresh that diagnostic catalogue once after grouping and repairing shared causes; acceptance runs retain the default time gates.
  Inspect the owning cause, not only the historical line number.
  **Site:** the remaining 699 sites of the catalogue, together about 2,200 failures, among them `categories/rings/commutative_ideals.py:946` (59), `categories/group/g_sets.py:167` (54), `categories/modules/pure/modules.py:4681` (53), `categories/modules/framed/fraction_field_quotients.py:123` (50), `sage/matrix/matrix_gfpn_dense.pyx:429` (`GF(27)` in MeatAxe, 36), and 27 specification tests calling `Hom`, which the session does not export under `Mor` as its only spelling.
  Also: deciding whether an endomorphism of a free module lies in the image of the zero module's Mor (`module_morphisms.py:1139`, "cannot decide whether ... is in the image"), reached by the centre of a unital associative algebra (`tests/algebras/test_algebra_preservation.sage`). **Closure:** a re-run of the catalogue with no failure at these sites; split any site whose cause is shared by others into its own node first.
  **Source narrowing (2026-09-26):** several named clusters predate later owner repairs.
  Ideal construction no longer has the `syzygy_rows is None` fallback/assertion: exact syzygy routes now cover the represented number-field-order, quotient-ring and polynomial cases.
  `FractionFieldQuotients(R)` now has a general `Frac(R)/aR` realization, retaining `QmodnZ` only for `ZZ`. Module-subobject inclusions now certify their selected lifts as exact construction data, so `None` means genuine nonmembership rather than the former undecidable-image error.
  These repairs all postdate the catalogue commit `3aede5875`. The former module-presentation-width failure was the comparison `labels.cardinality() != width`; commit `280023972` postdates the catalogue and compares with `cardinal(width)` instead, which the current constructor retains.
  The finite-G-set preservation site remained live because its private permutation application returned an engine point; it now lowers the owned input point and raises the permutation image before the action re-enters the represented point set.
  The protected expectation subtrees still contain three global `Hom(...)` calls, but `ARC-07` reserves `Hom` for Sage and requires owned `A.Mor(B)`; neither adding a public `Hom` alias nor rewriting those protected expectations is permitted without resolving that specification conflict at its governing owner.
  **Execution scope:** refresh the historical catalogue on the frozen API. Group failures by cause, preserve independently justified mathematical expectations, and repair the required cases.
  Old site counts are leads, not the acceptance population.
  All unresolved required failures feed terminal acceptance.

- [ ] **`suite-within-time-gates`**. **Needs:** `suite-compactification`. **Owner and delta:** the suite passes its gates in `dzack_research.utilities.suite_budget`: star import 2 s after `sage.all`, collection 30 s, execution 100 ms per selected test, no test over its per-test limit.
  **Observed:** the catalogue executed in about 6.5 minutes, 24 ms per test; with tracebacks on, formatting failure reports dominates because owned `_repr_` methods compute (a ring's repr computes its cardinality).
  16 tests exceeded 1 s. Measured 2026-09-25: each process that reaches the Julia bridge pays about 20 s to start Julia and load Oscar (compile cache warm), and `test_centralizer_discriminant_image_of_the_swap_on_a1_plus_a1` spends 72 s in one call; the tests on large lattices are `small-specimen-tests`. pytest-timeout's `SIGALRM` inside Cython code is caught by cysignals as `AlarmInterrupt`, which stops the run.
  **Observed after the rack reconciliation (2026-09-25, single process, --timeout=600):** the enumerating lattice specimens slowed.
  Pre-merge `1e1a69be2` against merged `d14a3878f`: `test_equivariant_vector_orbits.sage::test_representatives_are_the_same_live_orbit_package` 113 s → 145 s; `test_centralizer_gluing.sage::test_the_a2_centralizer_splits_the_single_root_orbit_in_two` 79 s → 99 s; `::test_the_a2_centralizer_separates_two_roots_that_o_a2_identifies` 29 s → 58 s; `test_cyclotomic_centralizer.sage::test_the_centralizer_of_minus_one_on_Z3_is_the_signed_permutation_group_of_order_48` 55 s → 58 s. Each builds one isometry per group element through module Mor membership tests; the cyclotomic profile had category `__contains__` at 57 of 120 profiled seconds before `d14a3878f`. **Observed (2026-09-25):** the expectation subtrees collect 13,154 cases, and `tests/constructions/test_categories_inhabited.sage` (3.6 KB) is 8,500 of them, one per session category and witness check.
  A run of the two subtrees on three workers does not finish in 10 minutes.
  **Observed (2026-09-25):** `tests/constructions/test_schemes_construct.sage` does not finish: run alone it passed 42% of its cases in the first minutes, then sat for 40 minutes inside one case despite `--timeout=60`, so the blocking call does not return to Python.
  `test_rings_construct.sage` exceeds 300 s run alone.
  **Observed (2026-09-26):** the smallest `ADELogPairs` witness, type `A_1`, costs 0.7 s per base ring and `P^2` from its fan 0.9 s, nearly all of it in the fan's chart changes.
  **Closure:** the default suite run is green on all four gates, with no gate raised.

- [ ] **`terminal-session`**. **Needs:** `category-method-coverage-sweep`, `port-group-primitives-with-generators`, `port-isotropic-action-maps`, `port-configurations-cones-and-integral-lifts`, `triage-long-tail`, `suite-within-time-gates`, `sheaves-compute-sections-on-opens`, `bounded-rational-group-integral-structures`, `pointwise-perpendicular-kernel`, `lattice-algorithm-dispatch`, `isotropic-binary-orthogonal-groups-are-finite`, `norm-two-root-types-of-definite-lattices`, `arithmetic-centralizers-from-component-gluing`, `geometry-stub-operations-compute`, `exact-complex-numbers`.

  **Owner and delta:** execute the integrated mathematical proof burden against the frozen API on the final owned session and research notebook.
  This is full acceptance within the already-active execution phase.
  **Invariants:** a fresh process imports `from dzack_research.preamble.all import *` and exposes Cat and Lattices.
  This is a prerequisite, not mathematical acceptance.
  Regenerate `docs/preamble-megadoc.md` and the graph through `just preamble-megadoc`; inspect their agreement with live categories, operations, domains and codomains.
  Preamble warnings and order-dependent imports require repair.
  **Closure evidence:** execute all required banked construction specimens and the protected expectation/user-simulation obligations through the prescribed project recipes, classify actual failures at their owners and repair them without weakening expectations.
  Cover direct, convenience, functor, catalogue and engine-raised routes; free/nonfree, finite/infinite and changed-base regimes where claimed.
  A previous run certifies only the source it exercised.
  Use japi for notebook execution and inspect actual rendered mathematical outputs; source, saved files and successful imports do not prove rendering or mathematical claims.
  Run the prescribed final QC at its applicable boundary, retaining explicit evidence for any remaining failures.
  A required failure keeps this node open; fixes and focused re-execution stay within T rather than restarting the architecture suspension.
  Respect push authorization.
  **Frozen-suite acceptance:** every retained test of the frozen API passes in its complete default suite, with 100 percent pass rate and strictly greater than 90 percent meaningful public-method coverage as defined by the coverage sweep.
  No failure of that API is waived to reach the threshold.
  Audit the residual uncovered contracts, execute its banked obligations on the integrated tree, and retain the existing performance gates.
  The frozen scope and test population cannot shrink to obtain the result.
  Preserved specifications of new M4 capabilities belong to their feature acceptance; they neither count as passing frozen-API tests nor disappear from the required programme.

  **Unexecuted Mor-boundary assertions for T (`CON-17`):** execute the separating specimen in `modules/module_morphisms/module_morphisms.py::_ModuleMorCommonMethods._element_constructor_`: for `M = ZZ^2`, a non-linear translation of its underlying set is refused by `M.End()`, an existing endomorphism is admitted unchanged, and the underlying-set functor sends a linear map to an arrow parented by `Sets().Mor(U(M), U(M))`. Keep the positive defining-component cases: generator maps for free modules/groups/algebras, inverse pairs in Core (both tuple and named inverse forms), module/value pairs of formed maps, and semilinear maps into the specified restriction-of-scalars object.
  Check exact inverse data under lattice twist, transvection at opposite parameter, and torsion-form normalization; the latter is a group homomorphism from the formed Core automorphism group to its finite realization.
  Identities and composition satisfy their category laws.
  A source census and an import are not mathematical evidence for these assertions.
  The native Map/GAP arrow refusals and protected computation-raising routes retain their pure mathematical result obligations under the corresponding category laws.

  **Unexecuted commutative-algebra assertions for T:** execute these against the frozen owned source, preserving the exact coefficient maps, presented objects and unknown propositions.
  They are mathematical obligations, not recorded runtime results.

  - For the common categorical colimit entries, a pure one-dimensional `QQ`-module `V` with no algebra structure has coproduct `V coproduct V = V direct_sum V` with its two injections.
    The pushout of `2,3: ZZ -> ZZ` in modules is `(ZZ direct_sum ZZ)/<(2,-3)>`, isomorphic to `ZZ` via `(a,b) |-> 3a+2b`, and its cocone triangles commute.

  - In `CAlg_R`, the coproduct of `A=R[x]/I` and `B=R[y]/J` is `R[x,y]/(I,J)`, with `a |-> a tensor 1`, `b |-> 1 tensor b`, and factor `a tensor b |-> f(a)g(b)`. For `QQ[x] <- QQ[t] -> QQ[y]`, `t |-> x^2,y^3`, the pushout is `QQ[x,y]/(x^2-y^3)`; the cocone `x |-> z^3`, `y |-> z^2` factors uniquely.
    The cocone `x |-> 0`, `y |-> 1` is incompatible.
    An undecided compatibility equation remains an exact presentation-descent premise.
    A common source with no algebra generators still retains its actual span and structure maps.

  - Successive algebra quotients `P/I/(J)` retain the map from `P` and equal `P/(I+lift(J))`. At the root algebra home, `M_2(QQ)/<E11> = 0`, since `E_i1 E11 E_1j = E_ij`. The nonunital zero-product algebra `QQ^2/<e1>` is a one-dimensional zero-product algebra.
    For `A=QQ u direct_sum QQ v` with `uu=v`, `vu=u`, `uv=vv=0`, `(uu)u=u` differs from `u(uu)=0`, no left unit exists, and `<v>=A`, so `A/<v>=0`. These are quotients by two-sided algebra ideals with their actual projections, and do not assume commutativity, associativity or a unit.
    Preserve finite bare iterable relation input; do not enumerate an owned family of undecided cardinality.

  - For the commutative-ring normalization `k[t^2,t^3] -> k[t]`, the cokernel is `k` times the class of `t`, so the retained coefficient delta is `1`. For `k=QQ(sqrt(2))` and the actual map `QQ -> k`, the restricted coefficient delta is `2`. This is the retained coefficient dimension of `B/image(A)`; it agrees with the local length delta in this cusp specimen.
    The rational cusp is a commutative ring outside `CAlg_F5`, since its characteristic is zero.
    A bare `ZZ` with no selected normalization/coefficient datum reaches the named assertion.
    A set map such as squaring cannot serve as the retained unital field map.

  - For `A=QQ[x,y]/(xy)`, `Omega^1_(A/QQ) = (A dx direct_sum A dy)/(y dx+x dy)` with its universal derivation; localization gives `d(x^-1)=-x^-2 dx`, and `Omega^1_(A/A)=0`. For `QQ[x,y]`, `d(x^2 y)=2xy dx+x^2 dy`, `d^2=0`, `dx wedge dx=0`, and `dx wedge dy` is nonzero.
    A coefficient differential of undecided vanishing remains in the resulting form.

  - De Rham arrows send `a` to `f(a)` and `da` to `d(f(a))`, preserve composition, and retain the exact relative coefficients.
    Degree zero of the selected `DR(A)` is literally its source `A`; the adjunction unit is `id_A`. Check the counit and triangle equations on coefficients and differential generators wherever their existing presentations are represented.
    On `k[z] tensor exterior_k(e)` in degrees `0,1`, with zero differential, the right adjoint uses the actual `k[z]`, not `k`. Missing degree-zero inclusion/lift or Kähler presentation data must reach their named assertions.

  - Alternating odd squares are an essential de Rham target hypothesis in characteristic two: the supercommutative DGA `F2[t,u]`, `|t|=0`, `|u|=1`, `dt=u`, `du=0`, has `d^2=0` but `u^2` nonzero, so `F2[t] -> B^0` does not extend through the exterior de Rham algebra.
    For dual numbers over `QQ`, `Omega^1 = QQ dε`, `H^0=QQ`, `H^1=0`; over `F2`, `Omega^1=A dε`, `H^0=F2`, `H^1=F2` times `[ε dε]`, with square zero.
    For `F2[x]`, retain the infinite-dimensional cohomology assertions at the live cohomology owner.

  - Relative spectrum pulls `x |-> t^2` back contravariantly, taking the prime `(t-2)` to `(x-4)`. All arrows use the retained base ring: Frobenius on `F4` is `F2`-linear and is not `F4`-linear.

  - On the unframed dual-number algebra over `QQ`, the fixed algebra-Mor identity is canonical and `f_c(a+bε)=a+cbε` satisfies `f_2 f_3=f_6`. A root zero algebra arrow does not become unital from its endpoints, and its composite with `f_2` remains zero.
    A square-function `QQ[t,t^-1] -> QQ[t,t^-1]` is not additive.
    For the attempted presentation map `ZZ[x]/(2,x) -> ZZ`, `x |-> 0`, relation descent is false; unknown descent must not certify linearity.
    Failed algebra descent alone need not refute the independently represented function's linearity.

  - Retain both higher-arrow paths: the discrete fixed-Mor object's identity 2-arrow has literal endpoints and composes with itself; distinct retained objects give no represented 2-arrow.
    The Mor-classifying category uses the actual functor and natural-transformation arrow providers, with exact wrappers, identity/composition equations and unchanged undecided equality and negation.
    Re-read all protected de Rham, quotient, coproduct and pushout expectations when executing this bank; no protected specimen was run or modified during M1.

  **Unexecuted finite algebra-generation assertions for T:**

  - The finite-generation refinement remains existential: `QQ[x]` has one algebra generator and belongs to it, while its underlying `QQ`-module is infinite-dimensional.
    A property-only refinement chooses neither generators, a basis nor relations.
    Its ordinary unital algebra arrows and exact coefficient ring remain unchanged.

  - At root `Algebras(QQ)`, the rank-two algebra with `uu=v`, `vu=u`, `uv=vv=0` has `is_finitely_generated_as_algebra() is True` from its retained module witness, although `(uu)u=u` differs from `u(uu)=0` and it has no left unit.
    This tests the moved predicate outside its original associative-unital owner.

  - A finite selected algebra family or a literally true module finite-generation decision proves algebra finite generation.
    An infinite redundant algebra family and a non-finitely-generated underlying module do not refute it.
    With no positive witness the result remains the qualified owned proposition `is_finitely_generated_as_algebra(A)` and its owned negation.
    An undecided label-finiteness query must not demand an exact cardinal, enumerate the family, or add finite-generation placement; native and sparse paths retain their exact generator datum.

  - `T_QQ(QQ^2)=QQ<x,y>` has two algebra generators and `xy` differs from `yx`. For every represented projective `R`-module `M`, a map `T_R(M) -> B` lifts through an underlying-surjective algebra map `E -> B` by lifting `M -> U(B)` to `M -> U(E)`. The corrected resolution source class requires `U(T_R(M))` to be projective, which implies projectivity of its degree-one direct summand `M`; no basis is inferred.

  - A represented finite projective tensor source `P` with actual known-surjective augmentation `p:P -> A` gives degree-zero resolution data whose level, target and augmentation are literally `P,A,p`. Its target classifier has the exact selected resolution category as domain and ordinary associative unital `Alg_R` as codomain.
    A commuting square of augmentations maps to its actual target arrow; identities and composition are retained.

  - `ZZ -> QQ` is a categorical algebra epimorphism, is not surjective, and is not a finite-algebra-generation witness: finitely many rational generators invert only finitely many denominator primes.
    The corrected finite-generation classifier requires underlying-set surjection evidence.
    An undecided surjectivity diagnostic reaches the named admission frontier, rather than a false assertion of nonsurjectivity.
    Default resolution users retain their original categorical-epimorphism family.

  - `QQ[x,y]` cannot be an associative projective source against abelianization `QQ<x,y> -> QQ[x,y]`: any lifts of `x,y` have commutator with nonzero degree-two term `xy-yx`. For `T_ZZ(ZZ/2)`, a lift of its degree-one generator through `ZZ<x> -> T_ZZ(ZZ/2)` would have nonzero degree-one coefficient and cannot be annihilated by `2`. These are separating cases for the corrected projective-source hypothesis.
    Existing one-variable polynomial objects and their own selected commutative resolutions retain their original data and maps.

  - Finite algebra generation does not imply finite presentation: for `R=k[t_1,t_2,...]`, `I=(t_1,t_2,...)`, the algebra `R/I` needs no extra algebra generators, but its kernel ideal is not finitely generated, so it is not finitely presented over `R`. This is a mathematical separation; no infinite-ideal computation is claimed.

  - Execute the protected finite-algebra-generation and selected-algebra-resolution surface specimens, then the admitted fixed-Mor and both higher-arrow identity/composition specimens on the same retained objects.
    No protected specimen was executed or modified in this source pass.

  **Unexecuted finite algebra-presentation and algebra-projectivity assertions for T:**

  - Finite presentation remains an existence property.
    `QQ[x]` and `QQ[x,y]` are finitely presented as associative unital algebras, with zero relations and finitely many commutator relations respectively; their underlying modules are infinite-dimensional.
    The property selects no presentation.
    The dual-number example retains its exact coefficient ring and its selected quotient `R[x]/(x^2)`.

  - At the moved associative predicate home, the nonunital algebra `QQ x` with `x^2=0` is finitely presented: `QQ<x>_+/(x^2)`. More generally, a finitely presented underlying module and its multiplication table give a finite algebra presentation.
    Forgetting the unit in a finite associative presentation adds `e`, `e^2=e`, `e*x_i=x_i=x_i*e`, and replaces scalar constants by scalar multiples of `e`. A missing or undecided positive witness remains the exact owned finite-presentation proposition and its negation; finite algebra generation alone is insufficient.

  - Associativity cannot be omitted from that interpretation.
    For `A=QQ[x]` and any finite free nonunital nonassociative presentation `F(V) -> A` with kernel `I`, root decomposition gives `F(V)/(FI+IF)=V direct_sum (A tensor A)`. The kernel `I/(FI+IF)` contains the independent elements `1 tensor x^n - x^n tensor 1`, `n>=1`. A finitely generated ideal would make this quotient finite-dimensional, so this underlying nonassociative algebra is not finitely presented.
    This is a mathematical separator, not a claimed infinite-ideal computation.

  - For `P=QQ[x,y]`, `A=P/(xy)`, the selected commutative diagram has `P1=QQ[x',y',r]`; both faces take `x',y'` to `x,y`, while `d0(r)=0` and `d1(r)=xy`. The degeneracy takes `x,y` to `x',y'`. Assert the literal original `P0=P`, original augmentation, generator map and indexed relation family, `d0*s=d1*s=id_P`, `q*d0=q*d1`, and `A=coeq(d0,d1)` with its unique relation-killing factorization.
    The proposed map sending commuting `x,y` into the distinct free generators of a tensor algebra is not an algebra map.

  - For the one-generator dual numbers over `ZZ`, the literal polynomial `P0=ZZ[x]` is also an associative-projective algebra.
    Its selected degree one remains the tensor algebra on the original generator and relation label.
    Preserve the protected identity of `selected.resolution_category()` with the public ordinary `AU.FinitelyPresentedAsAlgebra().resolution_category()`, along with the literal presentation ring, augmentation and relation family.
    The polynomial parent must not be retagged as a different tensor realization.

  - Empty generators, no relations, zero relations, repeated relations, multiple relations and the relation `1=0` retain their actual selected labels and coequalizers.
    A finite presentation does not prove termination of the resolution.
    In particular `P0=QQ`, `P1=QQ[t]`, both faces `t |-> 0`, and the scalar degeneracy present `QQ` while retaining a nonzero degree-one kernel.
    The selected datum has truncation one and unresolved full length; it supplies no degree-two or top-degree homotopy-vanishing claim.

  - The classifier's target functor sends every selected diagram to its literal quotient and every admitted diagram morphism to its literal target arrow.
    Its codomain is the actual associative or commutative algebra theory.
    For identity and composition, verify both degree maps and the target map, and retain the two fixed-Mor/functor-category higher-arrow paths with their exact endpoints and undecided equality.

  - Tensor algebras on actual free modules are projective against underlying-surjective associative algebra maps: choose lifts of the free generators and extend uniquely.
    This includes `QQ<x_0,x_1,...>`, which is not finitely generated, so projectivity itself has no finite-presentation consequence.
    Native and sparse infinite free tensor/symmetric constructions retain their exact degree-one module, whole module, generator data and selected augmentations.
    Known finite free families imply finite presentation; unknown finiteness neither adds that placement nor triggers enumeration.

  - `QQ[x,y]` has a free underlying module but is not associative-projective: lifts of `x,y` through `QQ<x,y> -> QQ[x,y]` have nonzero degree-two commutator.
    `T_ZZ(ZZ/2)` is not associative-projective either: the required lift of its generator through `ZZ<x> -> T_ZZ(ZZ/2)` cannot satisfy `2x=0`. Commutative symmetric projectivity therefore uses its own commutative theory.
    The inherited module `.Projective()` keeps its distinct meaning.

  - Unit-preserving arrows matter for projectivity.
    `ZZ` is initial, hence projective, as a unital `ZZ`-algebra.
    As a nonunital algebra, the map `ZZ -> ZZ/6`, `1 |-> 3`, cannot lift through reduction `ZZ -> ZZ/6`: the only integral idempotents are `0,1`, neither congruent to `3`. Categorical algebra epimorphisms alone are insufficient covering data; retain the `ZZ -> QQ` nonsurjective epimorphism separator.

  - Chosen presentation does not imply commutativity.
    For `M=ZZ/2 direct_sum ZZ`, `T_ZZ(M)=ZZ<x,y>/(2x)` has nonzero `xy-yx` in its distinct mixed degree-two summands.
    Its presentation ring, relations, quotient, lift and ordinary algebra maps remain exact.
    Commutative polynomial algorithms must not interpret these words as exponent vectors; unsupported word normal forms, associative quotient computations and presentation transport reach their named boundaries.

  - Read and execute the protected finite-presented-axiom, chosen-presentation, coordinate-axes relation-source, cusp/quotient and resolution-category specifications without changing their assertions.
    No protected specimen was executed or modified by this source pass.
    General generator-map admission and further presentation computations remain assigned to their existing live owners above.

  **Unexecuted chosen finite-presentation owner assertions for T:**

  - For a selected finite presentation `q:P -> A`, retain the literal coefficient ring, `P`, the original algebra-generator labels, indexed relation family, selected augmentation and representative lift.
    The exact-coefficient hooks return these same data, and `q(lift(a))=a`. The selected degree-one diagram retains both face/degeneracy equations already stated above.
    Existence of finite algebra relations supplies neither commutativity nor a finite underlying module basis.
    An owned generator or relation family of undecided finiteness must not be enumerated to manufacture finite-presentation data.

  - Let `P=QQ<x,y>` and `A=P/(x^2,y^2)`. Then `q(x)^2=q(y)^2=0`, while `q(x)q(y) != q(y)q(x)`: the degree-two ideal is spanned by `x^2,y^2`, so `xy,yx` remain independent.
    The selected lift of `q(1+x^2+xy+y^2)` is `1+xy`. Also test `P/(xy)`, where `q(xy)=0` and `q(yx) != 0`. These include inhomogeneous elements of the full quotient; they are not assertions only about one graded component.

  - Homogeneous ideal reduction must use the maintained normal-form computation, including overlap consequences.
    In `QQ<x,y,z>/(xy+yz, x^2+xy-yx-y^2)`, associativity gives `y^3=y^2*z-y*z*y+y*z^2`: compute `x^2*y=x*(x*y)` using the two relations.
    The quotient must recover this equation and its sum with arbitrary lower-degree terms.
    Its lift differs from the original representative by an element of the actual two-sided ideal.
    No finite global Groebner basis or termination of a general noncommutative presentation is asserted.

  - Empty and zero relation families give the free algebra; an explicit constant unit relation gives the zero algebra.
    The public empty quotient retains the original algebra and its canonical associative-unital identity arrow.
    For a quotient tower `P/I -> (P/I)/(r_j)`, retain `P` and the indexed family on the coproduct of the old and new index sets, with new values the selected lifts of `r_j`. Repeated and zero relations remain distinct indexed data.
    The composite projection equals the projection by `I+(lift(r_j))`.

  - `presentation_normal_form_terms(a)` is the existing finitely supported coefficient function of `lift(a)` on the selected module basis of `P`. A label `i` represents `P.module_generator(i)`; the function's value is the owned coefficient.
    Its support is the existing condition subset, and summing coefficient times basis element reconstructs the representative.
    For `QQ[x,y]/(xy)` at `x+y`, the support domain has cardinality two and both coefficients are one.
    For `QQ<x,y>/(x^2,y^2)` at `1+xy+yx`, the empty word and the two ordered words give three supported labels.
    Unknown coefficient equality remains in the support predicate.
    The protected `terms.cardinality()` line names the wrong result type; its independently justified mathematical correction is recorded in COMPLAINTS and remains unedited.

  - The public presentation ideal is owned.
    For commutative `P` it is `P.ideal(relations)`. For a tensor presentation it is `ker(U(q))`, retaining the exact ambient `P`, its inclusion, defining morphism and zero target.
    For `j` in the kernel and `p` in `P`, `q(pj)=q(jp)=0`. This is the full two-sided ideal, not the finite scalar span of the displayed relations.
    In `QQ<x,y>` with `r=xy-yx`, `r*x` belongs to this kernel; it is not in the left module span of `r`, since degree-three left multiples `x*r,y*r` cannot produce its `y*x*x` term.
    General inverse-image membership with undecided equality remains its existing computation frontier.

  - For `M=ZZ/2 direct_sum ZZ`, retain `T_ZZ(M)=ZZ<x,y>/(2x)` and `Sym_ZZ(M)=ZZ[x,y]/(2x)` with their actual degree-one module `M`, not its free presentation source.
    Both have injective scalar map by degree-zero augmentation and both are not torsion-free: `x != 0` and `2x=0`. In the tensor case `xy != yx`. For finitely presented modules over a PID, torsion-freeness of `T(M)` or `Sym(M)` is equivalent to that of `M`: degree one embeds, and a finite torsion-free PID module is free.
    Actual free modules and every algebra over a field retain their positive torsion decision.
    An undecided integral-domain hypothesis must not be Boolean-coerced or refuted.

  - For `R=QQ[s]`, retain the actual relative polynomial source and coefficient inclusion.
    The scalar kernel in `R[x,y]/(xy-s)` is zero; in `R[z,w]/(s)` it is `(s)`, although the latter quotient is a domain.
    Thus the former is torsion-free and the latter is not.
    The retained polynomial comparison eliminates only images of the outer algebra variables.
    In the one-variable auxiliary-cover cases `R[t]/(s)` and `R[t]/(s*t-1)`, the kernels are respectively `(s)` and zero; eliminating the coefficient variable `s` would give the wrong question.

  - The nonmonic quotient `ZZ[t]/(2t)` keeps literally its original `ZZ[t]` presentation, satisfies `2*t_bar=0` and `t_bar != 0`, and has injective scalar map.
    It is not a finite free `ZZ`-module and is not torsion-free.
    The represented `Sym_ZZ(ZZ/2)` route supplies the retained-module torsion computation; a general chosen quotient retains its named decision boundary when that module datum is absent.
    The monic quotient `ZZ[t]/(t^2+1)` retains its free basis `1,t` and positive torsion decision.
    The private auxiliary cover and its inverse lift must preserve `q(lift(a))=a` without replacing the owned presentation.

  - A primitive nonzero polynomial in `n>0` variables has nonempty fibres of pure dimension `n-1`; a specialization to a nonzero constant has empty fibre.
    In particular `ZZ[t]/(2t+1)` and `QQ[s,t]/(s*t+1)` have relative dimension zero at every source point, including the absence of a fibre over `2` or `s=0` respectively.
    The relative differential-rank consumer uses this pointwise statement.
    The tensor presentation `QQ<x,y>/(xy-yx)` has dimension two, so its one primitive relation cannot enter the polynomial `n-1` supplier.
    Undecided primitivity supplies no proof.

  - At the moved root `Algebras` home, scalar change along the exact unital ring map `phi:R -> S` has product `(s tensor a)(t tensor b)=st tensor ab`. A free two-generator tensor algebra with no chosen finite algebra presentation witnesses the inherited operation outside the former owner: scalar extension retains the ordered words and exact generating module.
    The analogous symmetric construction remains commutative.
    For a polynomial quotient with relation index set `I`, coefficient change keeps literally `I` and values `phi_*(r_i)`, including duplicate and zero indexed relations.
    Preserve the existing order computation and the functor's object/map identities and composition.
    General bilinear algebras inherit the entry and reach its named missing computation when the associative-unital supplier does not apply.

  - The polynomial Kähler/conormal, coproduct and presentation-transport algorithms require their actual polynomial sources.
    For a commutative algebra retaining `QQ<x,y>/(xy-yx)`, those missing polynomial computations must not silently reinterpret its words.
    Commutative radical transport likewise requires commutative `P`; for the valid polynomial example `QQ[x]/(x^2)`, `radical(0)=(x_bar)`. Lifted module-relation transport requires commutative `P`, retaining the nonpolynomial integer case: over `A=ZZ/(6)`, the module `A/(2)` has lifted relations `(6,2)=(2)`, so `2=0` and `1 != 0`. A selected noncommutative cover leaves that general module-membership result undecided rather than using the false left-span formula.

  - Scalar restriction uses the selected lifts of both the coefficient extension and the algebra before polynomial substitution.
    For a relative number-field tower `L=QQ(sqrt(2))(sqrt(3))` equipped with its selected absolute `QQ`-presentation, lifting either original square root into that presentation and descending returns the same element; the relative native model is not substituted for the chosen absolute one.
    For a polynomial quotient over that coefficient algebra, the restricted presentation retains both selected relation families and their scalar/algebra generator images.
    For flattened polynomial quotients, retain the supplied unflattening and the same quotient/lift triangle.
    General associative restrictions still retain their original module, multiplication, unit and exact scalar map when no selected transported presentation is computed.

  - The changed projective restriction consumer retains the exact image of its chosen section space.
    For `O(1)` on `P^2_QQ` restricted to `x+y=0`, its source has dimension three, image dimension two and kernel spanned by `x+y`. Restricting the selected subspace spanned by `x+y,z` gives image dimension one and the same one-dimensional kernel.
    For `O(2)` restricted to a line, the dimensions are six, three and three.
    All maps retain the original line bundle, closed subscheme, coordinate quotient, ambient coefficient module and image inclusion; the quotient need not compute every section on an arbitrary subscheme.

  - The actual presented Mor retains module linearity, multiplication and unit preservation.
    The map `QQ<x,y>/(x^2,y^2) -> M_2(QQ)` sending `x,y` to `E12,E21` is a valid unital algebra map, with images of `xy,yx` equal to `E11,E22`. The analogous assignment from a polynomial presentation is not multiplicative.
    Preserve generator-descent premises, exact whole-map data, relation vanishing, unknown equality, canonical identity and composition.
    Retain both higher-arrow paths already specified: discrete identities inside fixed Mor objects, and actual functors/natural transformations with literal components and their identity/composition equations.
    An algebra morphism alone chooses no map of the selected resolutions.

  - General nonhomogeneous two-sided normal forms, unsupported exact-field/coefficient realizations, unselected polynomial cover comparisons, generic tensor-presentation scalar transport and membership with undecided equations remain explicit computation obligations at their existing owners.
    An unavailable algorithm is not a false finite-presentation, commutativity, injectivity or membership result.
    Execute the protected selected-presentation, scalar/module, tensor, normal-form and projective-restriction specifications at T, together with these distinguishing assertions.
    No mathematical execution is claimed by this source pass.

  **Unexecuted root commutative-algebra assertions for T:**

  - The exact datum is an `R`-module `M` and an admitted bilinear map `m: M tensor_R M -> M` satisfying `m=m*tau`. The root commutative refinement assumes neither associativity nor a unit.
    Its selected example is `Sym_R(R.free_module(1))`; the native and sparse constructions retain the exact base and selected generating module.
    The protected two-generator symmetric-algebra membership assertion remains true.

  - On `M=QQ e direct_sum QQ f`, set `e^2=f`, `f^2=e`, and `ef=fe=0`. The actual tensor-classified bilinear map passes the finite symmetry check, and the result retains `unformed_module() is M` and the admitted multiplication.
    It is nonassociative because `(e^2)f=e` differs from `e(ef)=0`, and it has no unit because `u*e` lies in `QQ f` for every `u`. For `ef=e`, `fe=0`, with zero diagonal products instead, the symmetry decision is literally false and the commutative constructor rejects it.

  - For a represented coefficient `c` with undecided equality `c=0`, the product on free `R^2` given by `ef=c*e`, `fe=e^2=f^2=0` is commutative exactly under that equation.
    Preserve its actual owned equation/conjunction in `commutativity_decision()`, including its owned negation; admission under this premise does not compute its truth.
    This is a conditional mathematical specimen, not a claim to have executed a particular coefficient fixture.
    An empty selected spanning family gives the true empty conjunction; no selected determining family leaves the exact atomic multiplication proposition.

  - A finite spanning family is sufficient even when it is redundant or its module is nonfree.
    Preserve the literal coefficient ring, both tensor factors, codomain and admitted module map.
    A multiplication over a different base, with a different tensor factor or with a different target is not the required datum.
    No exact-cardinality or enumeration algorithm is claimed where its module/set supplier lacks one.

  - At the explicit root commutative Mor, all linear maps between zero-product algebras are multiplicative, including `2*id`; identities and composition retain the actual endpoints and module maps.
    On the ordinary algebra `QQ`, `2*id` is not multiplicative since `2` differs from `4`. The root zero arrow `QQ -> QQ` is multiplicative and is not unital, although both objects have units.
    An unqualified object Mor may select the stronger ordinary theory; it must not change the explicit root category's Mor.

  - The existing fixed-Mor path retains the discrete identity 2-arrow on the identical represented arrow.
    The functor-category path retains its actual functors and natural transformations, with component equation `G(f)*eta_A=eta_B*F(f)`, identity and composition.
    Unresolved arrow equality and its negation stay owned propositions; no new arrow theory is introduced by commutativity.

  - For the archived table `x^2=y, xy=yx=x, y^2=0`, write `z=a*x+b*y`. The associators `(z*x)*y-z*(x*y)=-a*y` and `(z*x)*x-z*(x*x)=b*y` force the nucleus and centre to be zero, while the commutant is all of `QQ^2`. Preserve these true assertions when the protected centre/commutant expectation is reconciled.

  - The usual tensor cocone `QQ[x],QQ[y] -> QQ[x,y]` is the coproduct in associative unital commutative `QQ`-algebras.
    It is not the coproduct in the root commutative theory: the multiplicative linear maps `p |-> (p(0),0)` and `q |-> (0,q(0))` into `QQ x QQ` send the two units to different idempotents, so they cannot factor through the tensor cocone's shared unit.
    Retain the existing valid tensor supplier and this separating assertion when reconciling the archived root-category call.

  **Unexecuted Lie-owner assertions for T:**

  - On `L=QQ h direct_sum QQ e`, the bilinear bracket `[h,e]=e`, `[e,h]=-e`, with zero diagonals is alternating and satisfies Jacobi.
    It is nonassociative because `[[h,h],e]=0` differs from `[h,[h,e]]=e`, and it has no unit since `[u,h]` always lies in `QQ e`. The explicit Lie constructor retains its original module, admitted tensor-domain bracket and coefficient ring; `bracket` evaluates that same product.
    The finite Lie center is zero with its actual module inclusion.

  - Diagonal alternation is essential in characteristic two: on `F2 e direct_sum F2 z`, the only nonzero basis product `[e,e]=z` is skew-symmetric and satisfies Jacobi, since all iterated products vanish, but is not alternating.
    The constructor must refute alternation.
    Separately, over `QQ` the alternating table `[x,y]=z`, `[y,z]=y`, `[z,x]=0` has Jacobi value `z` on `(x,y,z)`; its Jacobi premise is false and construction rejects it.

  - For a selected spanning family, the diagonal and polarized pair equations determine alternation by the expansion of `[sum a_i e_i,sum a_i e_i]`; Jacobi is trilinear.
    Neither criterion assumes a basis, a field or invertibility of `2`. Empty families retain the true empty conjunction, and either literal refutation is rejected without replacing the other original premise.

  - Use the actual unframed zero module `M=GeneralModules(QQ).an_object()`, its tensor quotient `T=Modules(QQ).tensor_product((M,M))`, and the admitted zero module arrow `m=Modules(QQ).Mor(T,M).zero()`. For `L=Algebras(QQ).Lie()(M,m)`, the bracket is mathematically zero, `L.unformed_module() is M`, and `L.multiplication() is m`; no module resolution was selected, so the two stored law decisions remain their distinct owned atomic propositions, with their owned negations.
    This assertion does not require a particular zero-arrow linearity diagnostic or an invented enumeration.

  - The selected example is the actual commutator algebra of `End_R(R^2)`. For `e=E01`, `f=E10`, `h=E00-E11`, retain `[e,f]=h`, `[h,e]=2e`, `[h,f]=-2f`, and `[e,e]=0` over the exact base, including characteristic two.
    Its retained carrier is the original associative algebra, while its product is the distinct bracket.
    The commutator functor keeps alternation proved and retains the source associativity premise for Jacobi; a unit is unnecessary for the theorem.

  - In the characteristic-two Heisenberg algebra `[x,y]=[y,x]=z`, with `z` central and zero diagonal brackets, the Lie center is `F2 z` with its actual inclusion.
    Its bracket magma is commutative and associative because all triple products vanish, so its magma center is the whole three-dimensional carrier.
    These are different constructions and must not be identified by their names or result objects.

  - For `R=Zmod(4)` and `[h,e]=2e` on `L=R^2`, the exact center is `2L` isomorphic to `(R/2R)^2`, with the inclusion of the actual multiples `2h,2e`. In the current direct coefficient realization, the nonzero adjoint kernel reaches the named exact-coefficient-presentation assertion.
    It must not answer zero or claim a free-rank computation.
    On an unframed Lie algebra, the finite selected center algorithm similarly retains its named adjoint-kernel frontier.

  - Let `H=LieAlgebraMor(L,L)` on an actual Lie algebra and let `u` be its actual underlying module identity.
    `LieAlgebraMorphism(H,u)` must be admitted in that literal `H`, even when `H` is the root algebra Mor reused by the property family.
    A bare module Mor is not an adequate parent, and an algebra Mor with a non-Lie or wrong-base endpoint is rejected.
    On the nonabelian rank-two rational example, `2*id` is linear but fails bracket preservation since `2e` differs from `4e`; no endpoint placement proves multiplicativity.

  - For every admitted algebra arrow `f` with original linearity decision `P`, the underlying-module functor retains that premise and the literal endpoints and evaluator.
    The selected commutator arrow consumes the same premise through the existing module constructor; neither conversion replaces an unresolved `P` with the empty-conjunction `True`. A bare ring arrow does not become a fixed-scalar algebra arrow from its endpoints.
    Known identities and composed Lie maps `h |-> h, e |-> c*e` retain `f_2*f_3=f_6`.

  - The root multiplication-preserving Mor and its module/additive/magma/set providers remain inherited.
    Retain the fixed-Mor identity 2-arrow on the identical represented arrow, and the distinct functor/natural-transformation path with exact endpoints and component equations, identities, composites and undecided comparisons.
    Re-read the protected matrix and Lie-morphism specifications and reconcile the archived Cartan-table ingress at `triage-long-tail`; no protected specimen was changed or executed by this source pass.

  **Unexecuted Unital-owner assertions for T:**

  - Over `QQ`, take the free module on `1,e,f` and its tensor-classified bilinear product with `1` a two-sided unit, `e^2=f`, `f^2=e`, and `ef=fe=0`. The explicit Unital entry retains that module, product, coefficient ring and supplied unit.
    It satisfies both unit equations but is nonassociative: `(e^2)f=e` differs from `e(ef)=0`. A unit is unique without associativity, since two two-sided units satisfy `u=uv=v`. The inherited `one` operation needs only the earlier unital-magma structure; its algebra supplier must return the same mathematical unit through the original module coercion.

  - On a free module with basis `u,v`, the product `u^2=u`, `uv=v`, `vu=v^2=0` has left identity `u` and fails the right equation at `v`. The constructor must reject this refuted two-sided-unit claim.
    A finite selected spanning family suffices for the two linear equations, without a basis or a field.
    In particular, construct `M=ZZ/2` as the cokernel of `2*id` on a free rank-one module, use the product `g^2=g` and unit `g`, and retain the correct unit map with kernel `2ZZ`.

  - For the actual unframed zero module `M=GeneralModules(QQ).an_object()`, form `T=Modules(QQ).tensor_product((M,M))` and `m=Modules(QQ).Mor(T,M).zero()`. The supplied unit `M.zero()` makes the true zero unital algebra.
    With no chosen module resolution, its unit-law diagnostic retains the original owned atomic proposition and its owned negation; it must not fabricate a framing or replace that decision by `True`. The original `M` and `m` remain literal retained data, and zero is accepted as a unit datum rather than mistaken for absence.

  - For every supplied unit, `eta=unit_morphism()` is the actual module arrow `U_R(R)->A`, with `eta(r)=rho(r)(1)`. Under the admitted two unit laws, `m(eta(r),a)=rho(r)(a)=m(a,eta(r))`; these are the two module unit triangles and use no associativity.
    The regular scalar module is literal `R` for a self-based ring, but may be its distinct identity-action algebra view when `R` already has a smaller intrinsic base.
    For `R=QQ[t]`, the inherited Unital example must have its requested identity `R`-action.
    In the separately selected algebra structure from the ring endomorphism `t |-> t^2`, `eta(t)` instead retains that actual image `t^2`; the helper must not replace the chosen scalar action.

  - On the nonassociative unital rank-three example, default `A.Mor(A)`, explicit `category=Algebras(QQ).Unital()`, the category-level Mor and the accepted `_Hom_` route must select the unit-preserving theory.
    The identity and the automorphism interchanging `e,f` preserve the product and unit, and the latter squares to the identity.
    An explicitly requested root `Algebras(QQ)` Mor still permits the linear multiplicative zero map.
    Reading that exact map into a stated unital Mor retains its zero evaluator; `preserves_unit()` is false and an explicit unit validator rejects it.
    The intentional unqualified RingMor convention for self-based coefficient rings remains distinct from an explicitly selected scalar-algebra Mor.

  - For a second unital nonassociative target `B=QQ 1 direct_sum QQ x direct_sum QQ y`, put `x^2=y`, `xy=yx=x`, and `y^2=0`. Then `(x^2)y=0` differs from `x(xy)=y`. With `P=QQ[t]`, a left-associated word evaluation at `t |-> x` sends `t^4` to `y`, while the square of the image of `t^2` is zero.
    Neither the default free-source route nor the explicit Unital family may certify this as an associative-generator extension.
    They select the existing general linear-map datum and its actual product/unit diagnostics for such a target.

  - Each ordinary source-selected fixed provider (`AlgebraMor`, `PresentedAlgebraMor`, `FramedFreeAlgebraMor`, `SparseFreeAlgebraMor`) must deliver the actual `UnitalMultiplicativeAlgebraMorphism` methods along with multiplication, module, semilinear, additive, unital-magma, magma and set arrow methods.
    Merely having a `_unit_preservation_derivation` name is insufficient.
    The inherited canonical Mor call preserves a same-parent arrow literally and admits a stronger arrow without reconstructing its datum.
    Equal ordinary and graded arrows with identical endpoints must retain equal hashes through the existing set-map hash, even when their original fixed parents differ.
    General nonassociative unital arrows do not acquire a ring-morphism assertion.

  - Distinguish generator data from exact whole-map data in all four providers.
    On `QQ[t]`, the zero generator family gives the augmentation with `1 |-> 1`; the supplied whole-algebra zero module map has `1 |-> 0`. Retain the literal evaluator, endpoints and original linearity decision for a supplied module map, and retain an undecided linearity premise for an arbitrary same-endpoint set map.
    A wrong endpoint is not a generator label.
    The analogous distinction holds for `QQ[t]/(t^2)` through the presented provider and for the sparse free construction.
    Composition and postcomposition preserve these actual maps; equality must not become `True` merely because their generator values agree.
    Whole-map equality on an infinite monomial module may remain its owned proposition.

  - For `P=QQ[x,y]` and `B=M_2(QQ)`, sending `x |-> E12`, `y |-> E21` is unital and its ordered-monomial evaluator is linear, but it is not multiplicative: the two products are `E11` and `E22`. The finite symmetric-image condition is false, and the explicit multiplicativity validator rejects it.
    Sending both generators to scalar multiples of `E12` supplies valid commuting images in the same noncommutative target and must remain usable.
    Tensor-algebra generators have no commutation requirement.
    For an owned coefficient `c` whose equality with zero is undecided, images `E12,c*E21` retain the actual undecided matrix commutation equations instead of a Boolean proof.

  - The framed and sparse symmetric evaluators share the same commutation condition.
    A known commutative target proves it for arbitrary label families; a proved finite label family gives the exact finite conjunction.
    With neither input, the existing multiplication-equation diagnostic retains its proposition.
    Finite dictionaries/lists and native word computations retain their existing finite-data assertions, rather than requiring an exact cardinal for an optional commutation decision.

  - A sparse tensor or symmetric extension retains the actual map from its generating module and that map's relation premise.
    For `M=ZZ/2`, sending its generator to `1` in `ZZ` fails `2g=0` and cannot supply an unconditional linearity or multiplication proof.
    Existing direct-sum/component maps must preserve their selected relations, including the protected `ZZ/2 direct_sum ZZ/3` tensor/symmetric examples.
    For a relationful symmetric presentation `z=x+y`, ordered evaluation of `z^2-x^2-2xy-y^2` gives `YX-XY`; degree-one relations alone are insufficient when images do not commute.
    A free generating basis still gives a linear monomial evaluator even when multiplicativity is refuted.

  - For a presented algebra, deriving laws by descent requires the actual presentation map's linearity, multiplicativity, unit preservation and vanishing of the selected relations.
    Keep all four premises and their undecided equations.
    On `QQ[x,y]/(x^2,y^2)`, the images `E12,E21` annihilate those displayed relations but fail commutativity, so the presented supplier must not derive multiplication preservation from relation vanishing alone.
    Failure of this sufficient descent proof does not by itself refute the chosen representative evaluator's linearity or unit law; its ordinary diagnostics remain authoritative.
    An exact map already on the quotient bypasses generator reconstruction.

  - An AU family can reuse the literal fixed Mor built by the Unital family, whose recorded category remains Unital.
    For the central-image map `QQ[t]->M_2(QQ)`, `t |-> 0`, the center factorization must use actual AU endpoint and arrow admission, and retain the selected center and inclusion triangle; a stronger category label is not required.
    Unselected general center/kernel/lift computations retain their existing named assertions.

  - Retain both higher-arrow paths: the identity 2-arrow on an identical represented arrow inside a fixed Mor, and the separate functor/natural-transformation path with literal endpoints, components, naturality, identities and composition.
    The complete seven-operation/13-ancestor source pass and its affected supplier review are in the delivery commit.
    Re-execute the protected tensor, polynomial, sparse and unit specifications at T; no protected file was changed and no runtime result is claimed here.

  **Unexecuted exterior-algebra owner assertions for T:**

  - For a commutative ring `R` and the retained module `M`, `A=Lambda_R(M)` has literal degree-one piece `M`, degree-zero piece `R.regular_module()`, zero negative pieces and product `Lambda^p(M) tensor Lambda^q(M) -> Lambda^(p+q)(M)`. Its unit is the degree-zero scalar unit.
    Direct category, module, functor and named power-construction entries retain this same selected `M`, base and graded-piece family.
    The canonical augmentation is an actual cached AU arrow to the coefficient ring with its identity scalar action; it satisfies `epsilon(1)=1`, `epsilon(iota(m))=0`, `epsilon(ab)=epsilon(a)epsilon(b)` and `epsilon(r*1)=r`.

  - In `Lambda_ZZ(ZZ x direct_sum ZZ y)`, `x^2=y^2=0`, `xy=-yx` and `xy != 0`. Over `QQ`, this algebra is not ordinarily commutative since `xy != yx`. Over `F2`, the exterior algebra is ordinarily commutative but still has `x^2=y^2=0` and `xy != 0`. The standard graded polynomial algebra `F2[t]` is sign-supercommutative and has `t^2 != 0`, so it is not alternating.
    Odd-square vanishing must not be deduced solely from a sign equation when `2` is not invertible.

  - Let `M=(ZZ/4)^2` be the actual cokernel of `4*id` on `ZZ^2`. Retain `M`, not a free module of the same generating cardinality: `4x=4y=0`, `x^2=y^2=0`, and `2xy != 0`, while `4xy=0`; `Lambda^2(M)` is the actual cyclic module `ZZ/4`. For `M=(ZZ/2)^2`, the exterior algebra is ordinarily commutative although `2 != 0` in the coefficient ring `ZZ`. The characteristic-two and cyclic-generator criteria are sufficient conditions, not a converse.

  - For a selected free module on `NN`, `e_0 e_37=-e_37 e_0` and `e_0^2=0`; a product and augmentation of an element with finite homogeneous and coefficient support use those supports without enumerating the whole module.
    The degree pieces and induced maps remain the existing module powers.
    A zero selected module gives the scalar algebra with identity augmentation.
    No total module rank or center computation is inferred merely from a finite-rank input; the current direct-sum realization must retain the named boundary of those separate computations.

  - When the input module is literally the self-based coefficient ring `R`, distinguish the scalar map `r |-> r*1` from the degree-one inclusion `r |-> iota(r)`. For nonzero `R`, `epsilon(1)=1` but `epsilon(iota(1))=0`. Ordinary scalar ingress follows the first map and explicit degree-one inclusion follows the second.
    For `R=QQ[t]`, the augmentation target has the actual identity `R`-action supplied by the regular scalar realization; it must not use the ring's different intrinsic `QQ`-algebra action.

  - Outside this exterior owner, the existing augmented polynomial algebra `QQ[t]` with `epsilon(t)=0` has the same structural augmentation operation, with `epsilon(1+3t+t^2)=1`. Its standard degree-one generator has nonzero square, so this is a true new-home specimen outside `AlternatingAlgebras`. Adding that chosen augmentation retains the original algebra, multiplication, unit and any actual power-construction module data before the result is exposed.

  - In `Gamma_ZZ(ZZ x direct_sum ZZ y)`, retain `x^2=2 gamma_2(x)`, `x gamma_2(x)=3 gamma_3(x)`, `gamma_2(x+y)=gamma_2(x)+xy+gamma_2(y)`, `gamma_0(x)=1` and `gamma_n(0)=0` for positive integers `n`. In particular `x^2 != 0` over `ZZ`, so this is a true specimen of the divided-power operation outside the original exterior owner.
    An exponent `3/2` is not silently truncated to `1`; a negative exponent is excluded.
    The retained degree-one computation does not assert that divided powers of general augmentation-ideal elements are undefined; their unselected computation remains named.

  - For an actual linear map `g:M -> N`, the induced exterior map acts by `Lambda^n(g)` on degree `n`, is the identity on scalar degree zero, and sends `iota(m)` to `iota(g(m))`. The original map and its linearity premise remain retained.
    For the maps `(ZZ/8)^2 -> (ZZ/4)^2 -> (ZZ/2)^2` with the first generator sent to the sum and the second to twice the second generator, the first top exterior class maps to `2 f_0 f_1` and the composite sends it to zero.
    The existing divided-power functor likewise preserves this composition, including the image of `gamma_3(e_0)`.

  - Both an exact degree-one module zero map and a supplied generator image equal to the algebra's zero give the induced augmentation followed by the target unit: `1 |-> 1` and every positive exterior degree maps to zero.
    Zero has no exclusive positive degree and is valid as a degree-one image.
    For an algebra-valued submitted image `v`, retain the actual equation `v=inclusion_1(v_1)`; reject a literal refutation and preserve an unresolved equation without Boolean conversion or certification.

  - An actual whole map `A -> B` retains its literal evaluator, endpoints and original linearity premise.
    The whole zero module map on a nonzero exterior algebra is linear and graded but sends `1` to `0`, so its unit diagnostic is false; it is not the induced map of the zero degree-one map.
    For `Lambda_QQ(QQ e) -> Lambda_QQ(QQ e_1 direct_sum QQ e_2)`, the assignment `e |-> e_1 e_2` defines an ordinary AU map since `(e_1 e_2)^2=0`, but it is not degree-preserving.
    Its actual degree-two image must not be replaced by zero when an explicitly graded Mor inspects it.

  - The fixed power Mor has one cached identity.
    A separately constructed induced map from the same module identity compares equal and has a true identity decision; an independently presented equal finite module map is decided through the module owner.
    Induced composition uses the actual composite module map.
    Whole-map and mixed composition retain the whole map through the existing algebra/module composition route.
    Equality, inequality and identity remain owned propositions where their actual determining data are undecided, with the inherited endpoint-based hash compatible with equal arrows.

  - Plain graded algebra maps between divided-power algebras need not preserve divided powers.
    Over `F2`, `Gamma(F2 x)` is the graded tensor product of the square-zero polynomial algebras on `gamma_(2^k)(x)`: the binomial multiplication formula and binary expansion give this presentation.
    Killing `gamma_2(x)` and fixing the other generators gives a graded unital algebra map fixing `x` but not its divided square.
    A supplied whole Gamma map therefore needs the divided-power compatibility datum/computation; it is not admitted merely from a graded algebra-map type.
    The existing induced `Gamma(g)`, its identity and composition remain usable.

  - For `M=ZZ x` and the actual dual-number algebra `B=ZZ[e]/(e^2)`, the linear map `x |-> e` extends uniquely to `Lambda(M) -> B`, with `1+3x |-> 1+3e`. In `M_2(QQ)`, the separate assignments `x |-> E12`, `y |-> E21` have square-zero generator images but their anticommutator is `I`, so they do not extend from `Lambda(QQ^2)`. Sending both to scalar multiples of `E12` satisfies both conditions and does extend.
    A generator sent to `1` over a nonzero ring fails the square-zero equation.

  - On a finite selected generating family, the exterior extension retains the exact input linear map, each square-zero equation and each polarized pair equation.
    Together they imply the square of every linear combination is zero, including with torsion coefficients.
    A literal false equation is rejected; an unresolved equation remains the actual premise rather than a proof.
    The construction's sufficient hypotheses must not be treated as a false converse for the evaluator's other individual laws.
    For a transported augmentation, its linearity, multiplicativity and unit decisions are separately those of the selected map, including a known law alongside a different unresolved law.

  - The canonical quotient `T(M) -> Lambda(M)` kills every `m tensor m` and the polarizations `m tensor n+n tensor m`, with the same degree-one inclusion and scalar unit.
    The rational comparisons `Sym(M) -> Gamma(M)` and `Gamma(M) -> Sym(M)` are inverse for a selected rational scalar structure; for example `x^3 |-> 6 gamma_3(x)` and `gamma_2(x)y |-> x^2 y/2`. Over `ZZ`, there is no such reverse map fixing the generator of a free line: `x^2=2 gamma_2(x)` would make the polynomial `x^2` divisible by `2`. The reverse comparison must establish the global coefficient hypothesis before supplying an unconditional map, retaining the existing rational and nested coefficient-tower computations and the trivial zero-module case.

  - The existing de Rham construction retains `Omega^1` as the generating module of its exterior algebra, the degree-zero coefficient algebra and the actual wedge products; it must not substitute the whole graded sum for `Omega^1`. The scalar degree-zero consumer and the module exterior functor use these same retained pieces.
    No ordinary free/forgetful adjunction for all underlying module points is inferred from the degree-one universal property.

  - The actual fixed `PowerAlgebraMor` obtains the graded, unital, multiplication-preserving, module, semilinear, additive, magma and set-arrow providers through its existing generated supercategories.
    Preserve the identity 2-arrow on an identical represented arrow in the fixed Mor and its identity composition.
    Separately retain the functor-category and natural-transformation path, literal functors and components, naturality equations and componentwise identities/composition.
    A legacy discrete 2-arrow is not claimed to inherit ordinary algebra-arrow methods.

  - A genuinely unframed input has no selected higher-power realization here: the existing free-framing/finite-presentation computation boundary must be stated without claiming that its mathematical exterior algebra does not exist.
    Infinite chosen free bases are not rejected by a finite-module hypothesis.
    Missing exact generator cardinality retains the named public cardinality boundary, while an undecided supplied comparison is not a false commutativity answer.
    An arbitrary-target exterior extension still needs its actual finite selected generating computation; no finite window replaces an infinite family.

  - Execute the protected power-algebra, exterior-extension, functoriality, comparison, grading, augmentation and de Rham assertions at T. The protected one-argument `Gamma.augmentation(value)` spelling asks for scalar evaluation where the single public augmentation operation returns a map; retain its true equation by evaluating that actual arrow when the specification is reconciled.
    No protected file was edited and no runtime specimen was executed by this source pass.

  **Unexecuted exterior-power-module owner assertions for T:**

  - **Definition and scalar hypothesis:** for a commutative ring `R` and natural `n`, `Lambda^n_R(M)` represents alternating `n`-linear maps on the literal module `M`. Its defining alternating map sends a repeated pair of arguments to zero, including in characteristic two.
    The declared coefficient category is commutative rings; an arbitrary noncommutative scalar ring does not supply this symmetric monoidal module construction.
    See Mathlib `ExteriorPower.Basic`, `alternatingMapLinearEquiv` and `map`.

  - **Literal low degrees and exact numerals:** `M.exterior_power(0)` is the existing regular scalar module and `M.exterior_power(1)` is `M`. The corresponding maps are `id_R` and the literal input map.
    Python integers, owned integers, the already-supported integral numeral inputs and owned `NN` give the same degree.
    `3/2` and `-1/2` are rejected as nonintegral, and negative integers as negative.
    Every represented higher power returns its degree in the actual `NN`, and feeding that result back into the power constructor preserves the cached power.

  - **Exact retained data and torsion:** for `M=(ZZ/4)^2`, `P=Lambda^2_ZZ(M)` retains literal `M` and degree two.
    It is generated by `p=e_1 wedge e_2`, with `4p=0` and `2p!=0`; it is not the degree-two power of an unquotiented free presentation.
    Its ambient algebra is the cached exterior algebra of that same `M`. For the selected module `ZZ/2 plus ZZ/4`, its second exterior power is `ZZ/2` and its third exterior power is zero.

  - **Characteristic-two separator:** for `M=F_2^2`, `e_1 wedge e_2=e_2 wedge e_1!=0`, while `e_i wedge e_i=0`. The symmetric square retains a nonzero `e_i^2`, and the tensor square retains `e_i tensor e_i`. The exterior relation cannot be replaced by antisymmetry alone or by either adjacent power construction.

  - **Homogeneous inclusion and partial inverse:** the actual inclusion `i:P -> Lambda_R(M)` is linear and injective, and `i.lift(i(p))=p`, including `p=0). Membership is the conjunction that every component away from the retained degree vanishes.
    A represented image supported solely in that degree belongs without deciding whether its coefficient is zero.
    Normalizing an owned natural degree through the ambient grading agrees with the existing integer degree labels.

  - **Undecided membership:** for a represented coefficient `a` with unresolved zero equality, an element consisting of a degree-two component plus `a e_1` has exactly the corresponding unresolved other-degree zero condition.
    Owned `is_parent_of` retains that proposition.
    The partial lift names its undecided computation; it neither discards `a e_1` nor reports established nonmembership.
    Adding the scalar unit over a nonzero coefficient ring gives a genuine nonmember.

  - **Shared homogeneous-piece consumers:** tensor, symmetric, exterior and divided-power pieces, including the selected divided square, use their actual element component methods and finite homogeneous families.
    Their inclusion-image equations and degree-zero behavior remain valid.
    A proved selected section supplies the preimage before an unnecessary equality decision; an arbitrary unproved callback still faces its existing section-equation check, and a refuted equation stays refuted.

  - **Finite containing coefficients:** take the existing completion datum for `QQ[x,y]/(x^2)` at precision four and the image `a=y^4`, whose represented zero decision is unresolved.
    In the free module on `u,v`, transport its retained coefficient to obtain `(a u) wedge v=a(u wedge v)`. This finite calculation needs neither exact support nor a zero decision for `a`. Terms whose coefficient is proved zero may be omitted; unresolved coefficients remain.

  - **Relations and divided siblings:** in a selected presentation `M=R^2/(a e_1)`, the exterior relation `a(e_1 wedge e_2)=0` is retained even when the coefficient's own zero is unresolved.
    The analogous symmetric relation transport and divided-power ideal relations keep their coefficients.
    The existing divided formula gives `gamma_n(a u)=a^n gamma_n(u)` and `gamma_1(u) gamma_1(u)=2 gamma_2(u)`; finite containing labels may include zero coordinates without changing these equations.
    The selected degree-two quadratic formula has the same preservation property.

  - **Infinite free modules:** for `M=R^(NN)`, each represented vector and exterior product uses its finite coordinate data; for example `e_7 wedge e_1000000` is a degree-two basis element and a repeated-label wedge is zero.
    No enumeration of the infinite basis or exact support predicate is required for finite arithmetic.
    The existing ordered-label computation boundary remains where ordering itself is unavailable.

  - **Actual induced maps:** for an admitted linear `f:M -> N`, `Lambda^n(f)(m_1 wedge ... wedge m_n)=f(m_1) wedge ... wedge f(m_n)`; identities and composition satisfy this equation, including presented modules.
    For `f(e_1)=a u`, `f(e_2)=b v`, its degree-two image is `ab(u wedge v)`, retaining unresolved coefficients.
    Symmetric and divided induced maps preserve their existing analogous formulas.
    The actual input `f` and the actual classified output map both survive construction.

  - **Sufficient proofs are not converses:** over `S=QQ[C_2]`, its existing regular representation is free of rank one over `S`. The coefficient-linear map fixing `1` and sending `g` to `-g` is not `S`-linear, since it fails equivariance with multiplication by `g`. Nevertheless both selected second exterior powers over `S` are zero, and their zero map is linear.
    A failed input premise must not refute that output law.
    An unresolved premise stays retained, while an independently established output law stays established.
    The ordinary view of the exact same map still delegates its original law; the cochain's genuine componentwise conjunction is unchanged.

  - **All ordinary owner arrows:** for `P=Lambda^2_QQ(QQ^3)`, `2 id_P` is an arrow of the exterior-power-module category.
    It is not `Lambda^2(f)` for any rational `f`, since its determinant is eight whereas `det(Lambda^2(f))=det(f)^2`. A linear map from `Lambda^2_ZZ(ZZ^2)` to `Lambda^3_ZZ(ZZ^3)` sending the chosen wedge generator to the chosen triple generator is likewise an arrow.
    The owner's Mor is not restricted to induced maps or equal degrees.

  - **Actual arrow providers and higher paths:** the fixed owner Mor is literally the existing `Modules(R).Mor(P,Q)`, carrying linear, semilinear with scalar map `id_R`, additive and set-arrow providers.
    The inclusion adds the existing module embedding provider.
    A fixed Mor's higher path retains the represented discrete identity arrow; the Mor-family's own arrows retain actual category functors and their natural transformations, with exact endpoints and existing compositions.

  - **Geometric consumers:** exterior degree pieces in the de Rham, Hodge, connection and local determinant constructions retain their actual source modules and coefficient actions.
    Their wedge maps use the same signed product on finite coefficients.
    For the existing selected connection over `QQ[x,y]`, `nabla(e)=e tensor x dy` has curvature `e tensor (dx wedge dy)`. Its selected Kähler presentation supplies the represented degree pieces.
    Existing degree-zero/one consumers keep the ordinary scalar/module operations rather than demanding higher-power metadata.

  - **Named computation boundaries:** higher pieces still use an actual selected free framing or chosen finite presentation.
    This pass does not supply an arbitrary unframed exterior-power realization, a total exact-zero solver, or a general ordering algorithm.
    The finite selected presentation/coordinate computations and supported infinite-free arithmetic above are retained.
    All these assertions are mathematical closure obligations for T; none has been executed during M1.

  **Unexecuted arrow-Mor owner assertions for T:**

  - **Definition and actual datum:** For an arbitrary owned category C, Ar(C) is the functor category [[1],C]. A square from f:A -> B to g:A' -> B' retains its actual components l:A -> A', r:B -> B' and the equation r f = g l. Its ordered component product and both inherited naturality composites recover those exact maps.
    The walking-arrow realization is the existing Cat().Mor(FiniteOrdinalCategory(2), C). Definitions and componentwise identity/composition are given by [Mathlib Arrow](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/Comma/Arrow.html) and [CommSq](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/CommSq.html).

  - **Exact transformation entry:** A NaturalTransformation F=>G entering the matching ArrowMor retains the identical datum and both literal functors.
    On a two-point set X, the identity transformation of the constant-zero arrow X->X cannot enter the Mor from the identity arrow to itself merely because both transformations have identity components.
    A square view keeps its actual transformation and endpoint objects.
    Wrong component endpoints and arrows of the wrong base theory are rejected as ill-typed data.

  - **Finite positive and negative equations:** For the two-point set X and swap t, the square (t,t) on id_X is commutative, and its square is (id_X,id_X). The supplied pair (t,id_X) has a false square equation; its explicit diagnostic returns False and validation refutes it.
    Default construction retains a declared law without treating construction as its proof.
    Composing the latter supplied pair with itself yields two identity components and a true output equation: failure of input laws is not a false converse for the output law.

  - **Undecided infinite equality:** For X=NN, vertical identities, and separately represented set maps u(n)=n+1 and v(n)=1+n, the square is mathematically commutative.
    Its current extensional equality may be an owned proposition.
    Construction keeps u and v without converting that proposition to False; a requested unresolved diagnostic has a named equality-computation frontier.
    Square equality and inequality retain the conjunction of component equalities and its logical negation.

  - **Identity and common owner:** The canonical identity square has components id_A,id_B and its commutativity follows from the category identities, even when equality of independently represented maps is undecided.
    Strict checking must not recursively try to construct that same identity.
    A nondiagonal Mor has no identity on its two distinct endpoint objects.
    The inherited CategoricalMor.identity_at works also on an ordinary fixed SetMor, an outside-ArrowMor witness for the removed duplicate.

  - **Composition and views:** Composition keeps the initial source, final target and components l_2 l_1,r_2 r_1. Actual retained input squares give sufficient positive commutativity premises.
    Unknown or failed premises do not decide the output false; the output's own equation remains available.
    Views preserve the literal defining transformation and the source law rather than reconstructing a new component family.

  - **Slices and coslices:** In Sets/*, the swap of a two-point source gives a nonidentity slice square with fixed right identity, whose square is the identity.
    In */Sets, the collapse fixing the selected point gives an idempotent coslice square with fixed left identity.
    Supplied fixed-edge equations remain actual retained laws.
    A nonidentity proposed fixed edge is a genuine failing datum, while an unresolved equal-to-identity edge is not an established refutation.
    The distinct added carrier structures and exact original arrows remain.
    These laws are independent of ordinary commutativity: on the empty-arrow object in Sets/X for two-point X, right=swap commutes with the empty left edge but fails the fixed-right law.
    Dually, on X->point, left=swap commutes with the unique right edge but fails the fixed-left law.

  - **Endofunctor algebras:** For the identity endofunctor on Sets, an algebra is an endomorphism a:X->X, and an algebra morphism h obeys h a = b h. On a two-point set with a=b=swap, h=swap gives an involutive structured square.
    For a general T the left edge law is l=T(r); retaining two supplied edges must not replace that law by an eager equality proof or discard an unresolved original edge.
    For T=id and a=b the constant-zero endomap of a two-point set, (left=swap,right=id) satisfies the ordinary square equation but fails the additional left=T(right) equation.

  - **Subobject cancellation:** For actual monomorphisms i:S->X and j:T->X, a factor h:S->T obeys j h=i and is unique.
    The factor's retained triangle supplies that cancellation premise.
    Arbitrary supplied factors whose triangles fail are not made equal merely by sharing a parent.
    Composition keeps its actual factors and triangle data; undecided triangle laws remain available rather than disappear.
    On the represented whole two-point subobject, the identity and swap factors are different, and the swap's triangle is false.
    A view changing the base category retains the literal factor in its new slice; it transfers an old positive premise only when both inclusion arrows remain literally identical.

  - **Kernel and cokernel maps:** A commutative square (l,r):f->g induces ker(f)->ker(g) by restricting l, and coker(f)->coker(g) by descending r. The actual source inclusion and target inclusion satisfy i_g K(l,r)=l i_f; the actual projections satisfy Q(l,r) pi_f=pi_g r. The finite-free input kernel functor has codomain Modules(R). For R=ZZ/4 and f=2 id_R, ker(f)=(2) is not a free R-module; the direct modular-ring selected kernel algorithm retains its existing coefficient-presentation frontier.
    Finite selected generator cases stay usable; a nonfinite or undecided generator family reaches its named computation boundary.

  - **Existing integer matrix assertions:** For p:ZZ^2->ZZ with p(x)=z and p(y)=0, the square (diag(2,3),2) restricts to multiplication by three on ker(p)=ZZ y. Composing with (diag(5,7),5) restricts to multiplication by twenty-one.
    The cokernels of multiplication by two on ZZ and on ZZ/4 are both ZZ/2; multiplication by three descends to their identity.
    Use the actual finite-free kernel and finitely-presented cokernel functor entries.

  - **Selected presentations:** For selected presentations p:F_1->F_0 and q:G_1->G_0, the actual lifted maps a,b retain q a=b p and pi_N b=f pi_M. A PID Smith comparison D=U A V has square components (V^-1,U) and inverse (V,U^-1); both relation and generator maps survive.
    The corresponding quotient isomorphism uses those actual maps.

  - **Localization and finite Galois stages:** The localized normalization-unit comparison changes the actual rank-one source by b with right identity, and its inverse uses b^-1. The retained cokernel functor gives the same induced comparison.
    For a chosen K->Kbar and K-automorphism sigma, the coslice square is (id_K,sigma); composing it with a retained finite-stage embedding gives its conjugate embedding and the corresponding conjugate open subgroup, retaining K and separability.

  - **Cyclic-cover maps:** For a cyclic algebra R[z]/(z^n-f), base change retains the coefficient map and z-basis coefficients.
    A candidate lift with base pullback sigma and z->c z respects the branch relation exactly when sigma(f)=c^n f. The resulting cover square retains its actual base and cover arrows and local maps.
    Undecided coefficient zero and square equations do not disappear through exact-support enumeration or eager local rechecks.
    Selected branch-law computations remain actual law diagnostics or named frontiers.
    In particular on QQ[x,z]/(z^2-x^2), sigma(x)=-x and c=1 give the genuine map x->-x,z->z; a fixed-QQ[x]-linear extension would incorrectly fix x. Base change x->t+1 sends the same relation to z^2-(t+1)^2 and retains both x and z images.
    For z^2=x with sigma(x)=-x,c=1, the branch equation is false over QQ and must be diagnosed as such.
    An explicitly requested unresolved branch check reaches the named coefficient-equality assertion; default construction retains the equation without forcing that check.

  - **Actual arrows and higher paths:** The ordinary selected implementation remains CommutativeSquare -> NaturalTransformationMorphism -> Sage Morphism.
    It inherits the retained natural-transformation component operations.
    Its actual two strict authored fixed-Mor ancestors are Objects().Mor(fbar,gbar) and Objects(). A fixed H.Mor(square,square) uses the represented discrete identity arrow; the classifying family's Mors use the existing Cat functors and natural transformations with exact endpoint wrappers.
    The independent lower C-arrow initialization for SliceMor/CosliceMor remains explicitly in those open owner rows; this pass does not claim it is already generated.

  - **Protected specifications and execution:** Retain valid finite-set composition, module matrix, presentation, cyclic-cover and Galois assertions at T through their actual declared entries.
    A plain arrow-category object does not acquire the stronger end/isomorphism-arrow placement merely because its represented arrow satisfies that property; use the corresponding explicit constructor.
    Archived kernel_functor/cokernel_functor spellings are reconciled through their actual module-category entries at triage-long-tail.
    No protected file is changed and none of these assertions has run during M1.

  **Unexecuted arrow-Mor-family owner assertions for T:**

  - **Defining family and single entry:** For any owned category C, let A=Ar(C)=[[1],C] and F=A.MorCategory(). For represented arrow objects f,g of A, F.Of(f,g), F.Between(f,g), A.Mor(f,g) and the corresponding packet entry select the identical fixed category H. H retains f,g and classifies pairs (l,r) with r f=g l. Naming the generic MorCategoryConstruction on A resolves to this declared family, not another family.
    The walking-arrow shape is the literal FiniteOrdinalCategory(2); a different indexing category retains its actual functor-category construction.

  - **Exact data and distinct endpoints:** Repeating an entry with the same literal arrow objects retains H. Two equal-labelled but distinct underlying carriers, with their own actual identity arrows and walking-arrow functors, retain their different source and target objects; a value comparison does not merge the fixed categories.
    Raw base arrows first enter through A.object.
    A raw functor enters the existing functor-object entry.
    In Ar(Cat), an actual Cat-arrow enters as the arrow of the base; its underlying functor is not silently reinterpreted as a walking-arrow diagram.

  - **Classification and reuse:** H and Cat().object(H) refer to the same selected family object.
    A fixed SetMor on the underlying finite set does not become an object of F merely because its arrows have a similar representation.
    Family membership reads the recorded construction, without constructing another fixed category.
    A full arrow-property subcategory that adds only a condition on its objects reuses the literal Ar(C) fixed Mor on its admitted endpoints.
    This does not declare an inclusion between arbitrary families whose fixed categories differ.

  - **Nontrivial square object:** On a two-point set X with swap t, take f=g=id_X. The square (t,t) is an object of the fixed commuting-square category and composes with itself to the identity square.
    The proposed pair (t,id_X) has a false square equation, diagnosed when requested.
    These are the actual component maps and laws supplied by ArrowMor; the family does not replace them with unstructured maps or manufacture a commutativity proof.

  - **Family arrows:** For H,K in F, L=F.Mor(H,K) is the literal functor category Cat().Mor(H,K), with the exact represented category endpoints.
    Its underlying arrows retain actual functors H->K. The identity functor on H fixes a retained square object and its represented identity arrow; composition retains the actual functor composite.
    A square in H is not itself a functor H->K.

  - **Fixed-Mor higher arrows:** For represented functors U,V in L=[H,K], L.Mor(U,V) retains their literal natural transformations.
    For K=H and U=V=Id_H, the identity transformation has component id_q at each square object q of H and composes with itself to that identity.
    The supplied path is NaturalTransformationMorCategoryConstruction -> NaturalTransformationMor -> NaturalTransformationMorphism; it is separate from the discrete MorArrowIdentity one level below on H.

  - **Classifying-family higher arrows:** Let G=F.MorCategory(), and let L1,L2 be its selected fixed functor categories.
    G.Mor(L1,L2) retains the exact Cat functor category [L1,L2], with actual CategoryFunctorMor/CategoryFunctorMorphism arrows.
    The identity functor on L1 fixes its actual functor objects and natural transformations.
    Both raw category and previously represented Cat endpoints select the same category; no wrapper change creates another mathematical family.

  - **Generality and computation boundary:** The family requires neither finite objects nor decidable equality of component maps.
    For X=NN and the separately represented n+1 and 1+n maps, it retains the same true square law and unresolved equality diagnostic as ArrowMor.
    It supplies no new enumeration of all squares and no total naturality solver.
    The End/Iso/Aut/Mono/Epi full arrow categories inherit the existing square selection; Slice, Coslice and endofunctor algebras keep their separate declared families.
    The independent Slice/Coslice lower-arrow obligations remain in their existing nodes.
    These assertions are unexecuted during M1.

  **Unexecuted bounded rational-group integral-structure assertions for T:**

  These assert the mathematics of `bounded-rational-group-integral-structures`. M1 source closure does not claim their execution.
  The computation is given G with a finite generating augmentation, the actual inclusion i:L->Res(V), and either a justified finitely generated stable containing module B or a represented finite G. The supplied scalar map of Res(V) remains the one used by the action.
  No specialized indefinite algorithm or another repository's acceptance is a hypothesis.

  1. **Least invariant module.** The retained orbit-span construction has seed i, the actual action on Res(V), and the supplied containing inclusion.
     Its inclusion j:M->Res(V) factors i and satisfies gM=M for every g in G. If N is any invariant submodule containing i(L), then M is contained in N. For finite G, M is the sum of the translates gL. For a finite generating family and stable B, successive spans under generators and their inverses ascend inside the finitely generated ZZ-module B and terminate by its ascending-chain condition.
     The bound is a construction hypothesis; the explicit validator checks its actual containment and stability.
     A false bound is refuted, and unresolved membership does not become either stability or nonexistence.

  2. **Exact residue construction.** For full lattices L<=M, d is the positive exponent of M/L; the retained maps satisfy dM<=L<=M. F=M/dM is the actual cokernel of multiplication by d on M, with projection q. Each g restricts to g_M and descends to an automorphism g_F with q*g_M=g_F*q. The selected submodule is the image of the actual L->M->F composite.
     Among submodules between dM and M, equality and transport are equivalent to equality and transport of their images in F. Literal ambient/scalar maps and nested subgroup inclusions are retained; a subgroup G of H of Aut(V) acts through i_H composed with i_G.

  3. **Required rational-plane values.** Let V have basis e1,e2 and Gram diag(4,1), L=ZZ e1+ZZ e2, and s(e1)=2e2, s(e2)=e1/2. Direct multiplication gives s^2=1 and s^t diag(4,1)s=diag(4,1). With u=e1/2 and v=e2, M=L+sL=ZZ u+ZZ v, L=2ZZ u+ZZ v, M/L is cyclic of order two, and d=2. The action interchanges u and v. F has four elements and the image of L is the line <vbar>; the distinct image of sL is <ubar>. These are exactly the two points of the lattice orbit for G=<s>.

  4. **Finite action and actual word sections.** Let pi:F_free->G be the supplied finite free augmentation (or the one from the enumerated finite G), X the finite orbit of the selected submodule, x0 its selected point, and rho:G->Sym(X) its actual permutation morphism.
     The retained free action is rho*pi.
     The orbit word section w:X->F_free satisfies pi(w(x))*x0=x; its actual composite with pi has target the original G. The image Q of rho is generated by the images of the supplied generators.
     For every q in Q, the retained free word lift t_q satisfies rho(pi(t_q))=q, and its evaluated lift remains in G. Finite image/orbit enumeration uses only this finite action and free words; it does not require a word-preimage solver in the rational source group.
     Finiteness of an orbit permits positive-generator closure, since inverses of finite permutations are positive powers.

  5. **Exact preimage and effective generators.** Let J be the stabilizer of x0 in Q, represented as a subgroup of the literal codomain Sym(X). The returned K is the actual preimage rho^{-1}(J), so K={g:gL=L}, with its original inclusion, rho and target subgroup retained.
     Write coset representatives in Q/J as rho(pi(t_r))J. For each free generator or its inverse a, the word t_{rho(pi(a))r}^{-1} a t_r maps into J. Schreier's theorem generates the full preimage in F_free from this complete family; surjectivity of pi then generates all of K. The actual map E->K from the free group on those words satisfies inclusion_K*augmentation=pi*word_map. The selected generator map is retained literally; the augmentation reconstructed from it agrees pointwise with that map E->K by the free universal property.
     Repeated and identity words need not be removed.
     For the required plane every returned generator is the identity, hence K=1. See [Schreier's lemma](https://leanprover-community.github.io/mathlib4_docs/Mathlib/GroupTheory/Schreier.html).

  6. **Transporters and the 3L separator.** A returned witness for L->sL acts as s; it carries both actual inclusions onto one another, as verified in both directions.
     Every G-translate of L contains 2M, while e1 lies in 2M and not in 3L, so there is no witness from L to 3L. Although the image of 3L in M/2M equals the image of L, 3L is not an intermediate submodule: [M:L]=2 and [M:3L]=18. Thus matching residue images alone must not return a witness.
     Failed exact intermediate containment or a different finite orbit yields None; a missing module solver, unresolved containment, or different ambient datum is not a proof of no transporter.

  7. **Owned cosets and projection triangle.** The returned C=G/K is the existing pointed transitive G-set realization, with literal subgroup K, action X, permutation morphism, selected point and representative section.
     Its equivariant projection has the regular G-set as source; its representative set map has C as source and the original group G as target.
     For each c, projection(representative_map(c))=c, and p(hg)=h*p(g). The representatives of the required plane's two classes act as 1 and s, so |C|=2. These formulas use the actual regular carrier and finite action even when a representative is a known composite word in an ambient representation and arbitrary membership in G is unresolved.
     The admitted-source normalizer is an arrow-evaluation supplier, not permission to accept a fresh ambient point in the public regular-set constructor.
     The identification is the [orbit-stabilizer equivalence](https://leanprover-community.github.io/mathlib4_docs/Mathlib/GroupTheory/GroupAction/Quotient.html).

  8. **Double-coset quotient and proper H.** Given the actual H->G inclusion and effective supplied generators (or represented finite H), restrict the action on the literal C=G/K and take its owned orbit quotient.
     Two points gK and g'K give the same result precisely when g' lies in HgK; the result retains H, C and its quotient map.
     For H=G in the required plane the result has one point; for H=1 it has two.
     A nontrivial proper-H separator is G'=<s,-I> on the same plane, K'=<-I>, H=K'. Here G' is C2 x C2, -I acts trivially on M/2M, and H fixes both classes of G'/K', giving two double cosets.
     An arbitrary subgroup predicate without the data to compute its finite image retains that computation frontier.

  9. **Finite-source and zero-quotient boundaries.** An enumerated finite G without a selected augmentation uses the actual free group on the supplied finite enumeration; its effective stabilizer is still the same retained preimage.
     If the selected lattice is already the stable M, then d=1 and F=M/M is the zero module with one element.
     Its unique submodule has a singleton orbit, K=G, the right-coset set has one point, and every H-double quotient has one point when its action is supplied.
     The quotient retains M's original generator labels, including zero images; no basis of an empty nonzero part is requested.
     With the zero lattice and zero containing bound the same assertions hold with an empty generating family and d=1.

  10. **Unbounded hyperbolic obstruction.** For U with Gram [[0,1],[1,0]], t=diag(2,1/2) is an isometry.
      A t-stable finitely generated integral module containing the standard lattice would contain t^n e2=2^{-n}e2 for every n>=0, contradicting a common denominator for a finite generating family in QQ^2. No bounded invariant containing lattice exists.
      Requesting its finite construction without a justified bound reaches the named assertion, rather than starting an unbounded closure or manufacturing a finite residue action.
      Supplying the standard lattice as a false stable bound is refuted by t(e2)=e2/2. The separate exact predicate defining the lattice stabilizer may still be retained.

  11. **Shared map/action assertions.** On the two labels "a","b", composition of the swap with the inclusion of {"a"} sends "a" to "b", its square is the identity, and composable actual set maps satisfy pointwise associativity.
      Their ordinary/native source ingress is unchanged.
      An absent normalization-hook value is None and selects ordinary conversion in the arrow's caller; it does not assert nonmembership.
      In particular, a literal set containing None still admits and maps that point through its ordinary constructor.
      A composite X->F_free->G and the selected basis map into K retain their actual factors and range; no new subgroup decision follows the augmentation.
      The quotient projection's chain-built regular group carrier uses the existing admitted group-point normalization; native Sage set parents keep ordinary ingress.
      For a supplied finite action, rho(gh)(x)=rho(g)(rho(h)(x)) and rho(1)(x)=x are its defining action laws.
      Evaluating rho from its actual elementwise rule and retaining a finite custom-category join does not request a presentation of G or eagerly diagnose those laws.

  12. **Existing mathematical consumers and scope.** Preserve the natural S3-action's one orbit and order-two point stabilizers, its regular action's unique transporters, the three cosets of a transposition subgroup, and the order-two normal quotient by A3. Preserve the selected preimage Schreier example F(a)->C4 with a mapping to a generator: the preimage of its order-two subgroup is generated by a^2. Existing finite subset cosets and symbolic representative-bearing cosets retain their representations.
      The full-orthogonal-group transporter still compares the two pullback integral lattices and conjugates its isometry through their actual embeddings.
      A general normal quotient group of a predicate preimage may retain its existing native quotient-computation frontier; this node constructs G/K as a G-set and H\G/K, and does not assert that separate group-quotient algorithm.
      All these required executions remain under T; no protected expectation file was edited.

  **Unexecuted orbit-splitting assertions for T:**

  These are the closure assertions of the delivered `G.split_orbit(marked, H)` (`LatticeIsometryMor`, `categories/lattice_morphisms.py`), written in `tests/lattices/test_orbit_splitting_along_finite_index_subgroups.sage`. For `L = <2> + <2>`, `G = O(L)` dihedral of order 8 and `H = ker(O(L) -> O(A_L))` the four sign changes: the pointed lattice `(L, 1 |-> e1)` splits into two `H`-orbits, represented at `+-e1` and `+-e2`, each with stabilizer `H cap g G_m g^-1` of order 2; with `H = G`, and with `H = SO(L)` (a proper subgroup containing the rotation `e1 -> e2`), it is one orbit.
  The sublattice `ZZ e1` (in `Ar(Lattices)`) and the flag `ZZ e1 -> L -> L` (in `Fun([2], Lattices)`) split into two `H`-orbits and form one `G`-orbit.
  An `H` that is neither `G` nor a predicate subgroup containing a character kernel reaches the named assertion.
  The indefinite route reads the apex automorphism generators of the marking from the port (#18) and is exercised by the port's frozen consumer, not by these assertions.

  **Unexecuted finite-index coset assertions for T:**

  These are the closure assertions of `finite-index-orbits-on-projective-line`, written in `tests/groups/test_finite_index_cosets_of_gamma_zero_two.sage`. G = GL(J) = GL_2(ZZ) on J = ZZ e_0 + ZZ e_1, B = Stab_G(ZZ e_0).

  1. **Gamma_0(2).** H = <T, U, -I> with T = [[1,1],[0,1]], U = [[1,0],[2,1]], all in Gamma_0(2). [SL_2(ZZ) : Gamma_0(2)] = 3 (TauCeti `CongruenceSubgroup.Gamma0_prime_index`; Milne v1.31 p. 87; Stein Section 6.1 p. 93); [GL_2(ZZ) : SL_2(ZZ)] = 2 by det onto {+1,-1} (derivation), so the caller-stated index is 6, and H = Gamma_0(2) because a proper subgroup has index greater than 6. With `finite_index_left_cosets(H, 6)` selected, `G.double_cosets(H, B)` has cardinality 2.

  2. **Why 2.** H \ G / B is the set of H-orbits on G/B = P^1(QQ): G is transitive on P^1(QQ) (SL_2(ZZ) already is: Milne Rem.
     2.11; Stein Lemma 1.12) and Stab(infinity) = B (derivation).
     Those orbits are the cusps of Gamma_0(2), sum_{d|2} phi(gcd(d, 2/d)) = 2 of them (Milne p. 88). e = diag(1,-1) normalizes Gamma_0(2) and fixes infinity and 0, so <Gamma_0(2), e> has the same two orbits.

  3. **Separating case.** H = <S, T> = SL_2(ZZ) (Mathlib `SL2Z_generators`; Conrad Cor.
     2.3), index 2: one double coset, by transitivity.
     A presentation error in the adapter that changes coset counts fails the index assertion at either specimen.

  **Unexecuted lattice algorithm dispatch assertions for T:**

  These are the closure assertions of `lattice-algorithm-dispatch`. The research operation supplies the actual mathematical arguments, returns the corresponding owned results, and preserves the assertions below.
  Specialized indefinite classification and traversal remain the selected port's computations.
  No assertion here claims an M1 execution or depends on another repository's acceptance.

  1. **Plain isometries and automorphisms.** For actual integral lattices L and M, a returned plain witness f:L->M has the literal source and target, is bijective, and satisfies b_M(fx,fy)=b_L(x,y). The semantic call is `isometry(Lattices(ZZ),L,M)`. On 2U, interchange the two hyperbolic summands; this gives an integral involutive isometry.
     A lattice with a different rank, signature or determinant cannot become isometric by changing its coordinate presentation.
     The automorphism entry is `automorphism_group_generators(Lattices(ZZ),L)`; its supplied family consists of elements of the actual O(L), and its generated subgroup is O(L) when the selected full algorithm has returned that result.
     No completed primitive-vector or stabilizer family is silently substituted for the full automorphism family.

  2. **Fixed pointed markings.** The marking of v in L is the actual arrow <q(v)>->L sending its selected generator to v, in the coslice with that source fixed.
     An isometry of pointed lattices carries v to w, rather than merely carrying their rational or integral spans.
     In U with basis e,f and b(e,f)=1, the interchange e<->f carries the pointed e to f. No integral automorphism carries zero to e, or e to 2e. The point stabilizer of e is the identity subgroup of O(U), whereas the stabilizer of the sublattice ZZ e contains -id.
     The zero marking is a legitimate noninjective lattice morphism; it is not reclassified as a primitive sublattice.

  3. **All square-zero vector orbits.** For a finite chosen primitive-null orbit family P=(p_0,...,p_(r-1)), the complete representative set is {0} union {c p_i:c>=1,0<=i<r}. Every nonzero vector has a unique positive content c and primitive part; an integral automorphism preserves content. Hence c p_i and d p_j are equivalent exactly when c=d and p_i,p_j are in the same primitive orbit. On U there is one full-O(U) primitive-null class, so zero and one representative of every positive content occur exactly once. The result is countably infinite when r>0, rather than a finite set of primitive points.

  4. **Enumeration and the anisotropic separator.** With r>0, the selected enumeration has E(0)=0 and E(1+(c-1)r+i)=c p_i. Its inverse on these actual selected points has the displayed index; a different point in the same orbit is not thereby a selected representative.
     A finite initial segment and any indexed point can be read without traversing the entire set.
     If P is empty the result is the terminating singleton {0}. For the indefinite integral form x^2-2y^2, an integral isotropic vector is zero, since a nonzero one would make sqrt(2) rational.
     Definite square zero likewise remains {0}. Nonzero square n still has only the finitely many possible contents c with c^2 dividing n. On U at square eight, primitive e+4f and content-two 2(e+f) give two different full-group orbits.

  5. **Finite primitive consumers and subgroup splitting.** The primitive-null orbit decomposition is a finite family supplied through the existing public action/orbit operation.
     For a finite-character subgroup H, split those primitive orbits by the actual finite character quotient first and then retain every positive content, with zero once.
     Since L is torsion-free, Stab(c p)=Stab(p) for c>0. For H=ker(det:O(U)->{+1,-1})={id,-id}, the primitive-null orbits are represented by e and f; the all-vector result is zero together with c e and c f for every positive c. The existing square-two and square-minus-two finite consumers retain their finite results.
     For every subgroup of a definite integral lattice, the square-zero orbit result remains the singleton zero and uses its existing finite route.

  6. **Canonical finite-sequence diagrams.** Let j:A->B and i:B->C be actual arrows of an owned category D. The object constructed from (j,i) lies in the literal Cat().Mor(FiniteOrdinalCategory(3),D), retains the existing finite-sequence functor, and has vertices A,B,C, adjacent arrows j,i and composite i*j from vertex zero to vertex two.
     Actual functor input retains that same functor.
     The ordered adjacent-arrow family has two entries even for (id_A,id_A); repeated arrows are not deduplicated.
     Identity and composition are those of D. The empty ordinal has its unique empty diagram, while an empty arrow tuple alone cannot specify an object at the one-vertex ordinal.
     The walking-arrow realization and every nonordinal functor-category route remain their existing constructions.

  7. **Movable isotropic sublattices and flag ingress.** A primitive isotropic sublattice I<=L is the actual lattice embedding I->L in the canonical walking-arrow category.
     Isomorphisms may change the source basis, so generators e and -e define the same sublattice marking.
     A rank-(1,2) flag retains j:I1->I2 and i:I2->L with both primitive embedded terms.
     The factored j is read in its actual lattice-embedding family, and i*j is the original line inclusion.
     The research entry and the port's returned adjacent-arrow tuple use the same canonical finite-sequence category.
     No ordinary module arrow is advertised as a lattice arrow without that structure.

  8. **Integral flag reconstruction.** For a primitive j:I1->I2 of ranks one and two, retain its cokernel q:I2->C. Then C is free of rank one.
     If t:C->ZZ is a chosen free trivialization and w is a lift through q of t^{-1}(1), the image of a generator of I1 together with w is an integral basis of I2. Mapping this pair through i recovers exactly the returned line and plane.
     In the primitive plane ZZ e1+ZZ e2 in 2U, take the line ZZ(2e1+3e2). Either standard plane basis vector gives index three or two; e1+2e2 instead completes the line to a basis with determinant one.
     A different valid cokernel lift yields the same embedded plane.
     Linear independence alone is insufficient.

  9. **Flag witnesses and incidence consumers.** An isometry carrying a line, plane or flag from source to target sends every retained term onto the corresponding target term and preserves the bilinear form.
     Composing two such witnesses has the corresponding source-to-target orientation; inversion reverses it.
     In 2U, simultaneous interchange e1<->e2 and f1<->f2 carries the line ZZ e1 in its primitive plane to ZZ e2 in that plane.
     The cusp and incidence objects retain their actual line and plane transporters and flag stabilizer.
     Stabilizing the plane alone does not assert stabilization of its selected line, and stabilizing a line as a subobject does not assert pointwise fixation of its generator.

  10. **Perfect-domain semantic traversal.** The unmarked Lorentzian call passes the actual L and mode "total" to perfect_domain_traversal. Its returned cells, facet incidences and side-pairing isometries have that same ambient L; side pairings carry the selected source face to the target face and preserve the form.
      Both Lorentzian sign conventions are admitted by the selected semantic supplier.
      A marked family is a different orbit problem: its unavailable traversal remains an explicit assertion, not an unmarked result relabelled as marked.
      A finite exploration is not a completed traversal and supplies no unsupported generation conclusion.

  11. **Edgewalk sign comparison and original ambient lattice.** For signature (n,1), the semantic edgewalk receives L directly.
      For signature (1,n) with n>1, let N be the actual form scaling L.twist(-1), and T:N->L its underlying-module identification; b_L(Tx,Ty)=-b_N(x,y). Transport a returned wall root r to -T(r), a vertex ray by T, and an isometry g to T*g*T^{-1}. The report retains the literal L, and its root half-space equation satisfies b_L(Tx,-T(r))=b_N(x,r). Reflection in -T(r) is the conjugate of reflection in r. Thus the cone, wall orientation and generated reflection geometry agree in both conventions, including the admitted signature-(1,2) U+A1 specimen.
      The signature-(1,1) case needs no sign change.

  12. **Report structure and computational boundary.** Edgewalk reflectivity is invariant under negating the form.
      The transported report keeps its declared reflectivity, simple roots, vertex cones with their wall roots, and actual polyhedron-isometry generators; the generator subgroup is formed in the original O(L). No Gram-row or dictionary result replaces these semantic data.
      An unsupported specialized search retains its named computational assertion; it does not yield a guessed negative decision, a fabricated witness, or a different mathematical object.
      Definite exact finite computations, supplied action/orbit constructions and the original fixed versus movable marking distinctions remain usable independently of any unfinished specialized port body.
      All required executions remain under T, with protected expectation files unchanged.

  **Unexecuted bilinear-form-owner assertions for T:**

  1. **Defining datum and entry:** an object retains its exact bilinear datum b, its module M, coefficient ring R and value object W. Its unformed_module() is M; the module owner retains the supplied framing and presentation rather than replacing M by a free cover.
     BilinearFormModules(R)(b) uses the general formed-module constructor after checking only the datum's kind and base.
     A quadratic datum q is rejected at that bilinear entry, including the rank-two integral q represented by the lift [[1,1],[0,1]]; there is no implicit polarization.
     An explicitly requested Symmetric category is retained.
     Generic construction of G=[[0,a],[0,0]] retains a even when a=0 is undecided and computes neither a Gram table nor symmetry; symmetry of that b is exactly the equation a=0.

  2. **Complete root inventory:** the original eight functions are an_object, _repr_object_names, super_categories, algebraic_correlation_morphism, ideal_dual, scale_submodule, and the Symmetric and Even subcategory constructors.
     The three parent operations now have their common FormModules home; the added bilinear-kind entry delegates the actual ancestor constructor.
     The original _MorCategory declaration retains FormedModuleMorCategoryConstruction.
     Symmetric means b(x,y)=b(y,x); Even means b(x,x) lies in 2W, with the actual square bilinear datum.
     The example supplier constructs U directly over a declared commutative base, including QQ[C2], without invoking the unrelated equivariant-lattice descriptor.
     Otherwise it selects the zero form on the zero module, which is symmetric and even over any admitted scalar ring.
     FormModules consumes that same witness supplier.
     The hyperbolic plane U over ZZ has Gram [[0,1],[1,0]], zero norms on its displayed generators, pairing one between them, determinant -1 and both declared symmetry and evenness.
     The strict semantic ancestry is FormModules(R), PairingObjects(R), Modules(R), the additive commutative-group/group/monoid/semigroup/magma/commutative-magma ancestors, Sets and Objects, plus ModulesOverCommutativeRings when the actual scalar commutativity decision is literally True.
     A selected framing or a basis is not an axiom of this root category.

  3. **New-home assertions outside the old owner:** on the quadratic ZZ-line q(x)=x^2, the polar b(x,y)=2xy gives correlation x |-> (y |-> 2xy), ideal_dual(1)=(1/2)ZZ in its retained rational span, and defining-form value ideal ZZ. Its associated bilinear module instead has scale 2ZZ. Thus all three moved operations apply outside BilinearFormModules, while correlation and ideal dual keep their scalar-valued square-form codomains.
     On the F2-line q(x)=x^2, the polar pairing is zero although q has nonzero value span; q=0 has the same polar pairing and zero value span.
     Neither a nonzero quadratic form nor existence of a correlation map proves injectivity.

  4. **Exact finite value spans and scalar hypotheses:** finite selected module generators suffice, including redundant or torsion generators.
     Bilinear values b(g_i,g_j) span every b(x,y). For quadratic q, q(g_i) and q(g_i+g_j)-q(g_i)-q(g_j) span all q-values by the quadratic expansion, and every displayed polar value is itself a difference of q-values.
     No division by two is used.
     For the A2 Gram [[2,1],[1,2]] over Zmod(8), scale is the unit ideal because the off-diagonal value is one; this branch does not request a fraction field.
     Over ZZ with QQ-valued Gram diag(1/2,3), the scale is the fractional ideal (1/2)ZZ. A genuinely module-valued form returns the left submodule of its actual value module.
     Conditionally on the admitted left-bilinear datum b(a,b)=ab E11 over upper-triangular rational 2-by-2 matrices R, the value span is R E11; it excludes E12 and is not the two-sided ideal generated by E11. This last assertion specifies the correct value-span operation and does not claim completion of a separate noncommutative tensor-form constructor.

  5. **Quadratic and pairing value objects remain distinct:** in the discriminant form of the ZZ-line with Gram [2], the nonzero class g has q(g)=1/2 in QQ/2ZZ and b(g,g)=1/2 in QQ/ZZ. The generated q-value subgroup has order four and the b-value subgroup has order two.
     The actual quadratic torsion override retains its q-value ambient.
     In the A2 discriminant, the corresponding generators 2/3 in QQ/2ZZ and 1/3 in QQ/ZZ both have order three but still belong to different literal value objects.
     The protected fraction-field-quotient assertions retain both conventions.

  6. **Correlation values:** for nonsymmetric integral G=[[0,1],[0,0]], the left correlation sends e0 to the functional taking e1 to one; its existence needs neither symmetry nor nondegeneracy.
     The zero form has zero correlation.
     In a finite covector containing an actual coefficient a whose equality with zero is unresolved, that coefficient remains in the finite containing family.
     For U, the correlation takes coordinates (3,7) to the functional with coefficients (7,3). The selected framed-free supplier and the ideal-dual domain/rational-span hypotheses remain explicit computation boundaries.

  7. **Formed arrows are actual pairs:** an arrow A->B retains f:A->B and h:W_A->W_B with h(b_A(x,y))=b_B(f(x),f(y)), or the corresponding q equation.
     Composition of (f,h) after (g,k) is (f*g,h*k), with literal outer endpoints and pointwise value f(g(x)); the retained ordinary module constructor supplies its first component without a recursive stronger-arrow cast.
     The exact canonical identity pair is a two-sided unit, including on an infinite represented module.
     For A2, the swap has square identity.
     The map e0 |-> e1, e1 |-> e1-e0 has cube -id and sixth power id, and its matrix satisfies F^t G F=G. Doubling e0 changes its norm from two to eight and is not form-preserving.

  8. **Value-map identity is a separate question:** the pair (id,3):A2->A2(3) satisfies the full form square, but its value map is not the identity.
     A separately represented identity value map compares mathematically with the canonical identity; literal object identity is sufficient, not necessary.
     On a nonzero zero-form module, (0,id) preserves the form but is not an embedding.
     For a zero form with nonzero value module, (id,0) and (id,id) are distinct formed arrows; the underlying-module functor sends both to the same f=id.
     Its output is an actual ordinary ModuleMor map with the exact structured endpoints returned by its object operation.
     This forgetful functor is not universally faithful.

  9. **Finite and undecided equations:** for proved-linear f,h and a proved-finite selected spanning family, the finite b-equations, or q-values on generators and their pairwise sums, determine the universal form equation.
     A single decided failed probe disproves it.
     Successful probes without the linearity premises do not establish the universal law.
     In the finite scalar Gram case, the existing Tensor.pullback supplies F^t G_B F; the diagnostic compares its public components using owned conjunction.
     An unresolved comparison stays an owned proposition, and a decided false conjunct still makes the complete conjunction false.
     The zero source has the true empty conjunction for admitted linear maps.

  10. **Infinite represented source:** let M=QQ.free_module(NN), equip its zero bilinear form, and represent fresh generator-image identity maps.
      The module owner can retain their equality as an exact proposition.
      Formed equality conjoins both component equalities and inequality retains the owned negation; no proposition is Boolean-coerced.
      A general form-square request without a finite spanning computation retains its exact atomic proposition and does not enumerate NN. The canonical identity pair is recognized from its defining maps and remains a proved positive case.

  11. **Value conversion and explicit validation:** for R=QQ[t], scalar r is represented by r times the chosen generator of the actual rank-one regular R-module, and its framing coordinate recovers r. Identity map_value therefore returns r without identifying the regular module with R or calling module_over_extension on that regular module.
      Genuine extension values continue through their retained scalar-restriction realization.
      Explicit form-preservation checks distinguish false from unresolved; same-parent reuse honors check=True in fixed, embedding and fibered entries.
      Embedding injectivity checks the retained first component rather than the embedding's claimed placement, rejects a decided noninjective map, and names an unresolved computation.
      Default constructors retain their supplied laws without executing these validators.

  12. **Scalar changes and symmetry consumers:** the existing fibered supplier composes actual ordinary semilinear maps and retains the composed scalar map, scalar-extended source, linearization and transported value map.
      Along ZZ->QQ->QQ[t], the A2 form and generator identities satisfy the same form squares after extension; identity and composition use the original outer endpoints.
      In one fixed fibered parent, pair equality conjoins the actual semilinear and value-map comparisons.
      On the zero-form QQ-line over id_QQ, (id,0) and (id,id) are distinct fibered arrows even though their underlying semilinear maps agree; unresolved comparisons and their negations remain owned propositions.
      Scaling a symmetric form and extending its scalars preserve symmetry by their equations.
      The polar q(x+y)-q(x)-q(y) is symmetric.
      For the integral line with Gram [2], its metric dual keeps a ZZ-module with QQ-valued Gram [1/2]. The Vinberg root Gram 2I_3-J_3 has eigenvalues 2,2,-1 and signature (2,1). On the represented toric P2, the hyperplane class h has b(h,h)=1; degree-two cup product is symmetric.
      These producers request or transfer Symmetric directly.
      The Legendre skew form [[0,1],[-1,0]] over ZZ remains bilinear without symmetric placement.

  13. **Actual ordinary and higher providers:** fixed formed Mor uses FormedModuleMor and the generated FormedModuleMorphism over its selected ordinary module-arrow implementation, then the additive and set-map providers down to CategoricalMor.ElementMethods.
      It is not made into a matrix space or an additive group merely because the ordinary module Mor is one: on A2, id+id=2id is an ordinary linear map and fails the form-preservation equation.
      The existing FormEmbeddingMor adds first-component injectivity; this is not full categorical monicity for general pairs.
      On a zero-form line, m=(id,0) has injective f but m*(id,0)=m*(id,id), so it is not monic.
      The complete categorical-Mono construction/composition/value-endpoint correction remains at the already open placement-owner-formembeddingmor; the present consumers with identity value map and their shared form diagnostics do not require that independent extension.
      The fibered family retains the ordinary varying-ring supplier.
      Inside a fixed formed Mor, the actual higher path is _DiscreteTwoMorCategoryOf -> MorArrowDiscreteMor -> MorArrowIdentity: a retained arrow has its identity two-arrow with literal endpoints and identity composition, while two distinct retained arrow objects have no such represented arrow between them.
      Between fixed Mor objects, the classifying family uses actual Cat functors with Cat.object endpoints; its next fixed arrows are natural transformations with the usual component equations.
      No new higher-arrow provider or equality decision is introduced.

  14. **Execution and remaining computation boundaries:** these are true mathematical/source assertions retained for T, not runtime results.
      No Sage import, project import or mathematical specimen was executed in this M1 pass.
      Generic absent finite spanning data, unsupported correlation/ideal-dual realization, undecided coefficient/linearity/injectivity questions and the selected image/module computations retain their named frontiers.
      The independent direct Tensor.is_symmetric predicate still uses Boolean all; generic formed construction no longer calls it, and its own exact-predicate repair remains named under triage-long-tail.
      Protected automatic-symmetry and eager-validation expectations require their declared-constructor/explicit-check reconciliation; the false assertion that (id,3) preserves the value map exactly is replaced mathematically by item 8. The primary bilinear-map and isometry definitions and finite-basis Gram identity are documented in [Mathlib BilinearMap](https://leanprover-community.github.io/mathlib4_docs/Mathlib/LinearAlgebra/BilinearMap.html), [BilinearForm Isometry](https://leanprover-community.github.io/mathlib4_docs/Mathlib/LinearAlgebra/BilinearForm/Isometry.html), and [Matrix BilinearForm](https://leanprover-community.github.io/mathlib4_docs/Mathlib/LinearAlgebra/Matrix/BilinearForm.html).

  **Unexecuted automorphism-family-owner assertions for T:**

  1. For an admitted category C, the public `AutCategoryConstruction(C)`, `C.AutCategory()` when that owned surface is present, and `_category_packet(C).Auts()` return the same family F, with its actual C retained.
     Repeated calls preserve that identity.
     The public export is a thin call to the existing packet, including the packet's existing native-Category boundary; no second mathematical datum or remembered population is introduced.

  2. Choose C=Sets(), an actual two-element set X, and H=C.Aut(X). Then H already belongs to `AutCategoryConstruction(C)` without a separate call to that public spelling's `Of`. This is the concrete membership assertion formerly separated by the public subclass's `(cls,id(C))` cache key.
     Membership consults the existing object ledger (including its Cat-object unwrapping); it does not enumerate or construct a new fixed category to prove membership.

  3. With X normalized by the actual C endpoint operation, `F.Of(X) is _category_packet(C).Isos().Of(X,X)` (equivalently `C.Iso(X,X)` when that owned surface is present), `F.Between(X,X) is F.Of(X)`, and both fixed endpoints are the retained normalized X. A genuinely different second endpoint Y is rejected by the diagonal entry even when X and Y have the same finite cardinality and `Iso_C(X,Y)` is nonempty.
     Aut_C(X) means Iso_C(X,X), not the family of all isomorphisms out of X.

  4. When a property category C inherits a fixed Iso object H literally from its actual defining category D under the existing same-declaration/same-Mor criterion, querying `C.AutCategory().Of(X)` records that same H. Its already attached `aut_family()` remains the canonical family of D. It is not reattached to every queried property family.
     For C=Sets(), where C itself defines the fixed object, `H.aut_family() is F`. These assertions preserve both the single fixed object and each legitimate classifying role.

  5. Let X be the two-element set and s its swap Set-arrow.
     The actual inverse-pair datum (s,s) in `Sets().Core().Mor(X,X)` retains the literal forward and inverse base arrows, has endpoints X to X, and satisfies s(s(x))=x at each point.
     Its represented automorphism g is accepted by H=Sets().Aut(X), and g*g equals H.one(), the identity automorphism.
     A constant endomap is not invertible.
     Thus the underlying mathematical End set has four elements and the Aut group has two and is isomorphic to C2; invertibility is extra structure beyond being an endomap.

  6. The retired public class introduced zero operations.
     Its existing provider contributes exactly seventeen effective construction names: six from `_AutCategoryOf`, the inherited Iso-reuse declaration from `_IsoCategoryOf`, and ten from `_MorCategoryOf`. Witness selection, `family_over`, endpoint normalization, cache, attachment and membership remain at those actual owners.
     The four strict semantic ancestors are the actual C Iso family, MorCategories(), Cat() and Objects(); implementation classes are not additional semantic ancestors.

  7. For H=F.Of(X) and K=F.Of(Y), the ordinary family Mor L=F.Mor(H,K) is the existing `_FunctorCategory`, retaining `Cat().object(H)` and `Cat().object(K)`. Its actual underlying arrow owner is `CategoryFunctorMor` and its represented arrows use `CategoryFunctorMorphism`. These arrows are functors between the represented fixed categories.
     A functor between the discrete categories underlying automorphism sets need not preserve the group unit, so this Mor is not silently replaced by a group-homomorphism owner.

  8. For represented functors U,V admitted by L, the fixed higher path L.Mor(U,V) is selected by `NaturalTransformationMorCategoryConstruction`, with `NaturalTransformationMor` and `NaturalTransformationMorphism`. Its identity transformation has identity components, and vertical composition composes the corresponding components.
     The compatibility entry changes neither the represented functor endpoints nor this transformation data.

  9. For G=F.MorCategory() and admitted fixed functor categories L1,L2, G.Mor(L1,L2) follows the existing Cat functor route between those exact represented categories.
     This classifying-family higher path is separate from item 8. The selected fixed diagonal H has its own discrete two-arrow route, `_DiscreteTwoMorCategoryOf -> MorArrowDiscreteMor -> MorArrowIdentity`: an automorphism object has its identity two-arrow, while two distinct swap/identity objects have no nonidentity two-arrow between them.

  10. No inverse solver, inverse-equation check, map-equality coercion or finite enumeration is added by family selection, `Of`, `Between`, `an_object`, `family_over`, or the ordinary/higher family constructions.
      The existing eager generic Core inverse-pair check and legacy generated-element route are separately recorded at `placement-owner-coremor`; this pass does not invoke them to select a fixed category or claim them repaired.
      The protected two-point group's counting/isomorphism theorem is retained, while ordinary group-engine `.order()`/`.is_isomorphic_to()` and no-argument fixed-category `.identity()` spellings remain named for reconciliation at `triage-long-tail`. `H.one()`/`identity_automorphism()` denotes an automorphism; `H.identity(arrow_object)` denotes a two-arrow.
      All ten groups are mathematical/source assertions, not executed results.

  **Unexecuted augmented-simplex-owner assertions for T:**

  - **Exact finite-order datum:** Write O_n={0,...,n-1} with its natural order, including O_0=empty.
    AugmentedSimplexCategory has these objects and monotone maps.
    The nonempty part agrees, after the cardinality/dimension shift, with the primary [Mathlib simplex-category definition](https://leanprover-community.github.io/mathlib4_docs/Mathlib/AlgebraicTopology/SimplexCategory/Defs.html); adjoining O_0 supplies the initial object in the primary [augmented construction](https://leanprover-community.github.io/mathlib4_docs/Mathlib/AlgebraicTopology/SimplexCategory/Augmented/Basic.html).
    No thin ordinal-order-type category or arbitrary unordered-set arrow theory is substituted.

  - **Canonical entry and notation:** finite_ordinal_set(3) has exactly the points 0,1,2, owned cardinality 3 and ordinal order type 3. Its cached entry gives one counting target for the same represented size.
    Sets.Δ[2] is O_3; Sets.Δ[-1] is O_0. The separate Sets.Δ[aleph_0] entry is NN, which is outside this finite category.
    A negative cardinality or nonintegral value does not define O_n.

  - **Actual enumeration base:** O_n retains itself as index_set, with element_at(k)=k and index_of(k)=k on 0<=k<n. Its ranking map and inverse are the identity functions on those positions, built through the existing shared ranking-isomorphism supplier.
    Iteration reads the finite positions directly; it does not recurse through its own index set.
    On O_0 both inverse identities hold for the unique empty function, without choosing an element of the empty set.

  - **Normalization and membership:** In O_3, positions 0 and 2 are admitted and normalized to the corresponding owned natural; -1 and 3 are excluded.
    The Python, owned-natural and admitted Sage-integer spellings retain the same mathematical positions.
    A name outside O_n is not silently clamped or assigned a ranking position.

  - **Ancestor specimen and placement:** The finite ordered enumeration ('a','b','c') is an object of the existing finite-order owner, with ranking a->0, b->1, c->2 and the inverse values retained.
    It is not the canonical natural-position object O_3. Thus the general ranking construction already belongs to EnumeratedSets, while the identity base implementation requires the actual canonical ordinal datum; it cannot replace the general map on labelled enumerations.
    The nine ordinal-object operations retain their existing homes.
    The explicit order validator belongs to the existing well-order arrow provider: the labelled ranking, viewed in WellOrderedSets().Mor(labels,O_3), is a monotone map outside the canonical-ordinal owner and passes the same finite diagnostic.

  - **Monotone-map separation:** In C.Mor(O_2,O_3), with C=AugmentedSimplexCategory(), the six maps have value pairs (0,0),(0,1),(0,2),(1,1),(1,2),(2,2). Each is monotone; these are all possibilities because f(0)<=f(1). Constant maps show that monotone does not mean injective or strictly increasing.
    The permutation 0->1,1->0 is a valid underlying set map on O_2 but fails the order equation.
    Its finite diagnostic rejects that proposed order morphism only when checking is requested.
    The inherited bare O_2.Mor(O_2) entry selects all set maps and retains that permutation; an explicit category=C request selects the monotone theory.

  - **Explicit checking and the infinite separator:** With the session's strict-checking flag off, H(function) retains the proposed order-map datum and its exact set-map endpoints without checking monotonicity.
    H(f,check=True) also checks an already represented f before returning that same f; f.validate_order_preservation() requests the same diagnostic directly.
    The monotone finite maps above pass it.
    The three-point reversal r(k)=2-k fails at 0<=1 because 2 is not <=1, and an explicit check diagnoses this counterexample.
    Its default construction supplies no evidence for the law.
    The successor map NN->NN, n->n+1, is genuinely monotone and can likewise be constructed from its evaluator; the existing optional arbitrary-map diagnostic still names its finite-source computation frontier.
    This separates correct general construction from availability of that particular check.

  - **Identity, composition and exact values:** Let f:O_3->O_2 have values (0,0,1) and g:O_2->O_3 have values (0,2). Both preserve order; g*f has values (0,0,2), and f*g=id_O_2. The underlying set-function composite of the three-point reversal with itself is the identity.
    The validator checks that resulting evaluator, so it accepts the identity even though the proposed factors each fail their laws; it does not infer the composite's law from failed factor checks.
    The actual underlying set maps retain the literal source and target.
    Equality and the identity decision compare those represented functions; the selected well-order owner supplies the inherited operations.

  - **Empty and terminal objects:** There is exactly one monotone map O_0->O_n for every n, including n=0. There is no map O_n->O_0 when n>0. The one-point order O_1 is terminal, since every source has exactly one function to it and that function is monotone.
    These statements distinguish the augmented category from its nonempty part and do not treat an empty-source evaluation as a point.

  - **Actual families and higher paths:** The ordinary C.Mor(A,B) is literally the existing WellOrderedSets().Mor(A,B) on the exact represented endpoints, because the inherited-family selector discards its weaker set-map candidate.
    This does not identify the two classifying families.
    Its family functors use Cat's actual functor provider.
    The fixed higher path uses the actual natural transformations between those functors; the classifying-family higher path again uses functors between the exact represented fixed categories.
    Neither is the fixed Mor's separate discrete identity-only two-arrow path.

  - **Computation boundary:** The current owner supplies a represented finite size and decidable natural-position order, so its explicitly requested arbitrary-map diagnostic has a finite comparison population.
    For a comparison implication, a false antecedent or true consequent is sufficient; only a true antecedent and false consequent give a counterexample.
    Unresolved comparisons remain unresolved, while a later definite counterexample still decides failure.
    This does not provide an algorithm for arbitrary infinite well-order maps, enumerate an unrepresented finite predicate subset, or compute the cardinality of every Mor family.
    The six-map and empty-map statements above are mathematical closure assertions, with their actual construction/evaluation cases retained for T. No assertion was executed during M1.

  **Unexecuted augmentation-owner assertions for T:**

  - **Definition and exact canonical category:** Fix a commutative ring R and its retained scalar algebra S=U_R(R). Augmented R-algebras are the objects epsilon:A->S of the existing slice of associative unital R-algebras over S. A morphism f satisfies epsilon_B f=epsilon_A. Both category spellings select the same interned category, with the same R, S, source and target objects; equal-labelled but distinct retained carriers are not merged.
    This is the specialization of the primary [AlgCat](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/Category/AlgCat/Basic.html) and [Over](https://leanprover-community.github.io/mathlib4_docs/Mathlib/CategoryTheory/Comma/Over/Basic.html) definitions.

  - **Shared chosen-arrow owner outside augmented algebras:** In the slice of Sets over a one-point set Y, the constant map p:X->Y from a two-point set is the one retained slice datum of its structured object.
    The existing category.arrow entry returns that literal p; this object is not an augmented algebra.
    The same SliceCategory datum initializer and lookup now supply augmentation storage, while the algebra transport supplies the separately required structured source endpoint.
    There is no second augmentation field or new claim about the independently unfinished generic slice lower-arrow initialization.

  - **Scalar parameter and central action:** For R=QQ[t], the scalar target carries the identity R-action, even though R originally has its QQ-algebra structure.
    Its canonical scalar realization retains the same ring elements and unit.
    An augmentation of a QQ-algebra supplied to the category over ZZ does not change that category's parameter to QQ. Noncommutative coefficient rings are outside this R-algebra parameter domain.
    No nontriviality, freeness or finite generation of R or A is assumed.

  - **The split augmentation datum:** For a genuine unital R-linear epsilon and scalar structure eta, epsilon eta=id_R, since epsilon(r*1)=r*epsilon(1)=r. Its kernel I is a two-sided ideal, and a maps to (epsilon(a),a-eta(epsilon(a))) in R direct_sum I, inverse to (r,i) maps to eta(r)+i. This is an R-module splitting, not a claim of a ring product decomposition.
    When R is nonzero I is proper.
    For A=R[x] with evaluation at zero, I=(x).

  - **Augmentation-preserving arrows:** Over QQ, polynomial substitutions x->x^2 and x->-x preserve evaluation at zero; their identities and composites remain in the same augmentation-preserving Mor.
    Translation x->x+1 is a unital QQ-algebra map but fails the augmentation equation at x. These are arrows in the explicitly requested augmentation category; x->x^2 need not preserve the retained polynomial grading.
    An explicit ordinary or root algebra-Mor request retains its weaker law.
    Matching object Mor/*Hom* requests follow the exact retained default theory: the augmentation triangle, the conjunction with grading, or the canonical power-construction maps where both endpoints retain that same default.

  - **Undecided equation:** Over a represented commutative ring with an element a whose equality to zero is undecided, substitution x->x+a preserves evaluation at zero exactly when a=0. It retains that actual equation, not a guessed boolean or a newly asserted certificate.
    A decided nonzero value refutes the equation when checked.
    Construction does not eagerly decide equality.

  - **Actual square and lower map:** The augmented arrow retains its actual unital algebra map f on the exact structured endpoints and the existing square with vertical arrows epsilon_A,epsilon_B and horizontal arrows f,id_S. The generated arrow supplies the same module, additive, multiplicative, unit and ring-map operations as its selected lower map.
    Identity and composition use the existing square operations and the actual lower maps.
    A failed or unknown sufficient input equation does not refute the output equation: inverse translations compose to identity.

  - **Transport outside the old generator-map owner:** The unframed algebra S=QQ[t] viewed over R=QQ[t] has an identity augmentation.
    Adding the augmentation keeps the exact underlying module, multiplication and unit, and the returned augmentation starts at that exact structured object.
    The common unital map construction applies without choosing algebra generators.
    For same-data transport each linearity, multiplicativity and unit decision is retained independently; a false or unknown law is not replaced by the truth of the other two.

  - **Selected representations:** A chosen presentation such as QQ[t]/(t^2), a framed free algebra, and a sparse free algebra retain their actual selected map representations when an augmentation or its morphism is constructed.
    Evaluation at t=0 respects t^2=0; a proposed image t=1 does not.
    Transport never treats a linear map as a list of generator values or substitutes a different free presentation.

  - **Symmetric, tensor and power inputs:** For a retained R-module M, the augmented symmetric and tensor algebras retain that exact M as their generating module, along with the same selected framing and generating map when supplied.
    Exterior and divided-power algebras retain M and their actual power flavor and graded-piece family.
    Their canonical augmentation sends 1 to 1 and every positive-degree component to zero; this holds for torsion coefficient rings and nonfree modules wherever the existing construction is represented.
    Between two canonical power constructions, the actual selected degree-one map induces the power map, including the divided-power law, and preserves those augmentations.
    Changing the chosen augmentation retains the literal underlying power construction but selects the corresponding augmented arrow theory by default; an explicit Power-category request retains its own defining construction law.
    Over R=QQ[e]/(e^2), the rank-one exterior algebra R[x]/(x^2) admits both epsilon_0(x)=0 and epsilon_e(x)=e. The underlying identity is a power-construction map and preserves grading, but from epsilon_0 to epsilon_e it fails the augmentation equation.
    Thus a canonical power source cannot choose the power default merely because the target still has that power object structure; both retained endpoint choices matter.

  - **Grading and the actual ground map:** The current graded-plus-augmented datum retains a graded algebra and its chosen epsilon:A->R; ground_ring_augmentation is that literal selected map.
    There is no supplied intermediate arrow A->A_u. On QQ<x,y> with deg(x)=0 and deg(y)=1, evaluation of both generators at zero is an augmentation, but A_u=QQ[x] is not central because xy differs from yx.
    On graded QQ[x], evaluation at x=1 is an algebra augmentation whose degree-preservation law must not be inferred.

  - **Graded arrows:** Between the corresponding graded augmented objects, a requested graded augmented arrow preserves both the grading and epsilon.
    The two conditions remain independent.
    The composition of two known degree-preserving arrows is degree-preserving.
    In the graded algebra QQ[x]/(x^3), retaining the actual finite homogeneous module frame (1,x,x^2), the substitutions f_+(x)=x+x^2 and f_-(x)=x-x^2 are inverse unital augmentation-preserving maps.
    Neither preserves the grading, but their composite is identity; f_+ composed with identity still fails degree preservation.
    These are proposed graded arrows with independently checkable false degree laws, not genuine graded morphisms.
    Failed or undecided input degree laws therefore trigger the resulting map's own diagnostic; they do not justify either unconditional truth or a converse refutation.

  - **Group-algebra producer:** For any represented group G, the augmentation of R[G] sends the basis element g to 1 and a finite sum sum a_g g to sum a_g. Its product law follows by distributing finite sums and the group product; its unit is the basis element of the identity.
    For G=S_3 over ZZ, the sum of all group elements maps to 6 and g-1 maps to zero.
    For a generator g of C_3, epsilon(2[g]-[g^2]+3[1])=4. No finite-group hypothesis, coefficient-zero decision or chosen finite group-generator set is required for the coefficient-sum formula.

  - **Canonical ring comparison and scalar change:** For R=QQ[t] and S its retained self-based scalar algebra, the canonical comparison S->R reads the exact original R-element and is inverse to the identity scalar structure.
    Composing it with the algebra augmentation gives the group augmentation with literal ring target R. Both selected forms are recognized; the ring-target map sends t[1]+(t^2+1)[g] to t^2+t+1. Modules(R)'s trivial action and its invariant/coinvariant adjunctions use the R-target map; scalar change along the S-target map retains its exact S endpoint through the existing generic functor.
    No averaging or invertibility of the group order is imposed.

  - **Family and both higher paths:** With F the actual augmentation-Mor family and H,K its fixed Mor objects, F.Mor(H,K) is the literal Cat functor category L=[H,K]; L.Mor(U,V) supplies the natural transformations between its actual functors.
    With G=F.MorCategory(), G.Mor(L1,L2) supplies functors between its exact fixed categories.
    Their identities and composition retain those data.
    The ordinary fixed algebra Mor's lower discrete identity path is a separate construction.

  - **Computation frontiers:** The same-data transport and commuting square do not choose a kernel, normalize a general coefficient expression, or prove arbitrary extensional equality.
    Kernel and ideal computations retain the actual inherited module or ring owner and their named presentation/coefficient requirements.
    Existing nonfree higher-power and arbitrary-target extension assertions, generic exact-S coextension requirements, and undecided equality propositions remain explicit.
    The selected underlying module realization already rejects an additional private engine; the augmentation wrapper uses that existing owner and does not claim to compose a second unsupplied engine.
    The canonical nonfinite S->R ring comparison is mathematically multiplicative by its retained ring-element crossing, while its inherited generic multiplicativity diagnostic may still return the named proposition; no new decision flag is asserted.
    These are source-delivered mathematical assertions; none is reported as executed during M1.

  **Unexecuted retired associative-algebra-Mor-family assertions for T:**

  - **Defining maps:** Over a commutative scalar ring R, an algebra map retains an R-linear f:A->B and f m_A=m_B(f tensor f). Associativity constrains A and B, without adding another arrow equation.
    In the unital theory f(1_A)=1_B is also required.
    These distinctions agree with the primary definitions of [NonUnitalAlgHom](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/Algebra/NonUnitalHom.html) and [AlgHom](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Algebra/Algebra/Hom.html); the root multiplication law is meaningful without associativity.

  - **Canonical family and exact data:** With P the retained AssociativeAlgebraMorCategoryConstruction spelling, P(C) is C.MorCategory() and P(C).Of(A,B) is C.Mor(A,B), with the identical scalar category and endpoint objects.
    Apply this to Algebras(R), its associative and associative-unital refinements, and MatrixEndomorphismSpaces(S). Repeated entries reuse the same family and fixed Mor.
    Equal-labelled but distinct retained modules do not become the same endpoints.
    Membership and both higher-arrow constructions use that actual family.

  - **Associative algebra without a unit:** Let V have basis x,y over QQ and zero bilinear multiplication.
    It is associative and has no two-sided unit, since any proposed unit sends x to zero rather than x. The linear maps diag(2,3) and diag(5,7) preserve its product; their composite is diag(10,21). These are ordinary multiplicative linear maps and require neither a chosen unit nor a free-word presentation.

  - **The common law outside associativity:** On the QQ-module with independent basis x,y and bilinear table x*x=y, x*y=y*x=x, y*y=0, associativity fails because (x*x)*y=0 while x*(x*y)=y. Its identity and zero maps are nevertheless multiplicative linear endomorphisms.
    The existing root algebra Mor supplies these maps; retiring the duplicate family does not relocate this law to the associative property or create a new family inclusion.

  - **Product and unit separators:** On the ordinary scalar algebra QQ, the zero map is QQ-linear and multiplicative, but sends one to zero.
    The root/associative theory permits that map; a proposed unital map retains a false unit equation, diagnosed when explicitly checked.
    The linear map 2 id fails multiplication preservation, since its two product composites send 1 tensor 1 to 2 and 4. Default construction is not a proof, and no eager rejection is asserted.

  - **Actual selected presentation:** For B=QQ[t]/(t^2), the quotient and the unital evaluation B->QQ sending t to zero retain their actual chosen presentation, scalar map, unit and relation.
    P applied to the associative-unital category keeps its existing selected presented-algebra Mor, rather than forcing the generic multiplicative linear class.
    Repeating the alias or category entry recovers the same parent and maps.

  - **Matrix theories and actual scalar centre:** On M_2(QQ), conjugation by the permutation matrix exchanging the two basis labels preserves products and the identity, and exchanges e_11 with e_22. Transposition is linear and fixes the identity but fails multiplicativity: for e_12,e_21 the two proposed product images are e_11 and e_22. For a noncommutative coefficient ring S, the matrix endomorphism algebra and its identity map retain the actual Z(S)-scalar structure and unit.
    P returns MatrixEndomorphismSpaces(S)'s existing unital family; it does not select a weaker map theory or replace the retained centre.

  - **Actual generated providers and higher arrows:** Root/associative fixed Mors retain MultiplicativeAlgebraMorphism together with the selected module, additive, magma and set-map providers; the unital families retain their extra unit provider and selected algebra realization.
    For the canonical returned family F and H,K in F, L=F.Mor(H,K) is the exact Cat functor category [H,K]. L.Mor(U,V) retains the natural transformations of actual functors U,V. For G=F.MorCategory(), G.Mor(L1,L2) retains functors between its exact fixed categories.
    Identity and composition preserve their actual data at each level; the fixed algebra Mor's lower discrete identities remain separate.

  - **Preserved computation boundaries:** The compatibility entry performs no equality decision or algebra computation.
    Actual undecided linearity, multiplicativity, unit and presentation equations remain with their existing owned decisions or named algorithm frontiers.
    Finite selected computations and the actual matrix, free and presented suppliers remain unchanged.
    No import, subclass, selector assignment or current caller depends on the retired class; the exported callable remains.
    All these mathematical assertions are unexecuted during M1.

  **Unexecuted absolute-Galois Frobenius assertions for T:**

  The definitions are Mathlib's `IsArithFrobAt` and `AlgHom.IsArithFrobAt.apply_of_pow_eq_one` (`Mathlib/RingTheory/Frobenius.lean`, lines 26--44 and 107--110) and `modularCyclotomicCharacter.toFun_unique` (`Mathlib/NumberTheory/Cyclotomic/CyclotomicCharacter.lean`); `lean-categories` names the Frobenius `serreFrobeniusSubstitution` (`LeanCategories/Algebra/ArithmeticFrobeniusData.lean`). Every value below follows from them: a Frobenius at a prime above `p` sends an `m`-th root of unity with `p` not dividing `m` to its `p`-th power.

  - **The element.** For `G = AbsoluteGaloisGroup(QQ)` and a prolongation `P7 = PrimeProlongation(7, ...)` of `7` to `Kbar`, `s = G.frobenius(7, prolongation=P7)` lies in `G`, and `s.conjugacy_class()` is `G.frobenius_class(7)`, whose `representative(P7)` is a Frobenius element at `P7`. `G.frobenius(7)` with no prolongation is a Frobenius at an unspecified prime above `7`; it lies in `G`, `G.frobenius_class(7).representative()` is such an element, it restricts to the abelian stages `QQ(i)` and `QQ(zeta_5)` as below, and its restriction to the splitting field of `x^3 - 2` (Galois group `S_3`) asserts and names the prolongation.
    Two bare `G.frobenius(7)` are equal only as an undecided proposition.

  - **Unramified restrictions.** On the stage `QQ(i)`, with `i` a square root of `-1`, `s` restricts to the automorphism `i -> i^7 = -i`, and a Frobenius at a prime above `5` restricts to the identity, since `i^5 = i`. On `QQ(zeta_5)`, `s` sends `zeta_5` to `zeta_5^2`, since `7 = 2 mod 5`. These hold at every prolongation.

  - **Cyclotomic character.** `chi_5.value_at_frobenius_class(G.frobenius_class(7)) = 2` and `chi_5.value_at_frobenius_class(G.frobenius_class(11)) = 1`. On elements, `chi_5(s) = 2`, read through the stage `QQ(zeta_5)`, and for Frobenius elements `s7` and `s3` at prolongations of `7` and `3`, `chi_5(s7 * s3) = 1 = chi_5(s7) * chi_5(s3)`.

  - **Separating cases.** `5` ramifies in `QQ(zeta_5)`: `Phi_5(x+1)` is Eisenstein at `5`. So restricting a Frobenius element at a prime above `5` to that stage asserts that the inertia lift is not retained.
    `chi_5.value_at_frobenius_class(G.frobenius_class(5))` asserts that `5` is not prime to `5`. `chi_5(G.one()) = 1`. `s7 == s3` is an owned proposition, not `False`: both restrict to `i -> -i` on `QQ(i)`, and they differ on `QQ(zeta_5)`.

  - **Finite fields keep their route.** `AbsoluteGaloisGroup(GF(5))` lies in `AbsoluteGaloisGroupsOfFiniteFields()`, so its `chi_3` is built through the finite-field stage and its value at the `5`-Frobenius is the residue of `5` mod `3`, which is `2`. A base field that is neither finite nor a number field reaches the named construction assertion.

## M4 — Required mathematical expansion

These remain required constructions with their original generality, maps, specimens and unresolved engine decisions.
Their roots wait for the accepted frozen API. Split a genuine prerequisite needed earlier into the consuming milestone, retaining the rest here.

<a id="indefinite-port-primitives"></a>

- [x] **`finite-wide-mor-cardinality`**. **Needs:** none.
  **Owner:** restricted fixed Mor over a wide subcategory.
  **Defect:** the concrete injection-wide-subcategory test on `Sets.Δ[1]` asks `wide.Mor(X,X).cardinality()` and fails because `FixedWideMorCategory` does not supply a cardinality.
  Delegating to `object_set().cardinality()` is invalid: the generic underlying Mor object does not enumerate its morphisms (`Parent.__getitem__` recurses when the predicate subset attempts iteration).
  **Acceptance:** the selected injection endomorphism Mor has exactly the identity and the swap, cardinality 2; the underlying endomorphism Mor has cardinality 4; a collapse is excluded; the selected Mor's identity and swap compose correctly.
  Compute through the appropriate finite-map owner, not generic iteration or a cardinality assertion for infinite Homs.

- [x] **`subobject-realization-method-precedence`**. **Needs:** separation of the received object's private computation from its category method providers in `Objects.ParentMethods._with_structure` and `_realization_with_caller_engine`. **Owner and delta:** For `X=Sets.Δ[2]`, `A=X.power_set()((X(0),))`, `B=X.power_set()((X(1),))`, `A.intersection(B)` dispatches to `FiniteOrderedSets.ParentMethods.intersection` instead of `SetSubobjectCategory.ParentMethods.intersection` and raises on the enumerability guard, although the underlying domain is enumerated and `A` is a finite subobject.
  The reconstructed object places the received `FiniteOrderedSets` implementation ahead of its new subobject methods.
  Repair common category/provider precedence, retaining the finite ordered domain's computation and the selected inclusion; do not copy intersection methods or weaken the guard.
  **Acceptance:** union, intersection, difference, and complement of represented subsets of `Δ[2]` have the correct members, ambient inclusion and finite placement; an ordinary finite ordered set retains its own operations.
  This prerequisite does not block independent category-constructions placement repairs.

- [x] **`category-graph-expression-edges-audit`**. **Needs:** none.
  **Owner and delta:** inspect the 17 expression-derived supercategory declarations reported by `just category-graph audit` (2026-10-09), including `*inherited` for embedding Mor categories, `gluing` and `super().super_categories()` for `FiniteAtlasModuleSheafMor`, `multiplicative_owner` for `MatrixEndomorphismSpaces`, `ordinary` for `GroupModuleMor` and `ModulesOverGroupAlgebra`, the `ordinary.Free()`/`ordinary.FinitelyPresented()` declared-base refinements, source-dependent slice/coslice and covering categories, and toric constructions.
  Determine each actual result category from the source and check mathematical ownership before changing declarations.
  The `DistinguishedAffineCovers` same-name flag is separately a *candidate false positive*: its parameterized fibre `DistinguishedAffineCovers(X)` declares inclusion in the unparameterized catalogue `DistinguishedAffineCovers()`, not restriction of scalars.
  Verify the inclusion on concrete represented coverings before classifying it as an error.
  **Acceptance:** explicit per-edge dispositions, actual counterexample and owner-level correction for any false mathematical placement; no wholesale removal of dynamic edges to silence the graph audit.
  **Projective-point blowup result edge verified (2026-10-09):** The product-projective chart overlap formerly compared two native `FormalCompositeMap` objects by Sage structural equality, yielding `False` although they were presented by the same projective coordinate restrictions.
  `_StandardMultiprojectiveChartEmbedding.__mul__` now composes through the existing `_ProjectiveCoordinateMorphism` owner, pulling homogeneous sections back along the source arrow.
  Targeted Sage constructs the standard four-chart atlas of `P^1 x P^1` and constructs `ProjectivePointBlowups(QQ).an_object()`; the latter belongs to both `ProjectivePointBlowups(QQ)` and `ProjectiveSurfaces(QQ)`, and the blowdown has the exact constructed source and original plane as endpoints.
  Executable specimens are recorded at the chart and blowup owners.
  This closes the previously outstanding positive category-result example; other coefficient regimes retain their exact hypotheses.
  **Inspected dispositions (2026-10-09):** `DistinguishedAffineCovers(X) -> DistinguishedAffineCovers()` expresses inclusion of the fibre over `X` in the unparameterized catalogue, not a restriction-of-scalars functor.
  `FiniteAtlasModuleSheafMor` formerly declared an invalid supercategory whose endpoints were descent data rather than sheaves; that declaration has been removed, with `descent_morphism()` now specifying the arrow comparison.
  The remaining work concerns the comparison of identities and compositions, not restoration of that inclusion.
  `MatrixEndomorphismSpaces` selects the additive-endomorphism algebra for commutative coefficients and an underlying ring for noncommutative coefficients; the `multiplicative_owner` expression reflects a genuine coefficient hypothesis.
  The `ordinary` expression of `ModulesOverGroupAlgebra` records the generic `R[G]`-module category and does not itself mean restriction along a different scalar ring.
  Cover-fibre object membership was checked after repairing the separately recorded MRO defect.
  **Noncommutative endomorphism result placement (2026-10-09):** Over `R=M_2(ZZ)`, the rank-one framed endomorphism object was in `MatrixSpaces(R)` but not `MatrixEndomorphismSpaces(R)`. Its generic Mor constructor now declares the latter when the endpoints are identical finite framed-free `R`-modules.
  Focused Sage verifies both placements, exact endpoints and coefficient ring, and membership in the ring category.
  This is an actual correction to the `multiplicative_owner` result-category route, not merely a parser disposition.
  The selected group-algebra action comparison is separately owned.
  **Group-module ordinary Mor edge checked (2026-10-09):** For the left regular module `A` of `ZZ[C_2]`, the selected equivariant `A.Mor(A)` and its ordinary linear Mor supercategory both retain `A` as source and target by identity, and the equivariant identity satisfies `id * id = id`. The owner docstring records the focused Sage specimen.
  This checks the `ordinary` expression's endpoints and selected identity composition, without identifying arbitrary ordinary maps with equivariant maps.
  **Remaining Mor and scalar-base expression results checked (2026-10-09):** The category-of-categories functor Mor has `Cat` endpoint objects representing the exact two copies of `Sets()` and selects its actual functor category; `FiberedFormedModuleMor(U,U_QQ,ZZ -> QQ)` retains exact form-module endpoints and the varying-ring module Mor.
  The generic `Modules(ZZ[C_2])` category is the exact supercategory of the specialized group-action category, and its left regular module lies in both without forgetting its scalar algebra.
  All comparisons passed focused Sage execution and are documented at their mathematical owners; the rank-one framing transport of the regular module remains separately open.
  **Further source-level dispositions (2026-10-09):** `CoveringFamilies.presentation_category()` is the explicit category whose objects are the chosen cover presentations; `DirectSumObjects.base_category()` remembers its underlying direct-sum object, and `GObjects.underlying_category()` remembers the category whose objects carry the selected action.
  For `GObjects` the owner also implements `_mor_endpoints_in_supercategory` using its forgetful functor, so the declared edge does not claim the equivariant arrow is literally an arrow of the underlying category.
  `SliceCategory` and `CosliceCategory` explicitly state that the arrow-category inclusion is a functor rather than their supercategory declaration; their `base_category()` expression places the object with a selected arrow over the object's underlying category.
  These are data/forgetful comparisons, not evidence that a structure is preserved by every morphism after forgetting it.
  Retain the morphism comparisons as distinct proof obligations.
  **Additional focused category checks (2026-10-09):** `DirectSumObjects(Modules(ZZ)).super_categories()[0] is Modules(ZZ)` and `GObjects(Groups.C(2),Sets()).super_categories()[0] is Sets()` both pass targeted Sage execution.
  These certify the object-level declared base/underlying category identities; they do not certify the direct-sum universal morphisms or the forgetful action on arrows.
  **Result-and-arrow refinements (2026-10-09):** `DirectSumObjects(Modules(ZZ)).an_object()` belongs to both its selected direct-sum category and `Modules(ZZ)`; its two indexed injections and projections have the exact direct-sum endpoints.
  For the two-point `C_2`-set, `GObjects(C_2,Sets()).on_set()` belongs to both selected and underlying set categories, and `_mor_endpoints_in_supercategory` retains the precise forgetful object rather than asserting it is literally the original two-point set.
  The Slice and Coslice category owners now have executed nonidentity squares whose respective fixed edges are identities and whose composites are verified.
  All are owner-level executable specimens; arbitrary action-map naturality remains an independent comparison obligation.
  **Focused endpoint checks (2026-10-09):** on `X=Sets.Δ[0]`, both `SliceCategory(Sets(),X)` and `CosliceCategory(Sets(),X)` return exactly `Sets()` as their selected supercategory and retain `X` by identity as the fixed object.
  This verifies the object-level `self.base_category()` edges; it does not verify commuting-square Mor composition, which remains its own proof obligation.
  **Remaining expression-edge source dispositions (2026-10-09):** `CategoryFunctorMor.functor_category()` is the exact functor/natural-transformation Mor category; `FiberedFormedModuleMor.module_mor()` retains the varying-ring semilinear module arrow underlying the form-preserving morphism; `GradedAlgebras._graded_modules` is the graded module structure in addition to its algebra supercategory; `FixedWideMorCategory` selects an existing Mor of the fixed underlying category and explicitly declines to inherit all its morphisms, because the wide subcategory's predicate changes arrows.
  `ProjectivePointBlowups`, `ToricFixedPointBlowups`, and `ToricSchemes` use local `categories` lists for genuine coefficient-dependent branches (field, integral domain, normality), not for a uniform relation that can be asserted over every base ring.
  The inherited embedding-Mor entry needs owner-level type/Mor checks rather than being treated as an error merely because a graph parser cannot resolve `super()`. These source inspections do not discharge formal equivalence or runtime membership comparisons.
  **Inherited embedding-Mor disposition (2026-10-09):** `ModuleEmbeddingMor`, `FormEmbeddingMor`, and `LatticeEmbeddingMor` construct `inherited` by restricting to super-packets containing both endpoints, and preserve the base packet's ordinary Mor parent.
  This is an endpoint-dependent family of *monomorphism* categories, not a uniform named supercategory.
  Focused Sage on `L=U` verifies `L.Mono(L)` has exact endpoints and three supercategories; an executable owner specimen was added to `LatticeEmbeddingMor`. This closes the source-level interpretation of `*inherited`, but independent categorical equality/composition comparisons remain separate acceptance work.
  **Wide subcategory edge (2026-10-09):** The selected `super_categories()[0]` of the injective-map wide subcategory of `Sets()` is exactly `Sets()`; a two-point set remains an object, while a swap is admitted and a collapse is rejected by its fixed Mor.
  Focused Sage passed, and the defining category now carries the executable separating specimen.
  This confirms the object-level `self.base_category()` expression without incorrectly declaring the two Mor theories equal.
  **Graded algebra expression edge (2026-10-09):** `GradedAlgebras(ZZ)` declares exactly the associative unital algebra category and its selected graded-module category, both retained by identity in its supercategory list.
  Targeted Sage passed; the owner now carries the corresponding executable specimen.
  This is an object-level category statement, not an assertion that the two forgetful functors coincide.
  **Toric and blowup guards inspected (2026-10-09):** `ToricSchemes(R)` places fan-glued schemes in `Schemes(R).Separated().FiniteType()` unconditionally, adds `Varieties(R)` only for an integral-domain base, and adds `Schemes(R).Normal()` only after `_normal_placement(R)`; those are distinct hypotheses and are not unconditional normality over an arbitrary ring.
  `ToricFixedPointBlowups(R)` places its selected results in smooth toric schemes and blowups, with surface placement restricted to an integral-domain base; its constructor `_toric_fixed_point_blowup` explicitly requires a two-dimensional smooth fan and a maximal two-ray cone, and performs star subdivision by the sum of the primitive rays.
  `ProjectivePointBlowups(R)` adds `ProjectiveSurfaces(R)` only for a field base; its general object is the blowup of `P^2_R` along a section and its selected supercategories are blowups and smooth schemes.
  These conditional branches represent different mathematical hypotheses; they do not justify deleting a branch merely to turn an expression edge into a literal name.
  Remaining obligations are the actual result-category and map comparisons, not parser resolution.
  **Toric result-category specimens (2026-10-09):** `ToricSchemes(QQ).an_object()` and `ToricSchemes(ZZ).an_object()` lie in their toric and integral-variety categories.
  `ToricFixedPointBlowups(QQ).an_object()` lies in its fixed-point blowup, toric scheme, blowup, and surface categories; its blowdown has the exact constructed source and retained target.
  Focused Sage passed.
  The coefficient-dependent source guards have object-level positive specimens at their owners, without asserting the non-domain case.
  **Cover-catalogue check reconciled (2026-10-09):** The MRO repair recorded under `distinguished-affine-cover-catalogue-mro` and in `HANDOFF.md` supplies the previously missing concrete check: a distinguished cover produced by `DistinguishedAffineCovers().an_object()` lies in its exact `DistinguishedAffineCovers(X)` fibre, in the catalogue, and in `CoveringFamilies` on that fibre's retained site.
  The same-name graph warning is therefore not a counterexample to this fibre-to-catalogue inclusion.
  Its Mor-level comparison remains a distinct obligation.
  **Sheaf/descent Mor comparison checked (2026-10-09):** `FiniteAtlasModuleSheafMorphismMethods.descent_morphism()` constructs the selected arrow `datum(F) -> datum(G)` in the descent-data Mor category from the sheaf arrow's local maps; that Mor owner checks the overlap compatibility equations.
  The sheaf morphism now initializes with its actual sheaf Mor endpoints and validates its local maps in the descent Mor.
  On the standard two-chart atlas of `P^1_QQ`, targeted Sage checks its identity's distinct descent endpoints and verifies `(id_F * id_F).descent_morphism() == id_D * id_D` and `id_F * id_F == id_F`. Zero endomorphisms and zero arrows between `F` and `F tensor F` are checked under composition.
  Multiplication by two gives a further nonzero, nonidentity compatible sheaf endomorphism: both its identity composites and the equality `(2_F * 2_F).descent_morphism() = 2_D * 2_D` passed the focused Sage specimen.
  These checks cover the specified actual morphisms, not an assertion of arbitrary chartwise functoriality.
  **False Mor supercategory corrected (2026-10-09):** `FiniteAtlasModuleSheafMor(F,G).super_categories()` used to prepend `Mor(datum(F),datum(G))` to the genuine inherited sheaf Mor supercategories.
  Such an inclusion would require identical arrow endpoints, but `F,G` are sheaves while `datum(F),datum(G)` are descent presentations.
  The false edge is removed; the sheaf Mor inherits the generic Mor construction, and `descent_morphism()` is the explicit comparison of arrows across those different endpoints.
  The comparison's identity/composition compatibility remains to be established at its owner.
  **Sheaf Mor composition and equality corrected (2026-10-09):** The inherited `FiniteAtlasModuleGluingMorphismMethods.__mul__` attempts composition in `self.domain().category()` with descent-data assumptions, and its equality checks an unrelated gluing-arrow concrete class.
  The sheaf morphism methods now compose compatible chart maps in `QuasiCoherentSheaves(X).Mor(F,G)` with their actual sheaf endpoints.
  Both Mor owners now place chartwise equality at `_richcmp_`, the operation used by Sage morphism elements, rather than relying on Python `__eq__` of a compatibility shell.
  The identity and distinct zero/identity compositions above pass.
  **Module and algebra result-level expression checks (2026-10-09):** `GradedAlgebras(ZZ).an_object()` belongs to its graded-module and associative-unital-algebra supercategories; `SubobjectCategory(Modules(ZZ),ZZ)` recognizes the selected ideal `2ZZ` with its module placement and composable identity; `Lattices(ZZ)("U").Mono(L)` has inherited supercategories retaining both endpoints and its embedding identity.
  For the generic module axiom graph, `Free -> Projective` and `FinitelyPresented -> FinitelyGenerated` are literal same-ring category identities, and rank-one `ZZ` modules inhabit all four classes.
  All were checked on actual Sage objects and banked as executable owner specimens.
  The separate regular-action rank-one framing transport remains open.
  **Declared-base module axiom edges inspected (2026-10-09):** `FramedFreeModules(R).super_categories()` deliberately constructs `Modules(R).Free()` through the generic declaring `Modules` category, rather than dispatching through the specialized `ModulesOverGroupAlgebra` subclass for `R=K[G]`. Likewise, the selected-presentation module category constructs the generic `Modules(R).FinitelyPresented()`; the latter axiom's `extra_super_categories()` takes `FinitelyGenerated()` on `self.base_category()`, and the `Free` axiom takes `Projective()` on that same declaring category.
  All these relations retain the *same* scalar ring `R` and have the conventional free/projective and finite-presentation/finitely-generated hypotheses; none is restriction to the coefficient ring `K`. They are not false supercategory claims merely because the category-graph parser sees `ordinary.Free()` or `ordinary.FinitelyPresented()`. Their actual specialized group-algebra object placement remains separately open under `group-algebra-matrix-exemplar-placement`.

  **Final live audit (2026-10-09):** `just category-graph audit` reports 15 distinct expression labels, zero missing named supercategories and zero cycles; the sole same-name flag is the already verified `DistinguishedAffineCovers(X)` fibre-to-catalogue inclusion.
  Every expression label has an owner-level disposition above, including the finite ambient case of `SetSubobjectCategory`, the underlying module case of `SubobjectCategory`, and the inherited embedding-Mor cases.
  The identified false sheaf-Mor endpoint edge and noncommutative matrix result placement were repaired at their owners.
  Retain expression diagnostics: unresolved expressions are not themselves false declarations.

- [ ] **`nonaffine-structure-sheaf-coverage`**. **Needs:** a general Zariski structure presheaf on the site of schemes over a nonaffine base, with its restriction maps and descent datum.
  **Owner and delta:** `RingedSpaces.ParentMethods.structure_sheaf()` delegates unconditionally to `_structure_sheaf`, which chooses `distinguished_affine_coverage(X)` and the `_AffineStructurePresheaf` with coefficient ring `O(X)`. For `X=P^1_QQ` this attempts `AffineSchemes(QQ).SliceOver(X)` and fails because `X` is not affine.
  A global coefficient ring cannot replace the varying `O(U)` on affine charts of a nonaffine scheme.
  Present the structure sheaf as a sheaf of rings on the general Zariski site, together with the chartwise maps and a comparison to the existing affine specialization; do not merely weaken the affine-site membership guard.
  **Closure:** the structure sheaf on `P^1_QQ` constructs, its values on the two standard affine charts are their coordinate rings, and the two restrictions agree on their overlap; the affine `Spec(QQ[x])` route retains its existing object and restriction maps.

- [ ] **`sheaves-compute-sections-on-opens`**. **Needs:** none.
  **Violation:** a presheaf `(D, F)` on `X` is an object of `PresheafObjects(X)` = `∫_{D in Cat} [Open(X)^op, D]` whose defining datum is the functor `F: Open(X)^op -> D` (team-lead ruling, 2026-10-16: "never store an empty arrow"). The sheaves below are constructed on `_UnpresentedSectionsPresheaf` (`categories/schemes/ringed_spaces.py`), a functor that asserts on every open and every restriction, so the datum is absent.
  **Owner and delta:** each owner constructs `F` at once as a functor whose action on opens and restrictions calls its engine lazily on request, cached by `Functor`; sections over an open that is not a basis open or chart may assert with that reason, as `_AffineOpenStructurePresheaf` does.
  Owners: `QuasiCoherentSheaves.object` (`ringed_spaces.py`), the sheaf `M~` of a module `M` over `A = O(X)`, with `M~(X) = M`, `M~(D(f)) = M_f` and restrictions the localization maps; `_total_quotient_sheaf`, `_unit_sheaf`, `_regular_unit_sheaf` and `_cartier_divisor_quotient_sheaf` (`categories/divisors/cartier_divisor_groups.py`), the sheaves `K`, `K^*`, `O^*` and `K^*/O^*`; `_FiniteAtlasInverseImageModuleSheaves.object` (`categories/schemes/gluing.py`), the inverse-image module sheaf `f^{-1}F`, and the sheaves that `_ModuleGluingCechPresheaf`, `_FiniteAtlasModuleCechPresheaf` and `_AlgebraGluingCechPresheaf` glue on the opens of a finite atlas.
  Then `_UnpresentedSectionsPresheaf` and `_unpresented_sheaf_placement` are removed.
  **Closure:** on `X = Spec(QQ[x])`, `QuasiCoherentSheaves(X).associated_sheaf(M)` for `M = QQ[x]^1` answers `M~(X) = M` and `M~(D(x)) = M_x` with the localization as restriction; `O^*(X)` is the unit group of `QQ[x]`; on `P^1_QQ` the inverse image of a chart module sheaf answers its sections on a chart.

- [ ] **`geometry-stub-operations-compute`**. **Needs:** `sheaves-compute-sections-on-opens`. **Violation:** each operation below is placed at its owner with its definition and source in the docstring, and its body asserts `not implemented`; the owner directive of 2026-10-16 asked for the categories, placements and functorial wiring first.
  **Owner and delta:** each operation computes its definition.
  `RiemannianManifolds.riemannian_metric` (`categories/manifolds.py`), the positive definite section `g` of `Sym^2 T^*M`; `HyperbolicSpaces.riemannian_metric` (`categories/hyperbolic_geometry.py`), `-b` restricted to `x^perp` on the hyperboloid; `Orbifolds.orbifold_atlas`, `RiemannianOrbifolds.riemannian_metric` and `ComplexOrbifolds.structure_sheaf` (`categories/orbifolds.py`), on `Gamma\M` the charts `(U~, Gamma_p, q)`, the metric of `M` and `V |-> O_M(q^{-1}V)^Gamma`; `TopologicalSpaceCoslices.homotopy_groups_functor`, `homotopy_groups` and `rational_homotopy_lie_algebra` (`categories/pointed_topological_spaces.py`), `pi_*: */Top -> [Disc(ZZ_{>=1}), Groups]` and `pi_{*+1}(B, b) tensor QQ` under the Whitehead product (Hatcher §4.1; Felix-Halperin-Thomas §21); `PolarizedVarieties.polarization_class` (`categories/schemes/polarized_varieties.py`), `c_1(L)` in `H^2(X(CC); ZZ)`; the action on morphisms of `VectorBundlesWithConnection` (`categories/modules/connections.py`). `HesseBertiniFamily` (`categories/schemes/bertini_families.py`) is a free function that constructs an object (`AGENTS.md` §3); it becomes a catalogue specimen of its category.
  The orbit relation of an infinite discrete `Gamma` on `HH^n` is decided through a Vinberg fundamental domain, and a product `g1 * g2` in `Gamma` keeps its word in the chosen group generators.
  **Closure:** on `HH^2` the metric at `(0, 0, 1)` is the restriction of `diag(1, 1, -1)` negated to `x^perp`; on `SL_2(ZZ)\HH` the chart at `i` has group of order 2 and the chart at `exp(2 pi i/3)` order 3 (in `PSL_2(ZZ)`); `pi_1(S^1, s) = ZZ`, `pi_2(S^2, s) = ZZ`, and the rational homotopy Lie algebra of `S^2` has rank one in degrees 1 and 2 with `[a, a] = 2b` up to sign; `c_1(O(1))` generates `H^2(P^2(CC); ZZ) = ZZ`.

- [ ] **`exact-complex-numbers`**. **Needs:** none.
  **Violation:** the owner request of 2026-10-16 names varieties over `k = CC` with exact arithmetic; the session `CC` is Sage's 53-bit `ComplexField`, a floating-point approximation, so `Varieties(CC)` is placed over a ring that is not the field `CC`. `QQbar` constructs exactly.
  **Owner and delta:** the field `CC` is presented as an object of the owned fields with exact equality decided where it is decidable (on `QQbar`, and on the field generated by given exact elements) and stated as a proposition elsewhere; numerical complex fields are approximations of it, reached by a named map, never the field itself.
  **Closure:** `Varieties(CC)` holds the Fermat quartic over `CC`; `CC(QQbar(2).sqrt())^2 == 2` is `True`; `I^2 == -1` is `True` in `CC`.

- [x] **`distinguished-affine-cover-catalogue-mro`**. **Needs:** none.
  **Owner and delta:** constructing `DistinguishedAffineCovers().an_object()` currently fails during owned object realization because the category graph merges `Cat.ParentMethods` and `Objects.ParentMethods` in an inconsistent MRO. The unparameterized catalogue itself constructs and its `super_categories()` returns `Objects()`. Determine which mathematical owner supplies the covering-object parent methods and repair only the conflicting declaration or implementation-class inheritance.
  **Acceptance:** a represented distinguished cover in the fibre of an affine scheme is recognized in both `DistinguishedAffineCovers(X)` and `DistinguishedAffineCovers()`, with the expected covering-family inclusion and no MRO conflict.
  This is not evidence that the same-name fibre-to-catalogue edge is restriction of scalars.

- [x] **`indefinite-port-primitives`**. **Needs:** `finite-index-subgroup-generators`, `images-of-subgroups-and-predicate-subsets` for the integrated group consumers.
  Formal comparisons in the [complete abstraction audit](docs/issue-401-abstraction-audit.md#unresolved-formal-and-contract-work) run beside computational source work.
  **Closed (2026-10-09):** every operation of the twenty audit rows is presented at its mathematical owner, and each is accepted by true assertions about the mathematics retained at that owner (the `U+<2>` lift kernel, the `diag(2,1/2)` overlattice obstruction, signed and null witnesses, the two-plane splitting of `2U + E8(-1)`, the finite-index and image specimens, and the rest recorded in the audit).
  Research's acceptance never depends on a consumer: how `sage-indefinite-port` calls these operations is that repository's concern.
  Formal comparisons stay at `lean-categories`. **Owner and delta:** present every operation in the body and comments of [research #401](https://github.com/dzackgarza/research/issues/401) where its mathematical definition places it (`OWN-01`, `CAT-05`). The audit covers witness loci, order ideals and image fibres, integral quadratic loci and orthogonal splittings, affine inverse images and linear-map fibres, orbit-generated modules, partial-isometry extension, integral descent and denominator ideals, similarity embeddings, change of value, lift torsors, norm-fibre orbit quotients and binary reduction cycles, signed loci, affine shells and spheres, affine-line points, divisibility sublattices, and the private-access replacements.
  It also specifies the required disposition of code already added.
  Trace each operation's defining objects, hypotheses, and maps to their formal owners; request missing mathematics from `lean-categories` beside the computational work.
  Derive contract corrections from the definitions, hypotheses, and comparison theorems, and record the resulting interface changes through port #33. The recorded amendments determine the shell/sphere contract and the similarity denominator factor; row 20 identifies the ideal-dual inverse-image composite for divisibility sublattices.
  **Source repairs:** the audit's disposition table records the implemented construction routes, including affine-line images, ideal-dual pullbacks, denominator ideals and similarity embeddings, radical-compatible Witt extension, bounded orbit spans, finite-rank integral partners, and integral lift selection.
  Targeted execution has verified the `U+<2>` integral lift parameter/inverse/full-kernel specimens, the invariant-overlattice obstruction on U, signed and primitive-null witnesses, nonzero affine-line and integral matrix-fibre torsor actions, similarity scale/multiplier/index, finite orthogonal-subgroup membership on the `U(2)` discriminant form, and a rank-two reduction period.
  Other separating specimens, all formal comparisons, full frozen-contract reconciliation, remaining group-consumer integration, and independent acceptance stay open.
  The issue-401 targeted runtime checks are authorized by HANDOFF.md; they do not substitute for the broader DEV-58 phase.
  **Closure:** each operation is placed at its mathematical owner and accepted by true assertions about pure mathematics at that owner.
  No consumer, port or migration is part of acceptance.
  **2026-10-09 closure progress:** the three group-dependency closure cases pass in `tests/groups/test_finite_index_closure_401.sage`, and the scrambled `2U + E8(-1)` two-plane splitting passes its inverse-on-generators check.

- [ ] **`modular-form-spaces-with-character`**. **Needs:** none.
  **Owner and delta:** for `N >= 1`, a Dirichlet character `chi` modulo `N` and a weight `k` in `(1/2)ZZ` (with `4 | N` when `k` is not an integer), the preamble presents `M_k(Gamma_0(N), chi)` and `S_k(Gamma_0(N), chi)`. Each is the subset of `ComplexManifolds().Mor(H, C)` cut out by the weight-`k` slash action of `Gamma_0(N)` with character `chi` and the cusp conditions; `Gamma_0(N)` is cut out of `SL_2(ZZ)` by its membership predicate.
  Each is also a subobject of that hom in topological `C`-modules, with its inclusion, finite-dimensional with a rational structure, with a basis whose elements answer `q`-expansions, and with its Eisenstein and cuspidal subspaces `E_k` and `S_k` as subobjects of `M_k`. `COMPLAINTS.md`, *Spaces of modular forms with a character are not presented*, holds the `lean-categories` request, which runs beside this node.
  This is the part of `modular-forms-and-hecke-algebras` that needs no generators of a finite-index subgroup: membership in `Gamma_0(N)` cuts out the space, and Sage computes the bases privately.
  **Cited violation:** `AGENTS.md`, *Object and category are not exclusive*, states `M_k(Gamma, chi)` as a subcategory of the hom out of `H`; the preamble presents no such space.
  **Specimen:** `S_{3/2}(Gamma_0(64), chi_{-4})`, which holds the cuspidal component `2q - 6q^9 + O(q^13)` of `x^2 + y^2 + 16 z^2`. **Rules searched:** `ENG-06`, which a private call to Sage's modular-form bases does not engage.
  **Closure specimens:** `dim M_2(Gamma_0(11)) = 2` and `dim S_2(Gamma_0(11)) = 1`, with the newform `q - 2q^2 - q^3 + 2q^4 + ...`; `S_2(Gamma_0(4), chi_{-4})` has dimension 0.

- [ ] **`theta-cusp-form-coordinates`**. **Needs:** `modular-form-spaces-with-character`. **Owner and delta:** for a positive definite integral lattice `L` of rank `n`, level `N` and quadratic character `chi`, `Lattices(ZZ)` answers `theta_L` as an element of `M_{n/2}(Gamma_0(N), chi)`, and the cuspidal component `theta_L - theta_gen(L)` (`theta_series_cuspidal_component`) as an element of `S_{n/2}(Gamma_0(N), chi)`, with its coordinates in a basis of that space (newforms and their lifts in integral weight; `half_integral_weight_modform_basis` in half-integral weight, privately).
  The lattice-db field `definite.cusp_form_coordinates` is requested through `sage_genus.SERIES`, and `genus.applies` stops excluding it.
  **Cited violation:** [`lattice-database/AGENTS.md`](https://github.com/dzackgarza/lattice-database/blob/main/AGENTS.md), *The database stores every computation*: "When a result has no place in the schema, the schema gains one".
  The published pipelines that decide representation by quaternary forms compute these coordinates for each form: Rouse, 451-Theorem, `prep6.txt` at https://users.wfu.edu/rouseja/451/; Hanke, QFLib `Representability`, https://github.com/jonhanke/qflib.
  **Specimen:** `x^2 + y^2 + 16 z^2`, whose cuspidal component through `q^12` is `2q - 6q^9`, and whose space has no preamble presentation.
  **Rules searched:** `ENG-06`, which the change of basis does not engage.
  `COMPLAINTS.md`, *Spaces of modular forms with a character are not presented*, holds the `lean-categories` request, which runs beside this node.
  **Closure specimens:** for the sum of four squares the coordinates are zero; for `x^2 + y^2 + 16 z^2` they are nonzero and reproduce the cuspidal component through `q^12`.

- [ ] **`definite-representation-exceptions`**. **Needs:** `theta-cusp-form-coordinates`. **Owner and delta:** for a positive definite integral lattice `L` of rank at least 4, `Lattices(ZZ)` computes the exceptions of `L`: the values that the genus represents and `L` does not.
  The procedure is the analytic method of Bhargava–Hanke and Rouse: the cusp constant `C_L` of the cuspidal component of `theta_L`, a lower bound on `a_E(m)` from the local densities and the anisotropic primes, and the resulting bound above which every value that the genus represents is represented (the `F4` bound of the 451-Theorem), followed by a search below it.
  Each of `C_L`, the Eisenstein lower bound, the exception bound and the set of exceptions is a lattice-db field.
  `L.is_regular()` returns `True` exactly when the set of exceptions is empty; this is its route to `True` when the genus has more than one class.
  In rank 4 the exceptions divisible by high powers of an anisotropic prime are handled by the split local cover of the published method; the theorem statements and their hypotheses are read from Bhargava–Hanke and Rouse, never recalled.
  **Cited violation:** [`lattice-database/AGENTS.md`](https://github.com/dzackgarza/lattice-database/blob/main/AGENTS.md), *Certification certifies values; a procedure need not terminate*, computes `definite.regular` by a search that produces `False` and never `True` when the genus has more than one class, while the published method produces `True`. **Specimen:** a quaternary form of `method4.out` at https://users.wfu.edu/rouseja/451/, with the cusp constant and `F4` bound of its log.
  **Rules searched:** `ENG-06`, which governs owning or adapting this algorithm.
  **Owner ruling under `ENG-06` (2026-10-09):** the method is ported into a private adapter over the preamble's modular-form spaces and local densities, each step cited to Rouse or Bhargava–Hanke; QFLib (Hanke, C++ with GMP and PARI) and Rouse's Magma and C files are reference implementations, not backends.
  **Closure specimens:** that form's `F4` bound and exceptions agree with Rouse's log; the sum of four squares has no exceptions and `is_regular()` returns `True`.

- [ ] **`higher-rank-integral-lattice-representation`**. **Needs:** none.
  **Owner and delta:** two branches of `Lattices(ZZ)` for an indefinite integral lattice `L` of rank at least 3 and an integer `n != 0`. First, `L.representation_vector(n)` returns an integral `x` in `L` with `b(x, x) = n` whenever `L.represents(n)` is `True`; it now asserts.
  Rank at least four constructs it by the strong-approximation/Kneser route from the local data that `represents` already reads (`Genus.local_representations`). Rank three constructs it in the positive cases of the spinor-exception theory.
  A search inside a bound that a cited theorem proves is admissible; an unbounded search is not.
  Second, `L.represents(n)` in rank 3, when the genus of `L` has more than one spinor genus and every `L tensor ZZ_p` represents `n`, decides whether `n` lies in one of the finitely many spinor-exceptional square classes (Schulze-Pillot; Earnest--Hsia) and returns `True` or `False`; it now returns the proposition `represents(L, n)`. Do not use `QuadraticForm.solve`, which solves over `QQ`, as an integral witness.
  **Sources:** O'Meara 104:3--104:5 and Kneser--Scharlau (24.1), (25.2) give strong approximation as existence only.
  Cassels Ch. 9, Lemma 6.1, reduces a witness to an integral isometry between indefinite forms, which no installed engine constructs.
  Grunewald--Segal 2004 (J. reine angew.
  Math.
  569), Thm.
  0.1 and §2, Step 3, Case 2, decide representability in every rank from a finite set of orbit representatives, and so also decide the rank-3 spinor exceptions.
  That set is constructed in §5 of Grunewald--Segal, "How to solve a quadratic equation in integers" (1981), which is not in the Zotero library (searched 2026-10-09). Schulze-Pillot, Earnest--Hsia and a bound on a smallest integral solution of `b(x, x) = n` are not in the library either.
  Each step is read from its source once that source is added, never recalled.
  **Owner ruling under `ENG-06` (2026-10-09):** the preamble owns the Kneser/strong-approximation and ternary spinor-exception algorithms, with each step cited to its source and a private engine boundary; no maintained Sage, PARI, Hecke or OSCAR route gives an exact integral witness in rank at least three.
  Rational solvability, local solvability alone and an unbounded witness search are not substitutes.
  **Closure specimens:** `U + A_1 + A_1`, the form `2xy + 2z^2 + 2w^2`, returns an integral witness of `2`; `<1> + <1> + <-1> + <-1>` returns one of `5`; `U + <1>`, the form `2xy + z^2`, returns one of `3`; and a ternary genus with more than one spinor genus, taken from the cited sources, separates a spinor-exceptional value from a represented one.

- [ ] **`orthogonal-groups-of-direct-sums`**. **Needs:** none.
  **Owner and delta:** `Lattices(ZZ).orthogonal_group` (`categories/lattices.py`) gains an assembly route for a definite integral `L`: from the indecomposable orthogonal decomposition `L = ⊕_i M_i^{⊕k_i}` (`indecomposable_summands`), it constructs the internal direct product `∏_i (O(M_i)^{k_i} ⋊ S_{k_i})` over the pairwise non-isometric indecomposables — the wreath product of the summands' orthogonal groups with the summand permutations — with the factors' inclusions into the constructed group, generators the summand groups' generators with the block transpositions, and `cardinality()` answering the constructed group's cardinality.
  The route's decomposition is the canonical splitting of Eichler's decomposition theorem, stated and proved as (6.4) in Milnor–Husemoller, *Symmetric Bilinear Forms*, attributed there to Eichler, *Quadratische Formen und orthogonale Gruppen*, Springer, Berlin, 1952, and invoked by Nikulin as Eichler's theorem with the citation O'Meara, *Introduction to Quadratic Forms*, 1963; the transcribed statements and proof are in `references/literature/lattice-research/milnor1973symmetric.md` and `nikulin1979integral.md`. The component accounting of Conway–Sloane, Chap.
  4 (all automorphisms of a component-glued lattice permute the components; `g(L) = g_0 g_1 g_2`), transcribed in `references/literature/lattice-research/conway1999sphere.md`, is a further lead for the worker; what rests on what is decided from the opened sources, not here.
  The formalization of these statements is requested in `lean-categories` (`lean-categories/COMPLAINTS.md`, *Orthogonal groups of orthogonal direct sums need their structure theorem*, scheduled as row `orthogonal-group-direct-sum-structure`); the request runs beside this node per AGENTS.md, a missing formalization never parking a computation.
  Correctness assertions live in `lean-cas-dsl` against cited or proved expectations; internal agreement between the assembly and enumeration routes is an engineering diagnostic and never acceptance evidence.
  **Admission:** owner instruction (2026-10-10): schedule the theorem-backed assembly computation in the preamble, for the lattice-database cards for orthogonal sums of `I_{n,0}` and rank-`8k` even unimodular summands, rank up to 32, which certify `definite.automorphism_group_order` through `L.orthogonal_group()` — whose body today delegates to `L.Aut()` (`categories/lattices.py`); whether that route already assembles over direct sums is uninspected and is checked when the node is taken.
  [`lattice-database/AGENTS.md`](https://github.com/dzackgarza/lattice-database/blob/main/AGENTS.md), *A certified computation never runs again*, states the standing consequence: a computation that outlives a certification job is logged in `exceeded.yaml` and never requested again, so such a card stays uncertified until the entry is deleted by hand after a faster implementation lands.
  **Specimen:** `E_8^{⊕4}`, among the cards the instruction names.
  **Rules searched:** `ENG-06`; its disposition — owned computation or delegated backend — is decided when the node is taken, and no cost claim is attached to the current route, whose cost is unmeasured.
  **Closure specimens:** every expected value is transcribed by the worker who takes this node, from an opened source with its locator, and none is authored here; agreement between the assembly and enumeration routes is an engineering diagnostic, never acceptance evidence.
  Cited lead: `Z^n`'s automorphism group is stated as all coordinate permutations and sign changes, of order `2^n n!`, in Conway–Sloane, Chap.
  4, §5 (transcribed in `references/literature/lattice-research/conway1999sphere.md`); the assembled route returns that order on `<1>^{⊕4}`, and the worker fixes every further instance from the opened sources.
  Cited: `Γ_{4m}` is indecomposable for `m ≥ 2` (Milnor–Husemoller (6.5), transcribed), so the route returns a single summand on `Γ_{16}` and not a finer decomposition.
  The assembled order on the Niemeier lattice `E_8^{⊕3}` is checked against the `|Aut|` accounting of Conway–Sloane, Chap.
  16, Table 16.1, row `E_8^3`, whose caption gives `|Aut(Λ)| = g_0 g_1 g_2` and the `E_8` component Weyl order `2^14 3^5 5^2 7`; the table image is absent from the extraction, so the row's values are transcribed from the opened book by the worker, including how that accounting treats the central `-1`. Separating: under a basis of `<1>^{⊕4}` whose Gram tensor is not block-diagonal, the route returns the same decomposition as under the diagonal basis, with the expected summands fixed by the worker from the opened sources; connectivity of the given basis's Gram matrix is the nearby invalid substitute.

- [ ] **`lattice-reflection-groups`**. **Needs:** `higher-signature-reflection-group-search`, `hyperbolic-restricted-norm-reflection-groups`. **Owner and delta:** every lattice `L` owns *the* reflection group `W(L) = <s_v : v in L_K, s_v in O(L)>` and `W_S(L) = <s_v in W(L) : v^2 in S>` for `S <= ZZ`, as `L.reflection_group(S)`. Its default `S` is the finite set `{n : n | 2 e(A_L)}` of admissible norms, so the call with no argument is `W(L)`. It is a subgroup of `O(L)`. When `L` is definite (finite root system) or hyperbolic (`W(L) cap O^+(L)`, the reflections in vectors of negative norm), it is also an object of a category of Coxeter groups, carrying the Coxeter system of a chamber: simple roots and Coxeter matrix, of possibly infinite rank.
  The hyperbolic Vinberg route (`categories/hyperbolic_lattices.py`, `reflection_group`) becomes the hyperbolic specialization of this construction.
  A search that did not complete yields a stated subgroup of `W(L)`. The second name `weyl_group` is removed and its callers are moved.
  The theory, still to be checked against its sources, is in `docs/theory/lattice-reflection-groups.md`. **Closure specimens:** `W(E_8)` is the finite Coxeter group of type `E_8` (order 696729600). For an even 2-elementary lattice, `W(L) = W_{-2,-4}(L)`. `U + <-6>` has a reflection in a norm `-6` vector, so `W(L) != W_{-2,-4}(L)`. `II_{1,9}` has Coxeter diagram `E_10`.

- [ ] **`higher-signature-reflection-group-search`**. **Needs:** `higher-signature-reflection-engine-ruling`. **Owner and delta:** construct `W(L)` for indefinite integral lattices with both inertia indices at least two.
  The defining group is generated by all integral reflections, and the admissible primitive root norms are still bounded by divisors of twice the discriminant exponent, but unlike the definite case the set of roots of one admissible norm need not be finite and unlike signature `(1,n)` there is no Vinberg chamber search.
  Research a maintained exact arithmetic-group/reflection-subgroup algorithm before adding local enumeration.
  A finite or interrupted search may return only the subgroup generated by the reflections it actually found, with that incompleteness stated in the returned construction; it must not be named `W(L)` without a completeness certificate.

- [ ] **`higher-signature-reflection-engine-ruling`**. **Needs:** `terminal-session`. **Owner decision required by `ENG-06`:** Sage/OSCAR/Hecke and current project backends expose orthogonal groups, individual reflections and the hyperbolic Vinberg case, but no exact construction of the subgroup generated by all integral reflections of a lattice with both inertia indices at least two.
  Magma's documented reflection-group facilities start from a supplied reflection representation/root datum or supplied roots; they do not construct this arithmetic reflection subgroup from an arbitrary integral lattice.
  Decide whether the project deliberately owns the missing arithmetic search/certification algorithm, or designate and authorize a maintained exact backend that supplies it.
  A bounded vector search without a completeness theorem is not `W(L)`.

- [ ] **`hyperbolic-restricted-norm-reflection-groups`**. **Needs:** `hyperbolic-restricted-reflection-engine-ruling`. **Owner and delta:** construct `W_S(L)` for hyperbolic lattices and a proper selected norm set `S`. Vinberg's simple roots generate the full reflection group `W(L)`, but merely discarding simple roots whose norms are not in `S` need not generate the subgroup generated by *all* reflections with norms in `S`; conjugation by reflections of other norms can produce further `S`-roots.
  Research the correct chamber/orbit construction or a maintained implementation.
  The full-group call with the default admissible norm set continues to use the existing Vinberg wall enumeration.

- [ ] **`hyperbolic-restricted-reflection-engine-ruling`**. **Needs:** `terminal-session`. **Owner decision required by `ENG-06`:** no maintained exact operation was found that takes a hyperbolic integral lattice and a norm predicate and returns the reflection subgroup generated by every root satisfying it.
  Coxeter-system packages can form a reflection subgroup from a supplied finite family of roots, but that does not solve the infinite root-family construction here.
  Decide whether to own the required reflection-subgroup/chamber algorithm or authorize a maintained exact backend that computes this norm-defined subgroup with a completeness certificate.

- [ ] **`ring-modules-over-two-bases`**. **Needs:** `terminal-session`. **Owner decision required:** a ring `A` over `R` is placed in `Modules(R)` only, so `A` is not an object of `Modules(A)` and `Der_R(A, A)` takes its values in the regular module `A^1 = F_A({0})` (`ring_foundation.py`, `regular_module`). Ruling (a) is in force: the values land in `A` through `regular_module_isomorphism`, `r e_0 |-> r`, and `regular_module()` stays.
  Rule between (a) and options (b) and (c) of COMPLAINTS.md, *A ring is a module over its base only, never over itself*, then make the derivation, Kahler-differential and Cartan-calculus owners (`algebras/derivations.py`, `algebras/kahler_differentials.py`, `algebras/cartan_calculus.py`) follow the ruling.
  **Closure specimen:** for `A = QQ[x]` and `D = d/dx`, `D(x) == A.one()`, and `D(x)` prints `1`.

- [ ] **`pontryagin-duality`**. **Needs:** `terminal-session`. **Owner and delta:** construct the character group `G^ = Hom_cont(G, RR/ZZ)` with pointwise addition and the compact-open topology at the shared topological-group owner.
  Retain evaluation and the contravariant map `f^: H^ -> G^`, `chi -> chi compose f`, for every continuous homomorphism `f: G -> H`. State the general character construction separately from Pontryagin duality: the latter is a contravariant equivalence on locally compact Hausdorff abelian groups, with the natural topological isomorphism `G -> G^^`. Trace topologies, continuous maps, compact-open mapping spaces, the circle quotient, topological group operations and evaluation through their defining constructions in `lean-categories`; request missing foundations there before presenting a realization.
  An arbitrary nonabelian group does not satisfy this duality theorem.
  **Discrete torsion specialization:** for discrete torsion abelian `G`, every character has image in the torsion subgroup `QQ/ZZ` of `RR/ZZ`, giving `G^ = Hom(G, QQ/ZZ)` as groups.
  Retain the topology transported from the compact-open character group; the dual is compact, not generally discrete or torsion.
  For finite abelian groups this is the finite character dual.
  The rational-valued character construction and its evaluation and pullback maps specialize the general construction, rather than defining a second duality API. **Lattice consumer:** for a finite-rank free abelian group `T` with discrete topology, `T^ = Hom(T, RR/ZZ)` and `Hom(T, QQ/ZZ) = (T^)tors`. Construct this torsion subgroup with its inclusion through the general group owner.
  The K3 Brauer identification consumes this subgroup.
  Finite rank is part of this identification: rational-valued characters on an infinite-rank free group can have unbounded order.
  Keep the topology and the underlying abstract group distinct when forming the Brauer group.
  **Closure:** source and formalize the duality theorem and these specializations, then fix independent, leaf-agnostic assertions in `lean-cas-dsl` before integrating maintained computations.
  Specimens: `(ZZ)^ = RR/ZZ`, `(RR/ZZ)^ = ZZ`, `(ZZ/n)^ = ZZ/n` via `1 -> 1/n`, and `(QQ/ZZ)^ = lim_n ZZ/n` with the profinite topology and transition maps for divisibility.
  Retain evaluation, biduality and induced maps in each specimen.
  On `ZZ^r`, recover rational characters as the torsion subgroup and its `n`-torsion as `(ZZ/n)^r`; the lattice basis supplies coordinates, not the definition.
  Distinguish mathematical availability from effective character computations on a supplied group presentation.

- [ ] **`group-exact-sequences-and-homology`**. **Needs:** `terminal-session`, `pontryagin-duality`. **Owner and delta:** one owned construction for a short exact sequence of groups `1 -> N -> G -> Q -> 1`: the normal subobject `N -> G`, the quotient `G -> Q`, and exactness.
  `RankOneParabolicLeviExactSequence` (`categories/lattices.py`) and the discriminant reduction sequence are instances of it, not separate classes.
  Exactness only as pointed sets, when the image is not normal, uses the finite image-coset construction in `categories/group/g_sets.py`. The first group-exact instance is the commutator sequence `1 -> [G,G] -> G -> G^ab -> 1`, whose quotient map is the unit of `(-)^ab -| i` (`functors/abelianization.py`). Group homology `H_n(G; M)` and cohomology `H^n(G; M)` for a `ZZ[G]`-module `M`, as derived functors of coinvariants and invariants: through the resolution categories of `categories-of-resolutions`, computed privately by GAP's HAP or Sage.
  With them come the identifications `H_1(G; ZZ) = G^ab` (from `I_G/I_G^2 = G^ab` for the augmentation ideal `I_G`), `H^1(G; ZZ) = Hom(G, ZZ) = Hom(G^ab, ZZ)`, which sees only the free part, and `H^2(G; ZZ) = Hom(G, QQ/ZZ)` for finite `G`, the Pontryagin dual of `G^ab` (Brown, *Cohomology of Groups*, II.3 and III.1; cite from the source).
  Computation routes: finite `G` through GAP. Finitely presented `G` computes `G^ab` from its chosen presentation, by the Smith normal form of the abelianized relation matrix, including for infinite `G`. A Coxeter group `W` has `W^ab = (ZZ/2)^c`, with `c` the number of classes of Coxeter generators joined by paths of odd labels (read from the Coxeter matrix; `lattice-reflection-groups`). `O(L)`, for `L` containing enough hyperbolic planes, has its abelianization detected by the determinant, the spinor norms and the discriminant reduction (the classical theory of the stable orthogonal group; find and cite the precise theorem and its hypotheses before using it).
  Predicate-defined subgroups of `O(L)` go through the kernel route that `cokernel` already uses.
  **Closure specimens:** `S_3^ab = ZZ/2` with `[S_3, S_3] = A_3`. The free group `F_2` has abelianization `ZZ^2`, computed from its presentation.
  `SL_2(ZZ)^ab = ZZ/12`. `H_1(ZZ/n; ZZ) = ZZ/n`, `H^1(ZZ/n; ZZ) = 0`, `H^2(ZZ/n; ZZ) = ZZ/n`. `W(E_8)^ab = ZZ/2`.

- [ ] **`pullbacks-in-every-category`**. **Needs:** `terminal-session`. **Owner and delta:** the fibre product `A x_C B` of a cospan is constructed once, at the general owner (`Cat.fiber_product` in `abstract_categories/cat.py`, from `product` and `equalizer`), and it is reachable in sets, groups, modules, algebras, schemes and every category with products and equalizers.
  The result is the limit cone: the apex, both projections and the universal map, never a bare object.
  Leaf categories only place structure and properties on the apex so that it lives in the correct category: a subgroup of `A x B`, a submodule, a subalgebra.
  Schemes are the case where the fibre product is not the fibre product of underlying sets.
  Where a leaf has a better construction, it supplies one that realizes the same universal property.
  Leads: `docs/theory/glue-stabilizers.md`, *Pullbacks*. **Closure specimens:** the pullback of `ZZ -> ZZ/2 <- ZZ` in groups is the index-2 subgroup of `ZZ^2` with its two projections.
  The fibre product of two points over a point is a point in both sets and schemes.
  `Spec QQ(i) x_{Spec QQ} Spec QQ(i)` has two points.

- [x] **`images-of-subgroups-and-predicate-subsets`**. **Needs:** `terminal-session`. **Owner and delta:** research, then construction.
  The image of a subgroup with generators under a group morphism is the subgroup generated by the images, as an owned subobject of the codomain.
  The image of a subset given only by a predicate is an existential projection, `{f(x) : P(x)}`, and is not computable in general.
  Survey what is known before choosing a representation: SymPy `ImageSet` and `ConditionSet`, quantifier elimination (Tarski–Seidenberg; Presburger), Chevalley's theorem for constructible images with elimination, and the finite-index Schreier route that turns a predicate subgroup into one with generators.
  Record the decidability boundary and which route each represented case uses.
  Leads: `docs/theory/glue-stabilizers.md`. **Closure specimens:** the image of `O(A_2)` under `rho` is computed from generators.
  The image of a predicate subgroup of finite index in `O(L)` is computed through its Schreier generators.
  A predicate subset with no route reaches an assertion that names the missing algorithm.
  **Closure evidence (2026-10-09):** `tests/groups/test_finite_index_closure_401.sage` verifies `O(A_2)` maps onto its order-two discriminant orthogonal group; a finite-index stable subgroup of the indefinite lattice `U(2)` maps trivially through `rho` using Schreier generators supplied with an ambient generating family; and membership in the existential image of an infinite predicate subset without an inverse raises an explicit undecidability assertion.
  All three routes passed focused Sage execution.

- [x] **`finite-index-subgroup-generators`**. **Needs:** `terminal-session`. **Owner and delta:** a subgroup `H <= G` given by a membership test, known to have finite index (for example a preimage of a subgroup of a finite quotient), with `G` given by generators, answers generators of `H` by Schreier's lemma.
  It uses the action of `G` on the coset space and a transversal from `finite_image_lifts`. When `G` has a chosen presentation, it answers a presentation of `H` by Reidemeister–Schreier.
  This becomes a `case` of the group-level generator routing.
  Leads: `docs/theory/glue-stabilizers.md`, *Generators of finite-index subgroups*. **Closure specimens:** the kernel of `SL_2(ZZ) -> SL_2(ZZ/2)` has index 6, and its generators generate a subgroup of index 6. `\tilde O(L)` for an indefinite `L` with a generating set of `O(L)` answers generators, and each lies in the kernel of `rho`. **Independent generated-subgroup index (2026-10-09):** The test checks the twelve returned matrices contain `-I`, `T^2` and `-S*T^2*S^-1`; these generate `Gamma(2)`. Every returned matrix is in the mod-two kernel, proving equality with `Gamma(2)` by containment both ways.
  Sage's independent modular-arithmetic coset implementation computes `Gamma(2).index() == 6`. This closes the reopened gap without inferring the generated subgroup's index from `kernel.index()` or assuming the Schreier construction is correct.
  **Reopened (2026-10-09):** the closure specimen requires that the returned generators generate a subgroup of index 6. The test checks the kernel's index and counts twelve generators, but it never computes the index of the subgroup they generate, so it passes even if the rewriting is wrong.
  Close this only with that index computed by a route independent of `schreier_generators` (for example Sage's arithmetic-subgroup code for `Gamma(2)`, or coset enumeration in `SL_2(ZZ) = <S,T>`). **Closure evidence (2026-10-09):** `tests/groups/test_finite_index_closure_401.sage` directly checks the mod-two reduction kernel has index six, its complete Schreier family has twelve generators with trivial image, and Schreier's theorem identifies the generated group with that kernel.
  For indefinite `U(2)`, the explicit exchange and minus-identity matrices generate `O(U(2))`, and the stable preimage answers four Schreier generators in `ker(rho)`. A finite-image kernel index route and explicit ambient-generator parameters at both kernel and preimage owners support these cases.
  Presentation-level Reidemeister–Schreier remains a separate formal/presentation extension, not certified by these generator specimens.

- [ ] **`lattice-glue-stabilizers`**. **Needs:** `pullbacks-in-every-category`, `finite-index-subgroup-generators`, `images-of-subgroups-and-predicate-subsets`. **Owner and delta:** for a primitive extension `S + T -> L` with glue `gamma: H_S -> H_T` (`Lattices.glue_map`), the preamble constructs:

  - the restriction morphisms `Stab_{O(L)}(S) -> O(S)` and `-> O(T)`, and `rho-bar_S: O(S)_{H_S} -> O(H_S)`;

  - `Stab_{O(L)}(S)` as the owned pullback `O(S)_{H_S} x_{O(H)} O(T)_{H_T}`, with its projections and the gluing map back into `O(L)`;

  - `Gamma_{h,T} = rho-bar_T^{-1}(gamma rho-bar_S(O(S,h)) gamma^{-1})` as a subgroup of `O(T)` with its inclusion.
    With generators of `O(S,h)` and `O(T)` (and relations, if any), it answers generators (and a presentation) of `Gamma_{h,T}`. The product `O(S) x O(T)` and its orthogonal-sum map into `O(S + T)` exist as `OwnedGroups().product_construction` and `BiproductLattices.orthogonal_sum_map` (2026-10-16). The theory and its leads (Peters–Sterk 15.1; Nikulin 1979) are in `docs/theory/glue-stabilizers.md`. **Closure specimens:** for `L = U + U` with `S = U` and `T = U`, the stabilizer of `S` is `O(U) x O(U)`. For `L` unimodular, `Gamma_{h,T} = rho_T^{-1}(gamma rho_S(O(S,h)) gamma^{-1})`. For a rank-one `S = <h>` with `h^2 = 2` in `II_{1,9}`, the pullback description reconstructs the stabilizer of `h`.

- [ ] **`coxeter-group-structure`**. **Needs:** `lattice-reflection-groups`. **Owner and delta:** the category of Coxeter systems `(W, S)` owns:

  - word length and reduced words;

  - simple systems, positive roots and the fundamental chamber;

  - for finite `W`, the longest element `w_0` and the degrees `d_i`;

  - the ring of invariants `k[V]^W`, with its Molien series, toward GIT quotients `V // W`;

  - the Poincaré series `W(t)` as a rational function in general (Steinberg's formula from the finite parabolic subgroups; the product formula and Solomon's identity for finite `W`; Bott's formula for affine `W`);

  - `chi(W) = 1/W(1)`;

  - the growth rate of infinite `W`, as a Perron or Salem number.
    These two classes of real algebraic integers are owned if not already present.
    Crystallographic groups are constructed as stabilizers `GL(V)_L` of lattices `L <= V`. The existing chamber code (`categories/chamber_complexes.py`) and the Vinberg route thread into this owner.
    Theory and leads: `docs/theory/coxeter-groups-complexes-and-cell-structures.md`. **Closure specimens:** `W(E_8)` has degrees 2, 8, 12, 14, 18, 20, 24, 30 and `W(1) = 696729600`. `W(A_2)(t) = 1 + 2t + 2t^2 + t^3`. The affine `A_1` group has `W(t) = (1 + t)/(1 - t)`. The `(2,3,7)` triangle group has a Salem growth rate (Lehmer's number; check it against the source).

- [ ] **`simplicial-and-cw-foundations`**. **Needs:** `pullbacks-in-every-category`. **Owner and delta:**

  - Owned categories of simplicial complexes, Δ-complexes and simplicial sets, each with its face poset.
    The nerve of a poset (the order complex), and the nerve of the category of simplices of a simplicial set (the barycentric subdivision).

  - CW complexes built by attaching cells along maps `S^{n-1} -> X^{n-1}`, whose homotopy classes lie in the known range of the homotopy groups of spheres.
    Beyond that range, cells attach along explicitly given continuous or simplicial maps.

  - Predicates for regular, simplicial and Δ-complex structures.

  - Regularization, by induction up the skeleta, replacing each attaching map that is not an embedding with its mapping cylinder.

  - Deciding homotopy of maps and weak equivalence through simplicial approximation and effective homology (Kenzo, which Sage interfaces), assertion-gated where no algorithm applies.
    Sage's `SimplicialComplex`, `DeltaComplex` and `SimplicialSet` are private engines.
    Theory and leads: `docs/theory/coxeter-groups-complexes-and-cell-structures.md`. **Closure specimens:** the boundary of the 3-simplex realizes `S^2`, and the Δ-complex with one vertex and one edge realizes `S^1`. The CW structure on `RP^2` with one cell in each dimension is not regular, and its regularization is.
    The order complex of the face poset of a simplicial complex is its barycentric subdivision.

- [ ] **`coxeter-complexes-and-buildings`**. **Needs:** `coxeter-group-structure`, `simplicial-and-cw-foundations`. **Owner and delta:**

  - The poset of parabolic subgroups `W_J`.

  - The Coxeter complex `Sigma(W, S)`, as an honest simplicial complex whose face poset is the poset of cosets `wW_J` (`J` proper), with its chamber set `W` as a `W`-set.

  - The Tits cone.

  - Buildings as chamber complexes with apartment systems of Coxeter complexes, including those from BN-pairs.

  - The Tits complex: the spherical building of a BN-pair (owner, 2026-09-26).

  - The Iwahori–Hecke algebra `H(W, S)` over `ZZ[q^{±1/2}]`, with its standard basis `T_w`, the quadratic relations `(T_s − q)(T_s + 1) = 0` and the braid relations; its Kazhdan–Lusztig basis and polynomials; its specialization at `q = 1` to `ZZ[W]`; and, for a BN-pair over `F_q`, the isomorphism with the convolution algebra of `B`-bi-invariant functions on `G`, the endomorphism algebra of the permutation module on the chambers of the building.

  - The Davis complex of `W 𝒮^f`. Each is a construction on its owner, with the maps that relate them: chambers to group elements, apartments into buildings, and the Coxeter complex into the Tits cone.
    Theory and leads: `docs/theory/coxeter-groups-complexes-and-cell-structures.md`. **Closure specimens:** `Sigma(A_2)` is a hexagon, a triangulated `S^1` with 6 chambers.
    `Sigma` of the affine `A_1` group is a triangulated line.
    The Davis complex of the infinite dihedral group is a line.
    The building of `SL_3(F_2)` has 21 chambers and apartments that are hexagons.

- [ ] **`modular-forms-and-hecke-algebras`**. **Needs:** `finite-index-subgroup-generators`, `modular-form-spaces-with-character`. **Owner and delta:**

  - Congruence subgroups of `SL_n(ZZ)` (`Γ(N)`, and `Γ_0(N)` and `Γ_1(N)` for `n = 2`) as subobjects with their inclusions and generators.

  - The modular curves `Y_0(N)`, `X_0(N)`, `Y_1(N)`, `X_1(N)` and `X(N)`, with cusps, genus, and their moduli interpretation.

  - Modular and cusp forms `M_k(Γ)` and `S_k(Γ)`, with Fourier (q-)expansions, inside the general setting of automorphic forms.

  - The Hecke operators `T_n` and the Hecke algebra they generate, with its eigenforms.

  - L-functions `L(s) = Σ a_n n^{-s}` with their Euler factorizations.
    Point counts of varieties over `ZZ` enter them: for an elliptic curve, `a_p = p + 1 − #E(F_p)`.

  - The modularity correspondences: an elliptic curve `E/QQ` of conductor `N` with a newform in `S_2(Γ_0(N))`, a parametrization `X_0(N) → E`, and `E` as an isogeny factor of `J_0(N)`; and abelian varieties `A_f` by Eichler–Shimura.

  - Isogenies and isogeny classes.

  - Torsion points `E[n] = (1/n)Λ/Λ` of complex tori `ℂ^g/Λ`, found as the lattice points of `(1/n)Λ` in a fundamental domain.
    Sage, PARI and LMFDB are private engines and specimen sources.
    Theory and leads: `docs/theory/modular-forms-and-hecke-operators.md`. **Closure specimens:** `[SL_2(ZZ) : Γ_0(11)] = 12`, and `X_0(11)` has genus 1. `S_2(Γ_0(11))` is spanned by `q ∏ (1 − q^n)^2 (1 − q^{11n})^2`, whose `a_p` agree with `p + 1 − #E(F_p)` for `E = 11a1` at good primes.
    `T_2` acts on that form by `a_2 = −2`. `E[2]` of `ℂ/(ZZ + ZZi)` has 4 points.

- [ ] **`satake-diagrams-present-real-forms`**. **Needs:** `terminal-session`. **Owner and delta:** `SatakeDiagrams` (`categories/satake_diagrams.py`) gains the functor to real forms: an admissible Satake diagram `(D, X, tau)` of a complex semisimple Lie algebra `g` presents a real form `g_0` of `g` up to isomorphism (Araki 1962; Kolb, *Quantum symmetric Kac-Moody pairs*, 2014, section 2.4). The codomain is the category of real forms of `g`, a real Lie algebra with an isomorphism of its complexification to `g`; `lean-categories` formalizes neither Satake diagrams nor real forms, so the request there runs beside this node.
  **Closure specimens:** each lattice-db Satake card maps to the real form its card names, with the identification cited from Araki's table (Araki 1962, pp. 32-33), beginning with `a2-su21-satake`: `A_2`, no black node, `tau` the swap.
  The functor is defined only on admissible diagrams, so `A_3` with black nodes `{1}` and `tau = id` (Kolb 2014, Example 2.4) has no image.

- [ ] **`complex-realization-is-a-functor`**. **Needs:** `terminal-session`. **Owner and delta:** for a field `k` of characteristic 0 and an embedding `sigma: k -> CC`, complex realization `X -> X(CC)_sigma` is a functor from schemes of finite type over `k` to `TopologicalSpaces`, and analytification is a functor to complex analytic spaces, defined on every scheme of finite type.
  Today `Schemes(k).FiniteType.complex_realization` (`categories/schemes/schemes.py`) acts on objects only, and `AffineSpaces(k).analytification` (`schemes.py`, `analytic_families.py`) is the only analytification, defined on affine spaces and polynomial maps.
  The realization computes `H^k(X(CC); ZZ)` only for projective space, smooth complete toric varieties and smooth projective complete intersections, and `_etale_comparison_embedding` constructs `sigma` only for `k = QQ`. Required: the action on morphisms, with `H^k(f(CC); ZZ)` the induced map; analytification of every finite-type scheme; the embeddings `sigma` of a number field, chosen by the caller; and a realization route for the branched double covers of the Horikawa families (`tests/schemes/test_horikawa_k3_family.sage`, `test_horikawa_enriques_family.sage`), whose topology is not toric and not a complete intersection.
  The name `integral_singular_cohomology` on a scheme means the Zariski space through `TopologicalSpaces` and the complex points on the toric, complete-intersection and projective-space subcategories (COMPLAINTS, *`integral_singular_cohomology` names two spaces on schemes*); the realization takes `sigma` and is the one route to `H^k(X(CC); ZZ)`. **Closure specimens:** the degree-2 map `P^1 -> P^1`, `[x:y] -> [x^2:y^2]`, induces multiplication by 2 on `H^2(P^1(CC); ZZ)`; the Horikawa K3 double cover has `chi = 24` and `b_2 = 22`; `QQ(i)` has two embeddings into `CC`, and both give the same Betti numbers of `P^2`.

- [ ] **`complete-intersection-hodge-sources`**. **Needs:** none.
  **Owner and delta:** the Zotero library holds an openable extraction of the source that states the Hodge numbers of a smooth complete intersection of any multidegree: SGA 7 II, Exposé XI (Deligne), or Hirzebruch, *Topological Methods in Algebraic Geometry*, §22. Today the item labelled SGA 7 II (`CMV4MC6A`, LNM 340) holds an extraction of SGA 7 I; the item labelled SGA 4, volume 305 (`ZXUPYTKS`) holds tome 1, Exposés I to IV; the SGA 4½ item (`HRUVM374`) holds only a table of contents; Hirzebruch's book is absent.
  Dimca, *Singularities and Topology of Hypersurfaces* [Dim92], (B34) covers quasismooth weighted hypersurfaces only.
  **Closure:** the generating function of the Hodge numbers of a smooth complete intersection, with its hypotheses, is read from an opened page, with the citation key verified against `references.bib`.

- [ ] **`complete-intersection-hodge-structure`**. **Needs:** `complete-intersection-hodge-sources`, `terminal-session`. **Owner and delta:** `ProjectiveCompleteIntersections(k).Smooth()` answers `hodge_structure()` and `hodge_number(p, q)` for every multidegree, from the generating function in `complete-intersection-hodge-sources`. Today `hodge_structure()` (`categories/schemes/complete_intersections.py`) builds `_QuarticK3HodgeData` only, and `Schemes(k).Proper().Smooth().hodge_number` routes complete intersections to it.
  The cohomology outside the middle degree is that of projective space (Lefschetz hyperplane theorem); only the middle degree depends on the multidegree.
  **Closure specimens:** the quartic surface in `P^3` answers the values `_QuarticK3HodgeData` holds today; the cubic surface in `P^3`, the quintic threefold in `P^4` and the intersection of two quadrics in `P^5` answer the Hodge numbers transcribed from the opened source, with its locator.

- [ ] **`geometric-cards-store-betti-numbers`**. **Needs:** none.
  **Owner and delta:** every card in [`geometric-objects/`](https://github.com/dzackgarza/lattice-database/tree/main/geometric-objects) stores `betti_numbers` and `euler_characteristic`, each transcribed from a cited source or computed by the preamble for the constructed object, under the lattice-database rule that no computed invariant is discarded.
  Today 36 of the 37 cards store no Betti numbers; `k3-surface.md` stores them.
  `kummer-2.md` and `k3-hilbert-2.md` link an `H^2` lattice and store a Hodge series, which determines `b_k = sum_{p+q=k} h^{p,q}` for a compact Kähler manifold; the symmetric spaces and the Euclidean and hyperbolic spaces store neither.
  **Closure:** each card states `b_k` and `chi` with a citation or a preamble route.

- [ ] **`genera-present-their-formalization`**. **Needs:** `terminal-session`. **Owner and delta:** `_Genus` and `Lattices(ZZ).genus` (`categories/lattices.py`). Each statement the genus presents is one that `lean-categories` formalizes, cited at its site: the finiteness of every nondegenerate genus, which places it in `FiniteSets()`; parity as a genus invariant, which `is_even()` reads; Nikulin's classification and existence theorem for even genera, which `Lattices(ZZ).genus(signature, q)` and `is_discriminant_form_of_even_lattice` present; and the classification by local symbols, which equality decides.
  If `lean-categories` formalizes a category whose objects are genera, or parity as a property of a genus, the genus is presented through it.
  **Cited violation:** `AGENTS.md`, *The preamble is a universe over Sage*: "The preamble owns no mathematics.
  Each operation it names is one formalized in `lean-categories`". `lean-categories` states finiteness only for positive definite lattices and none of the other three statements (`COMPLAINTS.md`, *Genera of integral lattices are formalized without finiteness, parity or classification*, which holds the request).
  **Specimen:** `U.genus()` lies in `FiniteSets()`, while `genus_finite` (`ReducedBasis.lean:458`) assumes `IsPositiveDefiniteLattice`. **Rules searched:** `CAT-28`, which threads the genus into `FiniteSets()`, and `AGENTS.md`, *A missing foundation parks the work that found it*, under which the gap does not park the class-number computation.
  For an indefinite genus these two conflict with the rule above, and the owner rules on that placement.
  **Closure:** `lean-categories` releases the four statements; each preamble site cites the statement it presents; the owner's ruling on the placement of an indefinite genus is applied.

- [ ] **`k3-hodge-and-partner-foundations`**. **Needs:** none.
  **Owner and delta:** research the mathematical contracts for Hodge isometries, K3 surfaces, K3 families and Fourier–Mukai partner counts.
  Trace integral Hodge structures through finite free modules, complexification, conjugation and filtrations; trace their isometries through bilinear forms and structure-preserving morphisms.
  Trace K3 families through schemes, proper smooth morphisms, base change, cohomology and variation of Hodge structure.
  Trace partner counts through derived equivalence, primitive embeddings, discriminant forms, genera and finite group actions.
  **Domain:** a Hodge isometry is an integral lattice isometry whose complexification preserves each Hodge summand.
  Its input includes the Hodge structure; a Gram form alone does not specify one.
  This construction applies to abstract Hodge lattices.
  K3 type and geometric realization are further hypotheses.
  Determine the exact hypotheses for a period line to define a compatible weight-two structure, for polarization, and for realization as a K3 transcendental lattice.
  **Sources:** [Huybrechts, *Lectures on K3 Surfaces*](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), Chapters 1, 3, 5–7 and 16; [Hosono–Lian–Oguiso–Yau, *Fourier-Mukai number of a K3 surface*](https://arxiv.org/html/math/0202014), Theorem 2.3, Corollary 2.7(3)–(4) and Appendix B. These are the numbering and hypotheses of the opened primary source.
  **Closure:** locate the actual mathematical owners in `lean-categories`, request any missing foundations there under `FSA-*`, and record observed gaps under `DEV-59`. Produce source-grounded contracts and exact-input requirements for the dependent nodes.
  Formalization precedes the DSL's permanent, leaf-agnostic acceptance assertions; realizations follow those assertions.
  Every expectation has an independent source or formal proof.
  A leaf supplies computation only.
  A Hodge diamond supplies dimensions; the isometry problem requires the actual filtration or decomposition.
  **Brauer and sheaf-moduli extension:** trace the cohomological Brauer group through sheaf cohomology and torsion, its K3 description through the exponential/Kummer sequences and the integral cohomology pairing, and Mukai vectors through Chern characters, Todd classes and the Euler pairing.
  Trace stable-sheaf moduli through stability, a generic polarization, the moduli functor, gerbes and universal or twisted universal families.
  Establish the obstruction class, its sign convention and its relation to lattice overlattices.
  Resolve the analytic versus algebraic Brauer-group hypotheses for nonprojective complex K3 surfaces explicitly.
  Sources: [Meinsma–Shinder, *Derived equivalence for elliptic K3 surfaces and Jacobians*](https://arxiv.org/html/2303.16638v3), §2.3, Lemma 2.8, Definition 3.5 and Proposition 3.6; [Căldăraru, *Non-Fine Moduli Spaces of Sheaves on K3 Surfaces*](https://arxiv.org/abs/math/0108180). These additions follow the same upstream formalization and independent acceptance boundary.

- [ ] **`abelian-groups-are-z-modules`**. **Needs:** `terminal-session`. **Owner and delta:** the equivalence `Ab ≃ Modules(ZZ)` between `AdditiveGroups().AdditiveCommutative()` (`group/magmas.py`) and `Modules(ZZ)`, as a functor pair with unit and counit (Mathlib `AddCommGroup.toIntModule`; requested from `lean-categories`). Then `Varieties(k).Projective().picard_functor()` (`schemes/schemes.py`) lands in abelian groups, and the `ZZ`-module image is the equivalence applied to it (COMPLAINTS, *Abelian groups and `ZZ`-modules are two categories with no equivalence*). **Closure specimens:** `Pic(P^2_QQ)` is an abelian group isomorphic to `ZZ` with generator `O(1)`; the equivalence sends it to the free `ZZ`-module of rank 1.

- [ ] **`filtered-objects-and-associated-graded`**. **Needs:** `terminal-session`. **Categories and defining maps:** present `Fil^fin_up(C)`, `Fil^fin_down(C)` and `BiFil^fin(C)` for an abelian category `C`, specializing to `Mod_R` and finite-dimensional `Vec_k`. These names describe the requested mathematics, not existing Python entrypoints.
  Objects retain an underlying object and finite integer-indexed filtrations by subobjects; arrows preserve every filtration and retain the commuting maps on its stages.
  Increasing/decreasing conventions are related by index reversal.
  Finite filtration means eventual zero and whole object, not a finite underlying module.
  `BiFil^fin(C)` retains two filtrations on the same object; `Gr_Z(C)` and `Gr_(ZxZ)(C)` are the graded targets.
  **Construction:** use the subobject poset, its inclusion arrows and quotient cokernels to construct `Gr_p`, induced subobject and quotient filtrations, images, coimages and their comparison.
  Construct strictness as the comparison being an isomorphism, not an axiom on all filtered arrows.
  Define the associated-graded functor on morphisms; retain the induced second filtration and the comparison of iterated graded objects.
  All these operations specialize general categorical constructions.
  Source: [Deligne II](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf), (1.1.2)–(1.1.12), pp. 6–9, and (1.2.1), p. 9. **Existing formal boundary:** `LeanCategories/Homological/SpectralSequenceConvergence.lean` supplies `FiniteIncreasingFiltration`, `FiniteDecreasingFiltration`, their `gradedPiece`, and `IncreasingFiltration.quotientFunctor`, built from `Subobject` and cokernels in an abelian category.
  Its fixed-object filtration data do not by themselves deliver the requested categories and arrows.
  The base is `ModuleCat R`; `LeanCategories/Modules/Mathlib.lean` supplies its finite/free refinements; `Modules/Total.lean` retains the underlying-set functor and fixed-ring fibre.
  Preamble `Modules(R)` and `GradedModules(R,I)` are existing presentation owners.
  Their existence does not establish a filtered-category presentation.
  The [upstream Hodge request](../gitclones/lean-categories/COMPLAINTS.md#hodge-structures-need-filtered-module-categories-and-their-comparison-maps) owns the missing category/theorem determination.
  Present only released formal constructions.
  **Closure:** owned filtered objects, Mor objects, forgetful and graded functors, stage inclusions and quotient maps.
  Independent assertions distinguish a filtration-preserving map from a strict map, and its image filtration from its coimage filtration.
  A two-filtration specimen retains both induced quotient filtrations.
  This supplies the actual filtered objects and arrows consumed by Hodge structures.

- [ ] **`filtered-scalar-extension-and-conjugation`**. **Needs:** `filtered-objects-and-associated-graded`. **Categories and functors:** extend the existing change-of-ring functors `Mod_R -> Mod_S` to filtered and bifiltered modules and their arrows.
  Retain `S tensor_R M`, the images defining its filtration stages, and comparison with associated graded; state flatness where required for exactness or an isomorphism.
  The cases `ZZ -> QQ -> RR -> CC` supply the integral, rational, real and complex realizations with their transitivity comparisons.
  These are functors between coefficient fibres, not category inclusions.
  **Conjugation datum:** scalar change along `conj:CC -> CC` supplies conjugate complex vector spaces; maps over this coefficient automorphism belong to the semilinear morphism category.
  Complexification of a real vector space carries the induced semilinear involution `v tensor z -> v tensor conjugate(z)`. Retain its square-identity law and action on subspaces, filtrations and graded pieces.
  This supplies the conjugate filtration in opposedness, not a matrix operation on an unmarked coordinate space.
  Sources: Deligne II (2.1.4)–(2.1.9), pp. 25–26, and the scalar-extension datum of (2.3.1), p. 30; the upstream request owns the required comparison theorems.
  **Existing boundary and closure:** `LeanCategories/Modules/Total.lean` supplies `ModulesOverRings`, its projection, fibre inclusion and reindexing.
  `Modules/Mathlib.lean` imports Mathlib's change-of-rings and module pseudofunctors.
  The preamble has `modules/fibered_modules.py` for semilinear arrows and `functors/scalar_change.py` for extension and restriction.
  Reuse those owners; the required delta is their action on the retained filtrations and the conjugation comparisons.
  Independent assertions compare direct `ZZ -> CC` with successive scalar extensions on objects and arrows, transport a non-real complex line to its conjugate, and recover the original filtration after applying conjugation twice.

- [ ] **`pure-and-mixed-hodge-structures`**. **Needs:** `filtered-scalar-extension-and-conjugation`. **Named categories:** `HS_QQ(n)`, `HS_RR(n)` and `HS_ZZ(n)` for pure weight `n`; `MHS_QQ`, `MHS_RR` and `MHS_ZZ` for mixed structures; the full torsion-free integral refinements for lattice consumers.
  Integral objects retain a finitely generated abelian group and its rationalization, allowing torsion as in Deligne II (2.1.9) and (2.3.1). The finite-free refinement is not the whole integral category.
  These are upstream requirements, not names registered by research.
  **Defining datum and arrows:** pure structures add an `n`-opposed Hodge filtration on complexification; request the equivalence with conjugation-symmetric bigradings supported on `p+q=n`. Mixed structures retain `W` over the rational or real realization and `F` over its complexification, with each `Gr_n^W` pure of weight `n`. The integral case retains the rational structure and its specified comparison to rationalization.
  Arrows are underlying coefficient-linear maps preserving both filtrations after the specified scalar extensions.
  Their Mor objects, identities and compositions use the filtered owners.
  Include opposed-pair and opposed-three-filtration conditions and their equivalence to the Hodge definitions.
  These are conditions on retained data, not extra matrix representations.
  **Structure and closure:** forgetful functors to the coefficient modules; rationalization and realification; `HS_k(n) -> MHS_k`; `Gr_n^W: MHS_k -> HS_k(n)`; induced kernel and cokernel filtrations; strictness and exactness under the source's coefficient hypotheses.
  Do not infer abelianness for the finite-free integral refinement.
  A nonsplit mixed extension remains distinct from its split weight-graded object.
  Source: Deligne II (1.2.2), (1.2.7), (2.1.9), (2.3.1)–(2.3.8), pp. 9–12, 26, 30–31. `FOUNDATIONS.md` §61 states pure structures in prose; the upstream request records the inspected formal boundary.
  Closure requires released categories and theorem-backed functors, then independent assertions for a nontrivial pure period, a nonzero Hodge morphism with kernel and cokernel, and a sourced nonsplit mixed extension.
  Computing periods from geometry remains a separate consumer.

- [ ] **`hodge-tensors-pairings-and-polarizations`**. **Needs:** `pure-and-mixed-hodge-structures`. **Categories and operations:** supply tensor products, duals, internal Hom, evaluation, Tate objects `k(m)` and twist functors in rational and real Hodge categories and the finite-free integral domain.
  Retain their weight and filtration maps.
  Tensor products change pure weights by addition, so a fixed nonzero-weight category is not claimed to be closed under tensor product.
  Distinguish the internal Hom object from the group of Hodge morphisms; in the mixed case the latter is obtained from morphisms out of the unit Hodge object.
  Do not assert rigid duality for integral torsion objects.
  **Paired and polarized objects:** name the category of pure integral Hodge structures with a chosen compatible nondegenerate pairing `H tensor H -> ZZ(-n)`, with pairing-preserving Hodge morphisms.
  Its finite-free objects are the formed Hodge lattices used by `hodge-lattice-isometries`. Rational and real paired variants use their coefficient Tate objects.
  Polarizability is a property; a chosen polarization is additional data with orthogonality, parity and Weil-operator positivity.
  Distinguish the full category of polarizable Hodge structures with all Hodge morphisms from the category with a chosen polarization and polarization-preserving arrows.
  Graded polarizability of a mixed structure concerns its pure weight-graded pieces.
  A compatible pairing alone is not a polarization.
  **Category contract for lattice consumers:** request `PairedHS_ZZ(n)` and `PolarizedHS_ZZ(n)` as names for these mathematical categories, with their finite-free refinements and forgetful functors to `HS_ZZ(n)` and formed integral modules.
  In even weight the symmetric pairing gives an ordinary integral lattice; in odd weight the polarization is alternating.
  The polarized category retains a selected polarization and its preserving arrows, so its automorphism group is exactly the corresponding Hodge-isometry group.
  Reuse that category whenever the given pairing satisfies the polarization hypotheses, with the source's sign convention fixed.
  Retain the more general paired category for compatible forms that are not polarizations.
  These are requirements on the existing upstream Hodge request, not additional local mathematical definitions.
  **Owner and closure:** tensor and internal-Hom module owners supply the underlying objects; the Hodge theorem supplies their filtrations and coherence.
  `LeanCategories/Modules/Quadratic/Valued/Fixed.lean` and `Lattices/Valued/Basic.lean` are existing form/lattice owners, not yet the Hodge pairing category.
  Sources: Deligne II (1.1.12), pp. 8–9, and (2.1.11)–(2.1.15), pp. 26–27; Huybrechts, *Lectures on K3 Surfaces*, Chapter 3 §1, pp. 39–43. The upstream request owns the structural comparison.
  Independent assertions retain tensor/dual evaluation and Tate-twist maps and distinguish a compatible form from a polarization.
  The structured automorphism group is then available through the general categorical `Aut` construction before forgetting Hodge structure.

- [ ] **`hodge-lattice-isometries`**. **Needs:** `hodge-tensors-pairings-and-polarizations`, `k3-hodge-and-partner-foundations`, `images-of-subgroups-and-predicate-subsets`. **Owner and delta:** construct a Hodge lattice as an actual integral Hodge structure together with its compatible nondegenerate integral pairing, using the general Hodge and formed-module constructions.
  Its isometries are invertible Hodge morphisms preserving that pairing.
  Construct `Isom_Hdg(L, M)` with its endpoints, composition and inverses; forgetting Hodge structure induces the subgroup inclusion `O_Hdg(L) -> O(L)`. This subgroup is derived from the structured automorphism group, not used to define the underlying Hodge structure.
  For a weight-two K3-type structure specified by a period line `ell`, prove that its full filtration is recovered from the line and compatible pairing, then identify the group with the stabilizer of `ell` under complexification.
  The isometry may act on that line by a scalar.
  Retain the induced action on the discriminant quadratic module for even nondegenerate integral lattices.
  **General stabilizer construction:** the underlying automorphism action transports subobjects, hence finite filtrations; scalar extension induces `O(L,b) -> GL(L_CC)`. Present `O_Hdg(L)` as the inverse image of the stabilizer of `F` under this map, equivalently the intersection of the stabilizers of its stages.
  The filtered-category node supplies stages and inclusions; the scalar-extension node supplies the group action on complexification; general actions, stabilizers, intersections and subgroup preimages supply the subgroup and inclusion.
  For mixed structures also preserve `W` after rationalization; a single period line is only the weight-two K3-type specialization.
  `categories/group/predicate_subgroups.py::StabilizerSubgroups` retains an object, action and predicate, but that source alone supplies neither the Hodge flag action nor complete generators.
  Its general subgroup integration belongs to `images-of-subgroups-and-predicate-subsets`. **Period specialization:** for `ell=CC omega`, retain `b(omega,omega)=0`, `b(omega,conjugate(omega))>0` and signature `(2,rank(L)-2)`. The filtration is `F^2=ell`, `F^1=ell^perp`, `F^0=L_CC`; conjugation gives the other Hodge line.
  The group is the setwise line stabilizer, allowing nontrivial scalars on `omega`, rather than its pointwise stabilizer.
  In an integral basis the exact membership equations are `M^t B M=B` and `(M omega)_i omega_j-(M omega)_j omega_i=0` for all `i<j`, with `M in GL_r(ZZ)`. The latter equations are linear in the entries of `M`. Their coordinate realization stays behind the structured group operation. Source: [Hosono–Lian–Oguiso–Yau, Appendix B, Proposition B.1 and Steps 1–2](https://arxiv.org/html/math/0202014#A2). This mathematical object feeds the required generator computation below; a membership predicate does not complete that computation. **Closure specimens:** construct the Hodge lattice with Gram form `diag(2, 2)` and period line `C(e_1 + i e_2)`. Its Hodge isometry group is cyclic of order four, generated by `e_1 -> e_2, e_2 -> -e_1`; the reflection `e_1 -> e_1, e_2 -> -e_2` is an underlying lattice isometry that exchanges the period and conjugate lines.
  Establish these assertions independently on the formal side.
  Include isometries between distinct presentations and their induced discriminant maps.

- [ ] **`hodge-isometry-subgroup-computation`**. **Needs:** `hodge-lattice-isometries`. **Required output:** compute the complete subgroup `G=O_Hdg(L)` with exact generators as integral isometries, its inclusion `G -> O(L)`, element action and membership, and, for even lattices, the restricted discriminant homomorphism `G -> O(A_L)` and its image.
  An abstract cyclic group, group order, guessed generators, or assumed `{+1,-1}` does not supply the subgroup required by Torelli or Fourier–Mukai counting.
  This is required M4 computation, not an optional investigation.
  Preserve the general Hodge-group object outside currently effective input regimes.
  **Exact input regime:** first implement polarized weight-two K3-type lattices of signature `(2,r-2)` whose period coordinates have exact equality, conjugation and certified ordered-real bounds.
  Exact algebraic period coordinates with their selected complex embeddings are the initial regime.
  The sanctioned input remains the paired/polarized Hodge object; chosen basis and coordinate field are computational presentation data.
  Numerical approximations alone cannot certify the period-preservation equations.
  Constructing such period data from geometric equations is owned separately by `k3-surfaces-and-cohomology`; it must not be silently assumed solved here.
  **Finite search and completeness:** specialize the positive-definite Hodge metric construction from the polarization owner.
  For `P=span_R(Re omega,Im omega)` and `N=P^perp`, use `h=b|P direct-sum (-b|N)`. Hodge isometries preserve both summands and therefore `h`. If `H` is its matrix, compute a certified rational `epsilon>0` with `H >= epsilon I`; every column `m_j` of an integral isometry then satisfies `epsilon ||m_j||^2 <= H_jj`. Enumerate the resulting finite integer bounds and retain exactly the matrices satisfying the Gram and period equations.
  Raise them as owned isometries and form the generated subgroup through the general group owner.
  Establish the completeness argument on the formal side before fixing acceptance assertions.
  This finite bound is the effective consequence of the definite decomposition in HLOY, Appendix B, Step 1; that source proves finiteness, not an implementation of this enumeration.
  Minimality of the rational Hodge structure is additionally required for the cyclicity and totient-divisibility conclusions of Proposition B.1; it is not required for this finite search.
  **Reuse and unresolved engine question:** compose scalar extension, orthogonal projections/complements, polarization metrics, exact algebraic arithmetic, bounded lattice enumeration, subgroup generation and discriminant reduction at their shared owners.
  Inspect Sage's maintained [AA/QQbar arithmetic](https://doc.sagemath.org/html/en/reference/number_fields/sage/rings/qqbar.html) for exact comparisons and embeddings, and its quadratic-form/PARI routes for complete bounded enumeration and automorphism computation.
  The unresolved algorithm contract is support for the real-algebraic metric `H`, which need not be rational: an integer/rational positive-definite-form algorithm cannot be applied to it without a justified reduction.
  Research and select the maintained route under `OWN-08` and `ENG-06`; the proven finite bounds specify a terminating requirement, not permission to rebuild a standard enumerator.
  The [existing upstream Hodge request](../gitclones/lean-categories/COMPLAINTS.md#hodge-structures-need-filtered-module-categories-and-their-comparison-maps) supplies the category and comparison dependency; any missing bound or completeness theorem is requested there before implementation.
  **Closure:** compute the entire order-four subgroup for the `diag(2,2)` specimen of `hodge-lattice-isometries`, exclude its period-conjugating reflection, and compute the actual discriminant image.
  Also use the abstract paired Hodge lattice `diag(2,2,-2)` with the same period line: the positive-plane rotations and the independent sign on the third basis vector give `C4 x C2`. Prove this expectation independently by the orthogonal splitting; it distinguishes finiteness from cyclicity and exercises an indefinite underlying lattice with an integral `(1,1)` summand.
  Conjugate both presentations by a nontrivial integral basis change and recover conjugate subgroups and transported discriminant maps.
  An approximate-period input retains the defined group while exact generator computation states its unmet input requirement.
  Return the computed isometries and discriminant action in the input forms required by the dependent K3 nodes; their end-to-end acceptance remains with those consumers.
  Source assertions and implementation output cannot certify themselves.

- [ ] **`k3-surfaces-and-cohomology`**. **Needs:** `hodge-lattice-isometries`. **Owner and delta:** present K3 surfaces over a specified field through the shared scheme constructions.
  Retain morphisms and base change.
  Over `C`, expose integral second cohomology with its cup-product lattice and Hodge structure, the Néron–Severi inclusion, its orthogonal complement with inclusion, and the induced discriminant anti-isometry.
  Markings, polarizations and elliptic fibrations with sections are explicit additional data with their own maps.
  A period presentation includes the hypotheses that make it represent the intended surface.
  **Interface:** integrate equation-defined surfaces, marked period presentations and existing smooth complete-intersection constructions through the same formal surface owner.
  Ordinary use must reach the defining equation or presentation, base field, cohomology, `NS(X)`, `T_X`, periods and supplied maps.
  Research exact routes from geometric input to these data; a surface whose periods or Picard lattice cannot yet be computed still retains those mathematical operations.
  The formal definition distinguishes arbitrary-field algebraic K3 surfaces from complex analytic ones; the count below consumes complex projective surfaces.
  **Closure specimens:** an explicit smooth quartic and an elliptic K3 with a section reach this interface.
  Construct the fibre and section divisor classes and the resulting copy of `U` in the latter's Néron–Severi lattice.
  Retain cup products and primitive inclusions under a change of marking.
  Source and prove the expected lattice and Hodge data before implementing their computational routes.

- [ ] **`k3-ample-cones-and-stabilizers`**. **Needs:** `k3-surfaces-and-cohomology`. **Owner and delta:** for a complex projective K3 surface, retain the ample cone as the chamber in the selected positive-cone component of `NS(X)_RR`, with its effective `(-2)` walls.
  Construct `P_S = Stab_{O(S)}(Amp(X))`, its inclusion, and its restricted discriminant action as group subobjects and morphisms.
  Trace real scalar extension, open cones, chambers, group actions, setwise stabilizers, roots and reflections at their formal owners in `lean-categories`; geometric effectivity and the chosen chamber are required data.
  Present the `(-2)` reflection group `W(S)`, its action on chambers, chamber transporters, and the theorem `rho_S(P_S) = rho_S(O^+(S))`. Use the actual chamber stabilizer, not the whole positive-cone subgroup.
  **Existing surface and boundary:** `categories/lattices.py` has `positive_cone_subgroup` for signature `(1,n)` with `n >= 1`; this does not construct an ample chamber or its stabilizer.
  Cover Picard rank one through its positive ray as well.
  Source the chamber and Weyl-group theorems from Peters–Sterk, Chapters 19–20. Research exact stabilizer generators and chamber correction under stated input hypotheses; a membership predicate alone does not deliver generators.
  Closure retains the cone, subgroup inclusion, discriminant map and actual correction isometries, with independently proved assertions in `lean-cas-dsl`.

- [ ] **`signed-discriminant-lifting-obstructions`**. **Needs:** `genera-present-their-formalization`, `images-of-subgroups-and-predicate-subsets`, `group-exact-sequences-and-homology`. **Owner and delta:** formalize and present the signed Miranda–Morrison sequence `O^+(S) -> O(A_S) -> MM^+(S) -> g(S) -> 1` for even hyperbolic lattices of rank at least three, with the sign convention and exactness from Akyol–Degtyarev, §3.7, equation (3.18). Construct the obstruction map, its kernel, and `C_S^+ = O(A_S)/rho_S(O^+(S))` with its identification with the kernel of the map to the genus group.
  Trace local determinant/spinor-norm images, their global quotient and the genus-group structure in `lean-categories`; source every hypothesis before implementing computations.
  Existing discriminant reduction in `categories/lattices.py` and finite-image lifts in `categories/lattice_morphisms.py` do not by themselves supply this signed sequence.
  **Closure:** expose the maps, image, kernel and quotient, not just their orders.
  Compare a cited signed obstruction calculation with the full positive-cone discriminant image.
  For K3 Picard ranks one and two, obtain that image directly under the applicable lattice hypotheses; do not invoke the rank-at-least-three theorem.
  Include an independently established binary-lattice example.
  This node supplies the arithmetic obstruction; the ample-cone node supplies geometric chamber correction.

- [ ] **`k3-automorphisms-by-torelli`**. **Needs:** `k3-ample-cones-and-stabilizers`, `lattice-glue-stabilizers`, `signed-discriminant-lifting-obstructions`, `hodge-isometry-subgroup-computation`. **Owner and delta:** specialize the general group pullback to `Aut(X) = P_S x_{O(A_S)} G_X` for every complex projective K3 surface, with `S=NS(X)`, `T=T(X)`, `G_X=O_Hdg(T)` and the primitive unimodular gluing anti-isometry `gamma:A_T -> A_S`. The cospan is `a=rho_S|P_S` and `b(t)=gamma rho_T(t) gamma^-1`. Retain both projections, the universal factorization, the jointly faithful action on `H^2(X,ZZ)`, and its identification with geometric automorphisms by strong Torelli, using pushforward.
  Neither individual restriction is assumed faithful.
  Source: Meinsma–Shinder, Theorem 2.3 and equation (3.15); the full construction and hypotheses are in `research/coble/surfaces-and-moduli/k3-automorphisms.md`. **Coverage of the cospan:** `k3-surfaces-and-cohomology` supplies `X`, its integral cohomology, `S`, `T`, their inclusions, periods and `gamma`; `hodge-lattice-isometries` supplies `G_X`; `k3-ample-cones-and-stabilizers` supplies `P_S`. Existing lattice and discriminant-module owners supply `O(S)`, `O(T)`, `A_S`, `A_T`, their orthogonal groups and induced discriminant maps (`categories/lattices.py`, `categories/lattice_morphisms.py`, `categories/modules/framed/formed/discriminant_modules.py`); verify their complete owned map contracts when consuming them.
  Conjugation and restriction use group morphism composition.
  `lattice-glue-stabilizers` supplies the compatible integral extension and depends on `pullbacks-in-every-category`, `images-of-subgroups-and-predicate-subsets` and `finite-index-subgroup-generators`. Source presence is not runtime acceptance.
  **Computation and closure:** from exact generators and actions of `P_S` and `G_X`, construct `H=a(P_S)`, `K=b^-1(H)`, `N=ker(a)`, lift generators of `K`, and obtain pullback generators `(n,1)` and `(s_i,t_i)` through the general image, preimage, Schreier and lift operations.
  Retain `1 -> N -> Aut(X) -> K -> 1`, conjugation and power relations when a presentation is available.
  For rank at least three, construct `ob_X=e_S^+ compose b`, `A_2=im(ob_X)` and the exact sequence ending in `G_X -> A_2 -> 1`; identify `N` with the symplectic subgroup and with the stable positive-cone group modulo `W(S)`. Prove all identifications before admitting leaf-agnostic assertions in `lean-cas-dsl`. Include a cited example with nontrivial kernel and an elliptic Picard-rank-two example where Proposition 3.10 gives injectivity.
  Exact stabilizer input, finite discriminant computation, cohomological automorphisms and explicit geometric formulas remain distinct outputs; research any route claimed from geometric equations to exact stabilizer generators.

- [ ] **`k3-families-on-threefolds`**. **Needs:** `k3-surfaces-and-cohomology`, `pullbacks-in-every-category`. **Owner and delta:** a K3 family is a morphism `pi: X -> B`. Its smooth proper restriction has K3 geometric fibres.
  A family over a smooth curve has a three-dimensional total space.
  Construct fibres by base change, with their inclusion squares; retain the base, total space, projection, smooth locus and any relative polarization.
  Present a fibration with singular fibres by its full morphism and its smooth restriction, with the singular fibres retained separately.
  **Relative mathematics:** on the complex smooth locus, expose `R^2 pi_* ZZ`, its pairing, Hodge filtration, monodromy and local period maps through their shared formal owners.
  Track Picard-rank jumps fibrewise.
  Develop the geometry and Hodge-theory routes under the hypotheses fixed in `k3-hodge-and-partner-foundations`; use existing scheme-family and cohomology constructions.
  **Closure specimens:** the product `S x B -> B` recovers `S` in each fibre.
  A non-isotrivial quartic pencil, after resolving its base locus, supplies a threefold over `P^1`, its smooth open base and singular fibres.
  Demonstrate fibre extraction, pullback along a base morphism and a cited nonconstant period or monodromy calculation.
  Source and prove the expected behaviour on the formal side before selecting realizations.

- [ ] **`k3-fourier-mukai-partner-count`**. **Needs:** `k3-surfaces-and-cohomology`, `genera-present-their-formalization`, `images-of-subgroups-and-predicate-subsets`, `hodge-isometry-subgroup-computation`. **Mathematical contract:** for a complex projective K3 surface `X`, let `S = NS(X)`, `T = T_X`, and `G = O_Hdg(T)`. Count isomorphism classes of untwisted Fourier–Mukai partners, including `X`. For representatives `S_i` of the genus of `S`, set `A_i = S_i^vee/S_i` with quadratic form `q_i`, and choose an anti-isometry `alpha_i: A_T -> A_i`. Write `rho_i` and `rho_T` for the discriminant actions.
  The finite computation is

  ```math
  |FM(X)| = \sum_{[S_i]\in\mathcal G(S)}
  \left|\rho_i(O(S_i))\backslash O(A_i,q_i)/
  \bigl(\alpha_i\rho_T(G)\alpha_i^{-1}\bigr)\right|.
  ```

  Each summand counts partners with Néron–Severi lattice isometric to `S_i` [Hosono–Lian–Oguiso–Yau, Theorem 2.3](https://arxiv.org/html/math/0202014#S2.Thmtheorem2.3). **Owner and delta:** compose genus representatives, discriminant actions, subgroup images and double-coset sets at their shared formal owners.
  Return the total and a decomposition indexed by genus classes, retaining the finite groups, maps and double-coset representatives.
  Establish independence from representative and anti-isometry choices.
  Research maintained exact genus enumeration, orthogonal-image and finite-group double-coset operations.
  Establish the full image on each side; exact counting requires all genus classes and the actual Hodge subgroup.
  If an input is unavailable, identify the unmet computation at its owner.
  **Closure specimens:** an elliptic K3 with section has count one, via `NS(X) = U + N` and discriminant-action surjectivity.
  Picard-rank-one surfaces with `NS(X) = <2>` and `<12>` have counts one and two, respectively [same source, Corollary 2.7(3)–(4)]. Include a cited example with several genus classes and verify each summand independently in `lean-cas-dsl`. These assertions are fixed before realization work.
  Operational closure includes the public call from a K3 surface and access to its per-class count.

- [ ] **`k3-brauer-groups-and-classes`**. **Needs:** `k3-surfaces-and-cohomology`, `pontryagin-duality`. **Owner and delta:** expose the Brauer group and its elements through the shared cohomological owner.
  Implement the canonical K3 identification `Br(X) = Hom(T(X), QQ/ZZ)` and, for `n >= 1`, `Br(X)[n] = Hom(T(X), ZZ/n)`, using `1 mod n -> 1/n mod ZZ`. A choice of basis gives `Br(X)[n] ≅ (ZZ/n)^(22-rho(X))`. Source: Meinsma–Shinder, §2.3, equations (2.6)–(2.7); apply the hypotheses resolved by `k3-hodge-and-partner-foundations`. **Operations:** construct and evaluate exact characters, add classes, compute their orders, construct torsion subgroups with inclusions, and form `ker(alpha) -> T(X)` as an integral Hodge sublattice.
  Keep the infinite torsion group available as an object; finite torsion operations use finite group owners.
  Transport a class contravariantly along the induced transcendental-lattice map.
  Track basis changes and the difference between order dividing `n` and order exactly `n`. **Closure specimens:** for Picard rank 20, the 2-torsion group has order four; the 1-torsion group is trivial.
  An exact character of order three has a kernel of index three.
  Verify character evaluation, addition, order and kernel inclusion on a nonzero class, with expectations proved independently in `lean-cas-dsl`. Include a complex elliptic K3 with section through the same surface interface.

- [ ] **`k3-mukai-lattices-and-vectors`**. **Needs:** `k3-surfaces-and-cohomology`. **Owner and delta:** construct the Mukai lattice `H^0(X, ZZ) + H^2(X, ZZ) + H^4(X, ZZ)` with its weight-two Hodge structure, and the algebraic sublattice `N(X) = ZZ + NS(X) + ZZ`. Its pairing is `(r,D,s)·(r',D',s') = D·D' - r s' - r' s`. Form Mukai vectors of sheaves by `v(E) = ch(E) sqrt(td(X))`; expose the degree components and their inclusions.
  Source and formalize the pairing and characteristic-class conventions before wiring a realization.
  **Operations:** primitive and isotropic vectors, square, orthogonal complement, and divisibility in the algebraic lattice.
  For `v=(r,D,s)`, compute `div_N(v) = gcd(r,s,{D·E : E in NS(X)})` through the pairing ideal; retain the ambient lattice.
  For primitive isotropic `v`, construct `v^perp/ZZ v` in the full Mukai lattice with its quotient pairing and Hodge structure.
  This feeds the cohomology of the sheaf-moduli surface through the applicable Mukai theorem.
  **Closure specimens:** the skyscraper sheaf of a point has vector `(0,0,1)` and its ideal sheaf has vector `(1,0,0)`. In `NS(X)=ZZ H`, `H^2=18`, the vector `(3,H,3)` is primitive, isotropic and has algebraic divisibility three.
  Establish all values on the formal side, including a change of presentation and the quotient maps.

- [ ] **`k3-sheaf-moduli-and-caldararu-classes`**. **Needs:** `k3-mukai-lattices-and-vectors`, `k3-brauer-groups-and-classes`. **Owner and delta:** construct `M_H(v)` from a K3 surface, a primitive isotropic algebraic Mukai vector, and a `v`-generic polarization, retaining the stability condition and nonemptiness hypothesis.
  Present the moduli functor and its universal-family obstruction through the formal sheaf-moduli owner.
  Construct the resulting K3 surface, its cohomology identification, and the Brauer class `alpha in Br(M)` of order `t=div_N(v)`. **Maps:** retain the Hodge embedding and exact sequence `0 -> T(X) -> T(M) -> ZZ/t -> 0`, with the final map given by `alpha`. Construct the quotient inclusion `T(M)/T(X) -> A_T(X)` and the image `w` of the distinguished generator that maps to `1/t`. This is the Căldăraru class; it generates the isotropic subgroup defining the overlattice.
  Under the canonical discriminant anti-isometry to `A_NS(X)`, compute `w` as `-D/t` [Meinsma–Shinder, §2.3 and Lemma 2.8]. Retain the actual element, subgroup, overlattice and maps.
  Derive the sign from the chosen obstruction convention and use it consistently for the twisted universal family.
  **Closure:** compute `alpha`, `w` and the overlattice from geometric/moduli input, and reconstruct the lattice inclusion from `w` using the shared overlattice operation.
  The fine case has `t=1`, zero obstruction and zero Căldăraru class.
  Use the ideal-sheaf moduli of one point as this specimen.
  For a non-fine specimen, establish nonemptiness and a generic polarization for `(3,H,3)` on a degree-18 Picard-rank-one K3 from a cited theorem; then compute an order-three obstruction and distinguish `-H/3` from `H/3`. Fix the expectations in `lean-cas-dsl` before realization work.
  Survey maintained sheaf-moduli and exact lattice operations; report each unsupported computation at its owner.

- [ ] **`discriminant-lagrangian-elements-and-subsets`**. **Needs:** `k3-hodge-and-partner-foundations`, `terminal-session`. **Owner and delta:** for `Lambda_(d,t)` with Gram form `[[0,t],[t,2d]]`, `t>0`, form its discriminant quadratic module `A_(d,t)`. Construct the subset of isotropic elements of order `t`, the set of cyclic isotropic subgroups of order `t`, and the map `x -> <x>`. These are the Lagrangian elements and subgroups of [Meinsma–Shinder, Definition 3.5](https://arxiv.org/html/2303.16638v3#S3.Thmtheorem3.5). Retain their inclusions and the actions induced by discriminant isometries.
  **Existing owner:** `categories/modules/framed/formed/discriminant_modules.py` already constructs general Lagrangian subgroups by isotropy and `|H|^2=|A|`. Add the paper's cyclic refinement through that owner and expose its generator subset.
  For a general nondegenerate finite quadratic module, state the formal domain of the refinement and its relation to `H=H^perp`. Preserve the distinction between an element, its generated subgroup, the subset of all such elements, and the set of subgroups.
  A Căldăraru class from the preceding node is isotropic; the Lagrangian condition requires the additional order hypothesis.
  **Closure specimens:** implement enumeration, cardinality and group orbits through existing finite-group and subset constructions.
  Proposition 3.6 gives `|L(A_(d,t))|=2^omega(gcd(d,t))` and `|L_tilde(A_(d,t))|=phi(t) |L(A_(d,t))|`, where `omega(1)=0`. Check `(d,t)=(0,3)` and `(1,2)`, including every subgroup's generators and the fibres of `x -> <x>`. Add an independently proved finite quadratic-module example with a noncyclic Lagrangian subgroup to distinguish the general operation from this cyclic refinement.
  Keep all expectations on the formal acceptance side.

- [ ] **`extended-mathematics-session`**. **Needs:** `higher-rank-integral-lattice-representation`, `definite-representation-exceptions`, `orthogonal-groups-of-direct-sums`, `lattice-glue-stabilizers`, `group-exact-sequences-and-homology`, `coxeter-complexes-and-buildings`, `modular-forms-and-hecke-algebras`, `complex-realization-is-a-functor`, `complete-intersection-hodge-structure`, `geometric-cards-store-betti-numbers`, `satake-diagrams-present-real-forms`, `genera-present-their-formalization`, `k3-families-on-threefolds`, `k3-fourier-mukai-partner-count`, `k3-automorphisms-by-torelli`, `k3-sheaf-moduli-and-caldararu-classes`, `discriminant-lagrangian-elements-and-subsets`. **Owner and delta:** exercise every required M4 construction and its maps together with the frozen core, through the public session and applicable research notebook.
  Extend the API reference and meaningful-method denominator with the new contracts.
  Run the distinguishing specimens retained in each feature node, including its full hypotheses and computational regimes.
  **Acceptance:** required feature specimens and the retained suite pass, meaningful-method coverage remains above 90 percent, and ordinary workflows preserve their previous capability.
  Repair shared owners before extending dependent consumers.
  An unresolved engine-ownership ruling keeps its required construction and this node open; it does not reopen the earlier usable-core milestone.

## M5 — Optional research extensions

These consumers follow required acceptance and never block it.
Each extension retains the frozen contracts or explicitly revises and re-proves the affected architectural boundary.

- [ ] **`optional-framed-manifolds`**. **Needs:** `extended-mathematics-session`, `optional-manifold-tangent-bundles`. **Goal:** the framed manifolds of `CAT-29`: a smooth manifold with a length-0 resolution of its tangent bundle by trivial bundles, i.e. a trivialization of `TX` (nLab *framed manifold*; the `G = {e}` G-structure), with stable framings as trivializations of `TX + R^k` and `n`-framings as trivializations of `TX + R^(n - dim X)`. Specimens: `S^1` and a Lie group framed by left-invariant vector fields; `S^2` not framable and stably framable.

- [ ] **`optional-brauer-manin-obstructions`**. **Needs:** `extended-mathematics-session`. **Goal:** the Brauer--Manin pairing `X(A_k) x Br(X) -> Q/Z` and the obstruction sets for rational and integral points of varieties over a number field `k`, with the cases where the obstruction is computable or is the only one.
  Tori and their torsors (Sansuc).
  Homogeneous spaces of connected linear groups with connected or abelian stabilizers (Borovoi).
  Integral points on spin-group homogeneous spaces, including the rank-3 spinor exceptions of `higher-rank-integral-lattice-representation` (Colliot-Thelene--Xu; Borovoi--Demarche).
  Supersolvable finite stabilizers (Harpaz--Wittenberg).
  Abelian varieties, where the obstruction agrees with Sha (Manin).
  Cite each theorem from its source.
  **Construction rule:** nothing here is implemented ad hoc.
  Every notion used to state or compute these results is an owned construction in the preamble, and this node is exploded into its prerequisite DAG before any leaf is built (`DEV-56`, *A missing foundation parks the work that found it*). The expected prerequisites, to be confirmed by that trace: `G_K`-modules and Galois representations; étale cohomology specializing to Galois and group cohomology; categories of algebraic groups and their theory, with connectedness, commutativity, reductivity and simple connectedness decided or theorem-backed; tori with their character and cocharacter lattices as Galois lattices; torsors and principal `G`-bundles; homogeneous spaces and stabilizers in general; Tate--Shafarevich groups; symmetric spaces and basic Shimura-variety machinery; abelian varieties with elliptic curves as a specialization, their cohomology with its structures, torsion subgroups and Tate modules; the Brauer group of a scheme.
  **Specimens:** the Iskovskikh conic bundle, or the Cassels--Guy cubic, failing the Hasse principle through a Brauer class; an integral spinor-exceptional example taken from Colliot-Thelene--Xu, which has local points everywhere and fails only through the integral Brauer--Manin obstruction.

- [ ] **`optional-manifold-tangent-bundles`**. **Needs:** `extended-mathematics-session`. **Goal:** the tangent bundle of an object of `SmoothManifolds` (`categories/manifolds.py`) as an owned vector bundle, with its module of sections `Der(C^oo(M))`, realized through SageManifolds' tangent bundle privately.
  Specimen: `TS^1` trivial of rank 1.

- [ ] **`optional-random-lattices-of-given-invariants`**. **Needs:** `extended-mathematics-session`. **Goal:** random lattices in `Lattices(ZZ)` with a prescribed signature, determinant or rank, built as a random `SL(n, ZZ)` congruence `A^T G A` of a diagonal Gram matrix with Sage's randomness scoped by `seed()`, returning owned lattices, not matrices; and a random isotropic subgroup of a discriminant module (`categories/modules/framed/formed/discriminant_modules.py`, next to `isotropic_subgroups`), feeding `overlattice`. Prior art and its tests: `archives/random-lattice-constructors/`. State the limit: congruence of a diagonal form reaches only odd unimodular lattices, so a random lattice within a genus needs a different construction.

- [ ] **`optional-moduli-of-stable-curves`**. **Needs:** `extended-mathematics-session`. **Goal:** the moduli of stable pointed curves over the owned scheme categories.
  The category of stable graphs of type `(g, n)` with contractions and automorphisms, the stratification of `Mbar_{g,n}` by dual graphs, and charts for `M_{0,n}`, `Mbar_{0,n}`, `M_{1,n}`, `M_{2,n}`. The cited values (Harris-Morrison, Arbarello-Cornalba, Chan) become rows of `tests/test_known_mathematics.sage` with their citations.
  Prior art: `archives/dm-moduli-spike/`.

- [ ] **`optional-sage-categories-property-layer`**. **Needs:** `extended-mathematics-session`. **Goal:** rebuild the preamble's category machinery on the kernel and `Cat` core of `sage-categories` (github.com/dzackgarza/sage-categories), starting with its property layer.
  Use the [constructor integration boundary](docs/constructor-architecture.md) and inspect the chosen core revision's live public contracts before rewriting leaves.
  The earlier snapshot below is historical context.
  The rack inspection at `5867543f` includes `03f6a1fd`'s constructor-owner repair through nested property narrowings, selected-functor initialization and identity-functor implementation registration; consume those mechanisms rather than recreating them in research.
  Select a published full SHA under the core repository's consumer policy before changing the dependency.
  Retain generic binding, initialization, collision handling and shared constructor discovery in the core, with downstream mathematical specimens exercising the preserved data and maps.
  The core abstracts the Python and Sage class machinery so that leaves are mathematics and backend CAS wiring; mathematics it lacks (resolutions, chain complexes, lattices, forms, number fields) is leaves to write on it.
  State of its code at `21041b20` (2026-09-25):

  - leaves are isolated from the kernel: none of its 54 leaf files under `algebra/`, `geometry/`, `sets/`, `order/` (13,512 lines) imports `kernel` or `cat_kernel`, and one refers to Sage's category machinery; they import `cat` (221 imports, of which 28 name private helpers, mostly `_firewall`);

  - leaf code states constructions by their universal properties: `algebra/free_modules.py` builds the biproduct of modules from the limit and colimit of a discrete diagram in abelian groups and the module action as the lift of a cone;

  - axioms require a membership predicate, intersections are pullbacks (`cat/properties.py`, `cat_kernel/axioms.py`), hom objects are owned categories, and a public name defined by two incomparable owners raises `SemanticCollisionError` (`kernel/compiler.py`), so the preamble's failures from Sage joins, meets, `Sets()` hom categories and shadowed methods do not arise;

  - coercion is explicit: elements of two different objects never combine (`_combine` in `cat/structured_objects.py` asserts one owner), and no map is applied implicitly.
    This is a design choice, not a gap: combining elements of different objects needs a morphism, which is data except where it is unique (`ZZ -> R`, `ZZ` being initial), and writing `QQ(1) + QQ(1/2)` states it.
    Scalar actions (`2 * x` for an element of an abelian group or module) are structure, not coercion.
    The delta is the failure: it says only that the points belong to different objects, where it should name the morphisms available between them.
    The replaced preamble machinery is `owned_category.py`, `owned_category_bases.py`, `refine.py` and `categories/abstract_categories/` (about 12,800 of 156,500 lines); every mathematical category is re-declared through `structure_functors`, `ObjectType` and `Axiom`. **First specimen:** `ZZ` and `QQ` as objects of `Modules(ZZ)`, `QQ` refused by `Modules(ZZ).FinitelyGenerated()`, `QQ(1) + QQ(1/2) == QQ(3/2)`, and `ZZ(1) + QQ(1/2)` refused with an error naming the ring morphism `ZZ -> QQ`.

- [ ] **`optional-database`**. **Needs:** `extended-mathematics-session`. Add a database/classification example when it supplies data needed by research: LMFDB, curve/field databases, OEIS, GRDB, Kreuzer--Skarke or Fanography.
  **Goal:** Add a research database adapter only for a concrete mathematical query whose data materially benefits a live research workflow.
  Select a concrete mathematical query before provisioning an adapter.

- [ ] **`optional-engine`**. **Needs:** `extended-mathematics-session`. Extend private engine integrations when a named construction benefits: Sage/Singular for local and polynomial algebra, libGAP for group actions, persistent `sage-julia-bridge` for OSCAR/Hecke, optional Macaulay2 for its exact algebra strengths, and `sage-indefinite-port` for the indefinite and Lorentzian lattice algorithms.
  **Goal:** Extend private CAS/engine integrations only for a named mathematical construction that benefits from that engine, returning owned objects and maps at the public boundary.
  Maxima stays within its symbolic-calculus domain.
  **Decision:** search existing interfaces first; provision only the needed dependency; put reusable codecs and bridge defects at their actual owner.
  Mathematical outputs always return as owned objects and maps.
  An integration required by an item above is part of that required item, not this optional list.
  Only additional research capabilities with no required consumer belong here; moving a dependency here does not unblock or complete its consumer.
