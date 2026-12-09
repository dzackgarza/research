# Gap units from the lattice-research absorption audits 1–10

Each unit is one bullet: an id, the unit, its source in the retired tree or the provenance copy, and the audits that reported it. A unit that several audits reported appears once. A disagreement between audits is stated in the bullet.


## Destination corrections (these govern where a bullet below says otherwise)

| Units | Destination and form |
| --- | --- |
| U-f-1 to U-f-9 (fixtures and oracles for indefinite lattices) | Items in cas-dsl#8, as specimens. sage-indefinite-port is a leaf and receives no expected values from this feature |
| U-f-10 (the port's build needs `boost/archive/tmpdir.hpp`) | sage-indefinite-port's build documentation, after the build is checked |
| U-f-11, U-f-12 (OSCAR findings) | sage-extensions `TRAPS.md`, engine-finding form (probe first) |
| U-b-14, U-b-15, U-b-16, U-b-18, U-b-19, U-b-22 (open API questions) | Items in the sage-extensions issue tree; no rule is written in `CONTRIBUTING.md` |
| U-b-2 (finite constant projective rank over a Dedekind domain) | lean-categories request under #102 |
| Added unit U-a-110: Sage's `IntegerLattice` LLL-reduces its basis by default (audit 5, part F) | sage-extensions `TRAPS.md`, probe first |
| Added unit U-n-11: `references/literature/lattice-research/vinberg1975arithmetical.md` holds Vinberg 1967 (`Vin67`), audit 7 | The file is renamed to `vinberg1967discrete.md` in the move of FR-011, and its README row corrected |
| Added unit U-o-28: research#924 body links the provenance copy on `main` and says to reuse it | Re-pointed with the other issues |
| U-h-5 | A comment on research#915, with the two statements and their source locators |
| U-h-7, U-h-8 | `writing/coble/annotated-bibliography.md` |
| U-h-11, U-h-19 | `writing/coble/coble-surfaces/rational-sextic-calculations.md` (U-h-11) and `writing/coble/coble-moduli/coble-surface-structure-and-classification.md` (U-h-19) |
| U-h-12 (fourth ten-nodal sextic; unverified claims that need a computed certificate) | An item in cas-dsl#9, as a specimen whose values are the source's claims without a ground. Nothing is written in `writing/` |
| U-h-13, U-h-14, U-h-15 (claims whose only source is a retired test file) | Items in cas-dsl#8, as specimens whose values are the source's claims without a ground |
| U-h-16 | `writing/lattice-theory/classification/two-elementary-lattices.md`, and an item in cas-dsl#8 |
| U-h-17, U-h-18 | `writing/coble/coble-moduli/coble-surface-structure-and-classification.md` |
| U-h-20 (unverified identification of Sterk's group) | `writing/open-questions.md` |
| U-h-21 | `writing/lattice-theory/arithmetic/spinor-norm.md` |
| U-h-32 | `writing/lattice-theory/unimodular-splittings-and-isotropic-orbits.md` |
| U-h-34 | `writing/lattice-theory/Isometries-and-Arithmetic-Invariants.md`, stated with its proof |
| U-h-35, U-h-36 | `writing/lattice-theory/basic-invariants.md`, stated with the proof (U-h-36) or the two conventions side by side (U-h-35) |
| U-h-37, U-h-38 | `writing/lattice-theory/discriminant-forms-and-genus.md`, stated with its proof |
| U-i-1 | `writing/open-questions.md` |
| U-j-2, U-j-3 (method surfaces and module files that `docs/sage-inventory` lacks) | One issue item under research#46 that names the generator gap and lists the facts. The generator reads tracked audit data that this feature cannot regenerate |
| U-l-57 (rekeying rule for retired citation keys) | Applied in the writing run of section (h); it is not a Zotero item |
| U-n-6 | Only the `writing/` name is checked against the work; the retired bib copy is deleted |
| U-e-178 | The source's depth-2 claim is about ℚ[x,y] localized at (x,y), not ℤ[x] localized at (2) (a discrete valuation ring, depth 1). The item is posted for the correct ring |
| U-c-1 | Adds the scale ideal and the norm ideal as operations. The meaning of the existing name `scale()` is U-b-6 |
| U-c-5, general case | The centralizer in Aut_C(A) for a general category is a lean-categories request, posted with section (d) under "New issue: categories" |
| U-d-15 | A new lean-categories issue (Ore localization), not a comment on #102 |
| U-a-7, U-a-10, defect parts (a defect in active sage-extensions code, for example the inverted meet and join names in `cat.py`) | The defect part is an item in the sage-extensions issue tree; the Sage fact stays a `TRAPS.md` row |
| Added unit U-e-276: the torsion form on ℤ/2 × ℤ/4 with Gram [[0,¼],[¼,0]] of the retired `torsion_bilinear_modules.py` is ill-posed (2·¼ ∉ ℤ) | A correction item in cas-dsl#8 |
| Added unit U-e-277: the lift-and-project section on U(2) of the same file has a wrong source value | A correction item in cas-dsl#8, with the value computed by hand from the definition and the computation shown |
| Added unit U-a-111: the signature-only Sage rows of audit 5 part F (about 25 methods of the modules, algebras and tensor inventories) | sage-extensions `TRAPS.md`: each method is probed, and each probe result is one row (command, specimen, version, measured result), whether or not the behaviour is surprising |
| Added unit U-a-112: the "concrete-parent extras" of audit 5 (sets inventory) | Same form as U-a-111 |
| U-m-2, U-m-11, U-m-12 (deletion of vault legacy cards) | Done in the deletion task, after every unit that reads those cards is placed |
| U-m-27 | A writing run of its own in `/home/dzack/ai` |


## Legend

**Source roots**

| Short | Path |
|---|---|
| `M/` | `/home/dzack/gitclones/lattice-research/` (retired tree) |
| `P/` | `/home/dzack/research/archives/provenance/lattice-research/` (provenance copy) |
| `LL/` | `~/.agent-memory-vault/projects/github.com__dzackgarza__research/references/legacy-lattice-research/skills/` (vault copies of retired skill files; these cards are themselves due for deletion, U-m-11) |
| `CARD/` | `~/.agent-memory-vault/projects/github.com__dzackgarza__research/plans/features/FEATURE-CATEGORY-SPECS-AND-SAGE-SURFACES/specs/` (the 11 SPEC-MAPPING cards) |
| `VR/`, `VG/`, `VC/` | vault project `github.com__dzackgarza__research/`, vault `global/`, vault project `github.com__dzackgarza__category-specs/` |
| `SE/` | `/home/dzack/gitclones/sage-extensions/src/sage_extensions/categories/` |
| `LC/` | `/home/dzack/.local/share/docker/volumes/sage-repos/_data/lean-categories/LeanCategories/` |
| `W/` | `/home/dzack/research/writing/` |
| `PORT/` | `/home/dzack/gitclones/sage-indefinite-port/` |
| `SAGE-INV(x)` | `M/category_specs/x/docs/SAGE_INVENTORY.md` |

**Audits.** `RD` = `/home/dzack/research/.specify/workflows/runs/9d862c67/`.

| Audit | Report | Scope |
|---|---|---|
| A1 | `RD/audit1-5/a1a67c2a2f5fd6971.md` | `M/category_specs/{rings,algebras,forms,lattices}` |
| A2 | `RD/audit1-5/a6822aad24c49e510.md` | `M/category_specs/{sets,modules,posets,cat,homsets,topological_spaces,tensor_algebra_components}` |
| A3 | `RD/audit1-5/a315788339353c306.md` (workers `a7eaa7346383ec807` sage_spec, `ae28c1194fb551cd7` variety_spec, `a86628a50802cc07d` tests.bak, `af62ac0e481d033a9` src.bak) | `M/tests/sage_spec`, `M/tests/category_specs`, `M/tests.bak`, `M/src.bak`, fixtures, varieties |
| A4 | `RD/audit1-5/af3f300ada1c91e40.md` | `M/theory`, `M/GOAL.md`, sessions |
| A5 | `RD/audit1-5/afddfc3ccd3bbec3a.md` (workers `ac0c917b322f3b274`, `a1f29c44de0a1bfa2`, `aaa7e28c518173053`) | Sage inventories, legacy skills, workstream reports |
| A6 | `RD/audit1-5/a484e4c8e61355209.md`, `RD/audit6/` | the 11 SPEC-MAPPING cards and two more slices; ids T*, S*, L*, R* |
| A7 | `RD/audit7/report.md`, `RD/audit7/` | bibliography and Zotero |
| A8 | `RD/audit1-5/a065289327a7bdfb1.md` | issue texts |
| A9 | `RD/audit9-early-records-deleted-history.md` | `P/early-records`, `P/deleted-history`; ids #1–#37 |
| A10 | `RD/audit10-branches-agents-legacy.md`, `RD/audit10-tables.md` | the rest of `P/`; ids A1–A25, B1–B7, C1–C2, D1–D24, E1–E18, F1–F3 |

No finding below was measured or computed by the audits. Hand checks by an audit are marked as such.

## (a) sage-extensions `TRAPS.md`: Sage behaviour findings

Every unit in this section needs a measured probe in the current container before it becomes a row. Many come from Sage 10.7 records.

**Rings, coercion and categories**

- **U-a-1.** `GF(q)` dispatches to the `prime_modn`, `givaro`, `ntl_gf2e` or `pari_ffelt` implementation according to q. — *Source:* SAGE-INV(rings). — *Audits:* A5.
- **U-a-2.** Completions: `QQ.completion(p, prec)` returns `Qp(p, prec)`; `QQ.completion(infinity, prec)` returns `RealField(prec)`; `ZZ.completion(5,20)` returns `Zp(5,20)`, and the localization ℤ_(5) is `Localization(ZZ,(5,))`, a different object. — *Source:* SAGE-INV(rings); `P/` FEATURE-MODULES-WITH-FORMS-AND-LATTICES cards (A10 slice MWF). — *Audits:* A5; A10 (A21).
- **U-a-3.** A multivariate `PolynomialRing` defaults to the libsingular implementation. — *Source:* SAGE-INV(rings). — *Audits:* A5.
- **U-a-4.** `FractionField(R)` raises `TypeError` unless R is an integral domain (Sage `fraction_field.py:141`, checked by A5 against the 10.10.beta8 source). — *Source:* SAGE-INV(rings). — *Audits:* A5.
- **U-a-5.** Generic `Localization` rejects rings that are not domains; its constructor lives on `IntegralDomains`. — *Source:* `P/` MAPPING-RINGS card (A10 slice SPEC-3). — *Audits:* A10 (A17).
- **U-a-6.** Pushout ranks: AlgebraicExtension 3, Completion 4, QuotientFunctor 4.5, FractionField 5, Polynomial 9, Matrix 10, Vector 10, Subspace 11. The retired value 7 for QuotientFunctor is wrong (A5 checked the 10.10.beta8 source). — *Source:* SAGE-INV(rings). — *Audits:* A5.
- **U-a-7.** `ConstructionFunctor` (`sage.categories.pushout`) has `pushout`, `merge`, `commutes`, `expand` and `common_base`; `FunctorialConstructionCategory` has none of them. Sage-extensions uses the latter in `functors/linear_constructions.py`. — *Source:* SAGE-INV(cat). — *Audits:* A5.
- **U-a-8.** `Functor.__call__` dispatches to `_apply_functor` or `_apply_functor_to_morphism` and checks the codomain; the `ForgetfulFunctor` and `IdentityFunctor` constructors. — *Source:* SAGE-INV(cat). — *Audits:* A5.
- **U-a-9.** `_subcategory_hook_` is the fast path of subcategory tests. — *Source:* SAGE-INV(cat). — *Audits:* A5.
- **U-a-10.** Category meet and join: `Category.meet([])` raises `ValueError`; the empty join is `Objects()`; Sage has no `EmptyCategory`; the meet of categories is not a lower bound in the subcategory order. The owned meet and join names in sage-extensions are inverted (`SE/abstract_categories/cat.py:1152-1188`). — *Source:* SAGE-INV(cat); `CARD/` cat mapping; `M/category_specs/cat/` (A2, empty meet at `cat.py:1927`). — *Audits:* A2; A5; A6 (T3); A10 (A7).
- **U-a-11.** A category instance C, as an object, has `C.category() == Objects()`. — *Source:* SAGE-INV(cat). — *Audits:* A5.
- **U-a-12.** Homsets: Sage has no `Rings.Homsets`, and ring homsets come from lower supercategories; `RingHomset.zero()` is valid only when the codomain is the zero ring; there is no AlgebraHomset, so algebra homomorphisms fall through to the ring homset; there is no generic Autset or Endset, and taking an identity there raises `TypeError`; `Homset.reversed()` is neither an opposite nor an inverse; there is no `TopologicalSpaces.Homsets`; poset homsets fall back to `HomsetsOf`; `Homsets()` has supercategory `Sets()` and `Homsets().Endset()` adds `Monoids()`; `Modules(R).Homsets().Endset.extra_super_categories()` is `MagmaticAlgebras(R)`. — *Source:* SAGE-INV(homsets), SAGE-INV(rings); `CARD/` homsets mapping; `P/` CS-B, SPEC-3, SPEC-5 cards. — *Audits:* A5; A6 (T2, T17); A10 (A8).
- **U-a-13.** Quotient rings: `Rings.__truediv__` refuses `R/I`, so `ZZ/2` raises `TypeError`; `ZZ.quotient(2*ZZ)` returns `IntegerModRing(2)` and bypasses the refined-category methods; `IntegerModRing(n)` and `QmodnZ(n)` are not in `Modules(ZZ)`. — *Source:* SAGE-INV(rings); `P/` SPEC-2 and MWF cards. — *Audits:* A5; A10 (A16, A21).
- **U-a-14.** `R.free_module(base)` with `base ≠ R` raises `NotImplementedError`. — *Source:* SAGE-INV(rings). — *Audits:* A5.
- **U-a-15.** `R^n` is `FreeModule`, `R^(m,n)` is `MatrixSpace`, and `MatrixSpace(row_keys, column_keys)` returns a Hom (the fact behind `SE/sets/set_categories.py:4996`). — *Source:* SAGE-INV(rings). — *Audits:* A5.
- **U-a-16.** Multivariate polynomial ring parents have no `free_module` or `vector_space`. — *Source:* SAGE-INV(rings). — *Audits:* A5.
- **U-a-17.** Ideals: `Ideal_generic` leaves `_contains_`, `primary_decomposition`, `associated_primes`, `minimal_associated_primes` and `absolute_norm` unimplemented; `Ideal_pid` has no `_refine_category_`. — *Source:* SAGE-INV(rings); `P/` CS-A card. — *Audits:* A5; A10 (A5).
- **U-a-18.** Generic `free_resolution` and `graded_free_resolution` work for principal ideals only. — *Source:* SAGE-INV(rings); `P/` SPEC-2 card. — *Audits:* A5; A10 (A16).
- **U-a-19.** The ℤ-module of an ideal of an order is `O.free_module().submodule(span)`, and its norm is the index. — *Source:* SAGE-INV(rings). — *Audits:* A5.
- **U-a-20.** `S.algebra(R)` builds a `CombinatorialFreeModule`, not a free algebra; it refuses an object that is both an additive and a multiplicative semigroup unless `category=` chooses one; `Sets().example().algebra(QQ)` is not in `Algebras(QQ)`. A10 classes the mathematical statement as absorbed at `lean-categories/FOUNDATIONS.md:8302-8310`; the Sage behaviour is recorded nowhere. — *Source:* SAGE-INV(algebras), SAGE-INV(sets); `CARD/` sets mapping. — *Audits:* A5; A6 (T5).
- **U-a-21.** `CombinatorialFreeModule`: with `category=AlgebrasWithBasis` it becomes an algebra; its category is upgraded when the key set is finite; its keyword arguments are print options. — *Source:* SAGE-INV(modules), SAGE-INV(algebras); `P/` SPEC-2 card. — *Audits:* A5; A10 (A16).
- **U-a-22.** `FreeAlgebra` has a letterplace implementation. — *Source:* SAGE-INV(algebras). — *Audits:* A5.
- **U-a-23.** `RR is RealField(53)` is True; `RDF is RealField(53)` and `CDF is ComplexField(53)` are False. — *Source:* `P/` MAPPING-RINGS card. — *Audits:* A10 (A17).
- **U-a-24.** `Algebras.ParentMethods.characteristic()` returns the characteristic of the base ring. This is false over a base that is not a field: the ℤ-algebra ℤ/2 has characteristic 2. — *Source:* `P/` MAPPING-ALGEBRAS card. — *Audits:* A10 (A17).
- **U-a-25.** `FiniteDimensionalAlgebra(k, table)` defaults to a magmatic algebra. — *Source:* `P/` MAPPING-ALGEBRAS card. — *Audits:* A10 (A17).
- **U-a-26.** `has_standard_involution` is a quaternion-algebra notion, but Sage exposes it on all algebras. The rejection of the surface is U-b-28. — *Source:* `P/` CS-A, SPEC-2 row 59, SPEC-3 cards. — *Audits:* A10 (A3).
- **U-a-27.** `section()` is not a generic ring-morphism method. — *Source:* `CARD/` rings mapping. — *Audits:* A6 (T22); A10 (A17).
- **U-a-28.** Generic Sage functors carry no invertibility certificate. A10 slice CS-A row 47 treats the mathematical side as superseded by `LC/Catalogue/Registry/Semantic.lean:2725`. — *Source:* `P/` CS-B, SPEC-4 cards. — *Audits:* A10 (A10).
- **U-a-29.** `echelon_form(transformation=True)` is ignored by some matrix backends (`matrix2.pyx:8466`). — *Source:* `P/` CS-C card. — *Audits:* A10 (A11).
- **U-a-30.** Exact algebraic coordinates: store an algebraic coordinate as `QQbar.polynomial_root(AA.common_polynomial(minpoly), RIF interval)`; render it through `number_field_elements_from_algebraics(minimal=True, embedded=True)` and `sage_input`. — *Source:* `P/early-records/audit/task1_1_exact_coordinate_note.md:10-42`; `P/deleted-history/computations/coble_geometry.sage:156, :181`. — *Audits:* A9 (#31).
- **U-a-31.** I-adic completion, Sage side: the behaviour of the completion facts in U-d-26, for example `Integers(1).is_zero()`. — *Source:* `P/` QC feature cards. — *Audits:* A10 (A25).
- **U-a-32.** Abstract methods: `abc.abstractmethod` is not enforced through the Sage category MRO, and an unmet method returns `None` (example `A_2.inclusion_morphism()`). sage-extensions `AGENTS.md:1314-1320` states the rule but not the Sage behaviour. — *Source:* `P/` top-level and reports files (A10 slice MISC). — *Audits:* A10 (A20).
- **U-a-33.** Category machinery: a `LazyImport` placeholder in `_base_category_class_and_axiom` breaks the CategoryWithAxiom class-identity check, and `SE/../owned_category_bases.py:268` still reads that attribute; a failed `_refine_category_` mutates shared unique parents, so later refinements fail with an order-dependent MRO error. — *Source:* `P/` PLAN-SAGE-SURFACE-CONSTRUCTOR-ADMISSION cards (A10 slice CS-D). — *Audits:* A10 (A22).
- **U-a-34.** Homset construction: build a custom homset with the object category, not the homset category; build torsion and discriminant homomorphisms through `FGP_Module_class._hom_from_smith`. — *Source:* `P/deleted-history/theory/…/lattice_redesign_corrections_spec.md:166`; plan :795. — *Audits:* A9 (#34).
- **U-a-35.** Import failure: in the retired miniforge Sage 10.7 environment, `sage -python` with a direct `sage.categories` import raised `ImportError: cannot import name Category`. A row only if it reproduces in the current container. — *Source:* 7 `CARD/` cards; `P/` SPEC-1, SPEC-2 rows 3/23, SPEC-3 `ALGEBRAS.md:102`. — *Audits:* A6 (T1); A10 (A1).
- **U-a-36.** Joining a category with the category of a `RealSet` (which carries `TopologicalSpaces()`) into a local `Sets.Topological` axiom category warns "Expecting Sets.Topological to be a subclass of CategoryWithAxiom" (`sage/categories/category.py:2074`). Unreproduced on current sage-extensions. — *Source:* `P/deleted-history/plans/features/…/DECISION-20260505-REALSET-SAGE-TOPOLOGICAL-AXIOM-WARNING.md`; `P/` CS-A, CS-B, CS-C, CS-D, SPEC-5 cards. — *Audits:* A9 (#35); A10 (A2).

**Free modules and module morphisms**

- **U-a-37.** `A + B` of free modules is the span, not the direct sum (Sage `free_module.py:4733-4757`, checked by A5); in particular `M + M` is `M`. — *Source:* SAGE-INV(modules); `P/` MWF cards. — *Audits:* A5; A10 (A21).
- **U-a-38.** `span` requires a PID base. — *Source:* SAGE-INV(modules). — *Audits:* A5.
- **U-a-39.** `FreeModule` factory: `inner_product_matrix=` dispatches to `FreeQuadraticModule` (used at `hyperbolic_lattices.py:642`); `with_basis=None` gives `FiniteRankFreeModule`, which rejects `inner_product_matrix`; an unsupported `with_basis` raises; `FreeModuleFactory` emits a sidedness warning. — *Source:* SAGE-INV(modules); `P/` CS-A card. — *Audits:* A5; A10 (A4).
- **U-a-40.** `quotient_module` works only over fields and ℤ. — *Source:* SAGE-INV(modules). — *Audits:* A5.
- **U-a-41.** `inverse_image` and `lift` need a field or a Hermite form; `lift` and `preimage_representative` return one coset representative; how `inverse_image` is computed. A5 also lists `lift` for CONTRIBUTING (`SE/../CONTRIBUTING.md:4328` states it only for quotient lifts). — *Source:* SAGE-INV(modules). — *Audits:* A5.
- **U-a-42.** `ModulesWithBasis._call_` coerces any object that has `free_module()`. — *Source:* SAGE-INV(modules). — *Audits:* A5.
- **U-a-43.** `ModulesWithBasis(R).is_abelian()` is True exactly when R is a field. — *Source:* SAGE-INV(modules). — *Audits:* A5.
- **U-a-44.** `Graded()` ignores `base_ring`; `Filtered` and `WithBasis` interact in a way that needs care. — *Source:* SAGE-INV(modules). — *Audits:* A5.
- **U-a-45.** Finiteness: `Module_free_ambient` builds its category with `Enumerated().Finite()`; over a finite base ring, `Modules(R).FiniteDimensional()` adds finite-set structure. — *Source:* SAGE-INV(modules); `CARD/` modules mapping. — *Audits:* A5; A6 (T16).
- **U-a-46.** `change_ring` coerces entries; it is not base change of a formed module. A5 lists it for TRAPS or CONTRIBUTING. — *Source:* SAGE-INV(modules). — *Audits:* A5.
- **U-a-47.** `FreeModuleHomspace`: `__call__` takes a matrix, a list of images or a callable; `side='right'` transposes; nonzero maps need coercion; `_matrix_space(side)`; `identity()` exists only on End parents and otherwise points to `natural_map()`; `FreeModuleHomspace` is already in `Modules(ZZ)`. — *Source:* SAGE-INV(modules); `P/` MWF cards. — *Audits:* A5; A10 (A21).
- **U-a-48.** `FreeModuleMorphism` and `MatrixMorphism`: `pushforward(V)` is `restrict_domain(V).image()`; eigen methods reject non-endomorphisms and `side` chooses left or right eigenvectors; `side` is representation data (mixed-side sums normalize to left; kernel and image depend on side); `_richcmp_` and `is_equal_function`; `_call_with_args` passes extra arguments to the codomain element constructor; `BaseIsomorphism1D` gives R ≅ R¹. — *Source:* SAGE-INV(modules). — *Audits:* A5.
- **U-a-49.** Evaluation, coefficientwise addition, composition and the left and right matrix actions are distinct operations on `BinaryQF` and on `FreeModuleMorphism`. — *Source:* `P/` SPEC-4 forms specs. — *Audits:* A10 (A18).
- **U-a-50.** Twelve deprecated predicates: `is_FreeQuadraticModule`, `is_ToricLattice`, `is_ToricLatticeQuotient`, `is_ToricLatticeElement`, `is_FGP_Module`, `test_morphism_0`, `is_FreeModuleHomspace`, `is_FreeModuleMorphism`, `is_MatrixMorphism`, `is_Homset`, `is_Endset`, `is_QuadraticForm`. Also a sage-stubs unit (U-k-5). — *Source:* SAGE-INV(modules), SAGE-INV(homsets), SAGE-INV(lattices). — *Audits:* A5.
- **U-a-51.** `Modules(K)` for a field K returns `VectorSpaces(K)` through `__classcall_private__`; `VectorSpace(R, n)` raises `TypeError` when R is not a field. — *Source:* `CARD/` modules mapping; vault reference cards (A5 part F). — *Audits:* A5; A6 (T15).
- **U-a-52.** Module-with-basis surfaces: the requirements of `QuotientModuleWithBasis`; `SubmoduleWithBasis`; the `ModulesWithBasis` method lists; `trivial_representation` ignores `side`; the sign representation in characteristic 2; `exterior_power(None)` and `exterior_power(0)`. — *Source:* vault reference cards (A5 part F; unused in sage-extensions `src`). — *Audits:* A5.
- **U-a-53.** `FiniteRankFreeModule` morphism predicates; `FreeGradedModule` needs a PID base and has `top_class` and `top_dim`. — *Source:* vault reference cards (A5 part F). — *Audits:* A5.
- **U-a-54.** Ore polynomial rings are univariate only, have no sparse form, use `polcast`, form quotients over fields only, and have their own homspace rules. — *Source:* vault reference cards (A5 part F). — *Audits:* A5.
- **U-a-55.** `SemisimpleAlgebras.radical_basis`; `AlgebrasWithBasis.__invert__`. — *Source:* vault reference cards (A5 part F). — *Audits:* A5.
- **U-a-56.** Absent surfaces: `Modules(R).Autsets`, `NamedModules`, `cell_module`, `free_module_element`. — *Source:* `P/` SPEC-2 card. — *Audits:* A10 (A16).
- **U-a-57.** `FGP_Module` has no `direct_sum`, and `FGP_Morphism` has no `cokernel()`. — *Source:* `P/` CS-B, SPEC-1 (`SPEC:315, 458`), MWF cards. — *Audits:* A10 (A6, A21).

**Tensors**

- **U-a-58.** `TensorFreeModule` has category `Modules(ring).FiniteDimensional().TensorProducts()`; `trace(pos1, pos2)` raises `IndexError` on two slots of the same variance; `contract(*args)` has several overloads; `tensor_rank` of a type-(k,l) tensor is k+l; the rank of T[k,l](M) is (rank M)^(k+l); symmetric and antisymmetric storage. — *Source:* SAGE-INV(tensor_algebra_components); `CARD/` tensor mapping; `P/` MAPPING-TENSOR card. — *Audits:* A5; A6 (T7); A10 (A17).

**Quadratic modules, lattices and forms**

- **U-a-59.** `FreeQuadraticModule` caches on (R, n, M, sparse), dispatches on the category of the base ring, and accepts a form matrix that is not symmetric, nondegenerate, integral or definite. — *Source:* SAGE-INV(lattices); `P/` SPEC-4 forms specs. — *Audits:* A5; A10 (A18).
- **U-a-60.** `FreeQuadraticModule(R, n, M, inner_product_ring=…)` raises `NotImplementedError`. Also a sage-stubs unit (U-k-4). — *Source:* SAGE-INV(lattices); `P/` SPEC-1 row 11 (`SPEC:213`), SPEC-2 card. — *Audits:* A5; A6 (T18); A10 (A13).
- **U-a-61.** `QuadraticSpace` and `InnerProductSpace` reject a base that is not a field. — *Source:* SAGE-INV(lattices); `P/` SPEC-4 forms specs. — *Audits:* A5; A10 (A18).
- **U-a-62.** `FreeQuadraticModule.discriminant()` is (−1)^⌊rank/2⌋·det. The writing convention is U-h-35; the wrong vault statement is U-m-13. — *Source:* SAGE-INV(lattices); `P/` SPEC-1 row 56 (`SPEC:635, 1104`). — *Audits:* A5; A10 (A14).
- **U-a-63.** `IntegralLattice.signature()` returns p − q; `signature_pair()` returns (p, q) (Sage `integer_symmetric.py:838-853`, checked by A5). The naming defect is U-n-1. — *Source:* `LL/…/lattice-interface-style-guide.md:254`. — *Audits:* A5.
- **U-a-64.** The algorithm of `IntegralLattice.local_modification`. — *Source:* SAGE-INV(lattices) (A5 worker `ac0c917b322f3b274` row 9). — *Audits:* A5.
- **U-a-65.** `IntegralLattice._mul_` returns a sublattice for integral data and a span otherwise; it never returns a scaled lattice. — *Source:* SAGE-INV(lattices); `P/` SPEC-1 row 29 (`SPEC:287, 375`). — *Audits:* A5; A10 (A13).
- **U-a-66.** `IntegralLattice.maximal_overlattice(p)` returns the maximal even overlattice. — *Source:* SAGE-INV(lattices). — *Audits:* A5.
- **U-a-67.** Vector enumeration: `_fplll_enumerate`, `enumerate_short_vectors`, `enumerate_close_vectors`. — *Source:* SAGE-INV(lattices). — *Audits:* A5.
- **U-a-68.** `IntegralLattice` accepts several input shapes; `IntegralLatticeDirectSum` and `IntegralLatticeGluing` (gluing through discriminant groups) are not recorded. — *Source:* `P/` SPEC-4 forms specs. — *Audits:* A10 (A18).
- **U-a-69.** `GroupOfIsometries(check=True)` checks each generator; it acts on the right, with the row convention x F xᵀ = F. — *Source:* SAGE-INV(lattices). — *Audits:* A5.
- **U-a-70.** `IntegralLattice.orthogonal_group(gens, is_finite=…)` does not check the `is_finite` claim; the LibGAP matrix-group centralizer requires `is_finite`. — *Source:* `P/` SPEC-1 rows 35b and 51 (`SPEC:381, 473`). — *Audits:* A10 (A13).
- **U-a-71.** `TorsionQuadraticModule(V, W)`: it is a `CachedRepresentation`; `__classcall__` accepts only ℤ with equal ranks and checks symmetry on the cover; `modulus` is the gcd of the pairings of V with W; `modulus_qf` is gcd((w,w), 2·modulus); the values lie in ℚ/modulus·ℤ and ℚ/modulus_qf·ℤ. `SE/modules/framed/formed/torsion_form_modules.py:430` covers only the bilinear case. — *Source:* SAGE-INV(lattices); `CARD/` lattices mapping. — *Audits:* A5; A6 (T19).
- **U-a-72.** `TorsionQuadraticModule.all_submodules` builds every submodule at once; `TQM.genus` and `is_genus(even=True)`. — *Source:* SAGE-INV(lattices). — *Audits:* A5.
- **U-a-73.** `brown_invariant` requires the quadratic values to lie in exactly ℚ/2ℤ. The owned route at `SE/modules/framed/formed/form_modules.py:3969` computes the Gauss sum itself. — *Source:* SAGE-INV(lattices); `P/` SPEC-1 row 41 (`SPEC:397`). — *Audits:* A5; A10 (A13).
- **U-a-74.** Finite quadratic forms: `FqfOrthogonalGroup._preserves_form` checks only the Smith generators; `ActionOnFqf` is a right action; `FqfOrthogonalGroup` has no public orbit or stabilizer method. — *Source:* `P/` SPEC-5 specs. — *Audits:* A10 (A19).
- **U-a-75.** `p_adic_normal_form(G, p)` returns (D, B) with D = B G Bᵀ and does not check that p is prime. Used at `sage_extensions/tensors/_spinor_isometry.py:187` and `torsion_form_modules.py:1606`. — *Source:* `CARD/` lattices mapping. — *Audits:* A6 (T20).
- **U-a-76.** `QuadraticForm` surfaces: `unsafe_initialization`; mutable coefficients and `in_place=True`; `__call__` on a matrix; a zero-dimensional form counts as both positive and negative definite; the Hasse invariant follows Cassels, with an O'Meara variant; `global_genus_symbol` works over ℤ only; `_compute_representative`; `local_symbols()` returns copies; `theta_series` is PARI-backed; `is_rationally_isometric(return_matrix=True)` works over ℚ only. — *Source:* SAGE-INV(forms), SAGE-INV(lattices). — *Audits:* A5.
- **U-a-77.** `QuadraticForm.scale_by_factor(c, change_value_ring_flag=True)` raises. — *Source:* SAGE-INV(forms); `P/` SPEC-1 row 21 (`SPEC:270`). — *Audits:* A5; A10 (A13).
- **U-a-78.** `QuadraticForm.local_normal_form(p)` works over ℤ only and returns the form without a transformation matrix. — *Source:* SAGE-INV(forms); `P/` SPEC-1 row 22 (`SPEC:271`). — *Audits:* A5; A10 (A13).
- **U-a-79.** `reduced_ternary_form__Dickson` raises `NotImplementedError`. A10 slice SPEC-1 row 24 counts this absorbed at `research/docs/sage-inventory/inventory:139`; A5 counts it a gap. — *Source:* SAGE-INV(forms); `P/` SPEC-1 (`SPEC:275`). — *Audits:* A5; A10 (disagrees).
- **U-a-80.** Reduction: Minkowski reduction works in dimension ≤ 4 only; `minkowski_reduction_for_4vars__SP` does not check definiteness; `reduced_binary_form` accepts forms that are not binary. — *Source:* SAGE-INV(forms); `P/` SPEC-1 row 25 (`SPEC:275`). — *Audits:* A5; A10 (A13).
- **U-a-81.** Mass functions: `shimura_mass__maximal` and `GHY_mass__maximal` have `pass` bodies and return `None`; `mass__by_Siegel_densities` is documented as broken; `Pall_mass_density_at_odd_prime` prints. `research/…/method_ground_truth_tracker.csv:149, :151` frames the `None` as a nonmaximal-input outcome, which is wrong. — *Source:* SAGE-INV(forms); `CARD/` forms mapping; `P/` SPEC-1 row 26 (`SPEC:278`). — *Audits:* A5; A6 (T21); A10 (A13).
- **U-a-82.** `BinaryQF.__mul__` is Gauss composition; `BQFClassGroup(D)` accepts only D < 0, so Sage gives no indefinite class group. — *Source:* SAGE-INV(forms); `P/` SPEC-1 row 13 (`SPEC:241`), SPEC-4. — *Audits:* A5; A10 (A13, A18).
- **U-a-83.** `TernaryQF`: the search conditions on level and discriminant; automorphisms only for definite forms. — *Source:* SAGE-INV(forms). — *Audits:* A5.
- **U-a-84.** `local_genus_symbol` takes no p = −1, so it gives no real place. — *Source:* `P/` SPEC-1 row 15 (`SPEC:260`). — *Audits:* A10 (A13).
- **U-a-85.** In dimension 0, `is_anisotropic` raised `NotImplementedError` (Sage 10.7). `SE/../TRAPS.md:715` does not name dimension 0. — *Source:* `P/` SPEC-1 row 16 (`SPEC:259`). — *Audits:* A10 (A13).
- **U-a-86.** The `check` argument of `Genus_Symbol_p_adic_ring` does nothing. — *Source:* `P/` SPEC-1 row 17 (`SPEC:263`). — *Audits:* A10 (A13).
- **U-a-87.** `basis_of_short_vectors` calls PARI `qfminim` without checking definiteness. — *Source:* `P/` SPEC-1 row 19 (`SPEC:267`). — *Audits:* A10 (A13).
- **U-a-88.** The return shape of `qfsolve` differs between Sage 10.7 and 10.8. `TRAPS.md:750-753` covers only speed. — *Source:* `P/` SPEC-1 row 28 (`SPEC:284`). — *Audits:* A10 (A13).
- **U-a-89.** The sign of Sage's named root-lattice constructors (A₃) is opposite to Dawes's negative-definite examples and to writing `conv:root-sign`; fixtures are built from explicit Gram matrices. Unmeasured. — *Source:* `P/agents/memories/theory/…/algorithms/dawes-nonisotropic-vector-orbits.md:420-426` (A10 MEM-THEORY row 63). — *Audits:* A10 (A23).
- **U-a-90.** Vinberg implementation lessons: diagonal coordinates with T2 enumeration (VinbergsAlgorithmNF) against `qsolve` in w^⊥ (vinal); the norm of a root divides 2·exp(A_L); the fake distance ⟨w,r⟩²/|r²|. — *Source:* `P/deleted-history/theory/backends/vinbergs_algorithm/AGENTS.md:82-170`. — *Audits:* A9 (#33).

**Toric lattices**

- **U-a-91.** Toric lattices: coercion between toric lattices; `construction()` returns `None`; `direct_sum` and `span` keep the toric parent; the rules for duals; the quotient has `positive_point`, lacks `base_extend`, and has `is_torsion_free`; `_dot_product_` raises for two elements of one lattice; the ambient `_latex_` raises `NotImplementedError`; the factory must not be called directly; `set_immutable` does nothing. Used in `schemes/toric/fans.py`. — *Source:* SAGE-INV(lattices); `P/` SPEC-1 row 33 (`SPEC:352, 354, 372`), SPEC-2 row 71. — *Audits:* A5; A10 (A15).

**Finitely generated modules over a PID (`FGP_Module`)**

- **U-a-92.** `FGP_Module`: a cached factory; `FGP_Module(V, W)` represents V/W; coercion; `_mul_` ignores `switch_sides`; `==` and `<` compare the exact cover and relations; `_element_constructor_`; `hom(im_gens)`; `cardinality`, `is_finite` and `annihilator`; `__iter__` works only for finite quotients over ℤ; `construction()`; element arithmetic and the cached reduced vector; `additive_order`; `FGP_Morphism`; the category choice of `FGP_Homset`; the default of `random_fgp_module`'s `finite` argument contradicts its docstring. Used in `lexicon/interop.py`. — *Source:* SAGE-INV(modules); `P/` SPEC-1 row 30 (`SPEC:307`). — *Audits:* A5; A10 (A13).

**Posets**

- **U-a-93.** `LatticePosets` are order-theoretic lattices (a name collision with ℤ-lattices); `is_lattice_morphism` checks only 2-element subsets; the data forms of `Poset()` (used at `research/…/category_graph.py:2085`); semilattice constructors check that meets or joins exist; `FinitePosets_n`; `is_poset`. A5 also lists the name collision for CONTRIBUTING. — *Source:* SAGE-INV(posets). — *Audits:* A5.
- **U-a-94.** Concrete `FinitePoset.meet` and `join` are partial until the poset is recognized as a semilattice, but `LatticePosets` requires them to be total. — *Source:* SAGE-INV(posets); `CARD/` posets mapping; `P/` CS-B, SPEC-3 cards. — *Audits:* A5; A6 (T10); A10 (A9).
- **U-a-95.** `subjoinsemilattice` is defined on `FiniteMeetSemilattice`; its mathematical owner is `JoinSemilattice().Finite()`. — *Source:* `CARD/` posets mapping. — *Audits:* A6 (T8).
- **U-a-96.** The rest of the Sage Posets provider record: `directed_subset`, the principal ideals and filters, the toggles, `is_order_ideal/filter`, the chain and antichain predicates, and the five `FiniteLatticePosets` irreducibles methods. A6 says the owner may be `research/docs/sage-inventory` instead. — *Source:* `CARD/` posets mapping. — *Audits:* A6 (T9).
- **U-a-97.** Poset automorphisms: Sage 10.7 has no `FinitePoset.automorphism_group` (`generic_graph.py:24596/24965`); `HasseDiagram.automorphism_group` acts on vertex indices, not on poset elements. — *Source:* `P/` CS-B, SPEC-3 cards. — *Audits:* A10 (A9).

**Sets**

- **U-a-98.** Finite and enumerated sets: `FiniteSets().Infinite()` raises `TypeError`; `len(S)` is `int(S.cardinality())`; `EnumeratedSets.__iter__` dispatch, with `tuple()` cached and `list()` fresh; `FiniteEnumeratedSets.cardinality` iterates the whole set; infinite enumerated sets raise `NotImplementedError` for `list`, `tuple` and `random_element`. — *Source:* SAGE-INV(sets). — *Audits:* A5.
- **U-a-99.** `Set(X)` gives the frozenset-backed `Set_object_enumerated` for finite X; `+` is union and `−` is difference; `Set_object` category inference; `subsets_lattice` works on finite sets only; in `Set_object.__richcmp__`, `<` is not containment; `FiniteEnumeratedSet` is a facade. — *Source:* SAGE-INV(sets). — *Audits:* A5.
- **U-a-100.** The `IntegerRange` factory; `PositiveIntegers().an_element()` is 42. — *Source:* SAGE-INV(sets). — *Audits:* A5.
- **U-a-101.** The documentation gives `Primes(modulus, classes, exceptions)`, but the installed signature is `Primes(proof=True)`. A10 slice CS-D calls this recomputable. — *Source:* SAGE-INV(sets); `CARD/` sets mapping; `P/` SPEC-2 card. — *Audits:* A5; A6 (T6); A10 (A16).
- **U-a-102.** `_rank_from_iterator` is a brute-force search that need not stop on an infinite set when the element is absent. — *Source:* `CARD/` sets mapping; `P/` SPEC-2 card. — *Audits:* A6 (T4); A10 (A16).
- **U-a-103.** Set constructions: `RecursivelyEnumeratedSet`; `DisjointUnionEnumeratedSets` with `keepkey` and `facade`; `cartesian_product` against `CartesianProduct`; `ConditionSet(universe, *predicates, vars)` with `ambient()` and `arguments()`; `ImageSubobject` options (`is_injective` in {None, False, True, 'check'}, `inverse`); `TotallyOrderedFiniteSet`; `FiniteSetMaps` (endomaps form `FiniteMonoids`, `*` is composition); `DisjointSet` is a union-find, not a Parent; the `Family` factory dispatch; `EnumeratedSetFromIterator`; `WithRealizations`; `GSets` records only G; `IsomorphicObjects` are both subobjects and quotients. — *Source:* SAGE-INV(sets). — *Audits:* A5.
- **U-a-104.** `SetPartition`: `cardinality()` is the number of blocks; the `SetPartitions` parents; the refinement order (`strict_coarsenings` includes the partition itself; `is_less_than` is strict); a `SetPartition` must pass `blocks()` into `SageSet`. — *Source:* SAGE-INV(sets); `P/` CS-C card. — *Audits:* A5; A10 (A12).

**Topology and metric spaces**

- **U-a-105.** Sage has no `TopologicalSpace` constructor; `MetricSpaces` methods (`metric_function`, deprecated `metric`, `dist`); the element `abs()` is `P.metric()(self, P.zero())`. — *Source:* SAGE-INV(topological_spaces); `CARD/` topology mapping. — *Audits:* A5; A6 (T11).
- **U-a-106.** The Sage product metric is the maximum of the factor distances (`metric_spaces.py:329`). The mathematical statement is U-d-55. — *Source:* SAGE-INV(topological_spaces); `CARD/` topology mapping; `P/` SPEC-2, SPEC-3 cards. — *Audits:* A5; A6 (T12); A10 (A16).
- **U-a-107.** `InternalRealInterval`; `RealSet` constructors, category refinement and named constructors; `RealSet(structure='differentiable', …)` builds differentiable-manifold objects. — *Source:* SAGE-INV(topological_spaces); `CARD/` topology mapping. — *Audits:* A5; A6 (T13).
- **U-a-108.** `RBF.category()` is infinite fields, `RBF in Sets().Metric()` is False, and RBF has no `dist`; the same for CBF. `TRAPS.md:492` covers membership only. — *Source:* SAGE-INV(topological_spaces); `CARD/` topology mapping; `P/` MAPPING-RINGS card. — *Audits:* A5; A6 (T14); A10 (A17).

**External engine reachable from Sage**

- **U-a-109.** CARAT may compute integral orthogonal groups, normalizers and orbits exactly. Unmeasured; needs a probe first. — *Source:* vault legacy card (A10 VAULT-LEGACY row 36). — *Audits:* A10 (A24).

## (b) sage-extensions `CONTRIBUTING.md`: naming and convention rules, surface rejections

`API-03` (engine vocabulary is not a compatibility surface) and `CON-16`/`OWN-16` are the existing rules to check first. A unit marked "API-03 may cover" needs an entry only if API-03 does not already decide it.

- **U-b-1.** Tensor (p,q) convention: p contravariant slots; the dual of type (p,q) is type (q,p); a bilinear form is (0,2); a product M⊗M→M is (1,2). Stated only in the docstring `sage_extensions/tensors/tensor.py:4-5`. — *Source:* `LL/category-spec-subtrees/subtrees.md:195-197`. — *Audits:* A5.
- **U-b-2.** A finitely generated torsion-free module over a Dedekind domain has finite constant projective rank, and `is_over_dedekind_domain` is a defining predicate. — *Source:* purge-audit report in `M/reports/workstreams/` (:43). — *Audits:* A5.
- **U-b-3.** `n*A` is the submodule nA, with Gram matrix n²G; it is not the twist A(n), whose Gram matrix is nG. The mathematical statement is U-h-36. — *Source:* `LL/…/lattice-interface-style-guide.md:278`. — *Audits:* A5.
- **U-b-4.** Document conventions that are correct but surprising. — *Source:* `LL/…/category-abc-spec.md:822-824`. — *Audits:* A5.
- **U-b-5.** A public eigen, determinant, trace or characteristic-polynomial operation names its field, its endomorphism hypothesis, its side convention, its extension field and its witness data. — *Source:* SAGE-INV(lattices) :506-510. — *Audits:* A5.
- **U-b-6.** Lattice `scale()` is the scale ideal ⟨β(L,L)⟩; scaling the form is a twist. `SE/modules/framed/formed/form_modules.py:679` uses `scale()` for a similarity factor, a second meaning under the same name. The operation is U-c-1. — *Source:* `M/tests/LATTICE_TEST_STYLE.md`. — *Audits:* A5; A3 (counts the scale ideal absorbed at `LC/Lattices/Valued/ScaleAndEvenness.lean:34`; disagrees on the gap, not on the convention).
- **U-b-7.** Each operator has one meaning: `+` direct sum, `*` tensor product or composition, `/` cokernel, `^` power or invariants, `in` containment, `&` intersection, `|` union or join. `__mul__` now conflates scalar multiplication and tensor product. — *Source:* vault legacy card (VAULT-LEGACY row 70); `P/` SPEC-5 G1. — *Audits:* A10 (B1).
- **U-b-8.** A keyword option that changes the return type becomes a separately named method (as `short_vectors` and `short_vectors_up_to_sign`). — *Source:* `P/` QC cards row 40; SPEC-4 G2. — *Audits:* A10 (B2).
- **U-b-9.** Signatures use the Sage scalar type `Integer`, not `int`. — *Source:* `P/agents/skills/` (AGSKILLS row 157). — *Audits:* A10 (B3).
- **U-b-10.** Use `TYPE_CHECKING` only to break a concrete circular import. — *Source:* `P/agents/skills/` (AGSKILLS row 214). — *Audits:* A10 (B4).
- **U-b-11.** These words have several standard meanings and need a grounding record: divisibility, primitive, rank, degree, dimension, dual, basis, isometry, orthogonal, content, support, order, kernel, image. — *Source:* `P/agents/skills/` (AGSKILLS row 166). — *Audits:* A10 (B5).
- **U-b-12.** Rank requires the invariant basis property; "dimension" is used only over a field or in geometric contexts. — *Source:* `P/agents/skills/` (AGSKILLS row 190). — *Audits:* A10 (B6).
- **U-b-13.** A Sage functorial construction category is a category, not a functor (compare U-a-7). — *Source:* `P/agents/skills/` (AGSKILLS row 180). — *Audits:* A10 (B7).
- **U-b-14.** Decide whether category objects get `leq`/`geq`/`<=`/`>=` for the inclusion order. — *Source:* `CARD/` cat mapping. — *Audits:* A6 (S2).
- **U-b-15.** Decide whether EnumeratedSets gets the derived enumeration conveniences (`iterator_range`, `unrank_range`, first/next/last) or omits them on purpose. — *Source:* `CARD/` sets mapping. — *Audits:* A6 (S3).
- **U-b-16.** Decide the Facade axiom and `facade_for`. — *Source:* `CARD/` sets mapping. — *Audits:* A6 (S4).
- **U-b-17.** Record that Fibers is not admitted. — *Source:* `CARD/` sets mapping. — *Audits:* A6 (S6).
- **U-b-18.** Decide transport of structure along IsomorphicObjects for sets and rings. — *Source:* `CARD/` sets and rings mappings (also R74). — *Audits:* A6 (S7).
- **U-b-19.** Decide WithRealizations/Realizations for sets and rings; only wrappers exist (`sage_extensions/owned_category_bases.py:556-573`). — *Source:* `CARD/` sets and rings mappings (also R75). — *Audits:* A6 (S8).
- **U-b-20.** Rule on the non-mathematical `Set_object` surfaces (`object()`, `_sympy_`, repr/hash, `set()`/`frozenset()`). API-03 may cover. — *Source:* `CARD/` sets mapping. — *Audits:* A6 (S12).
- **U-b-21.** Record that the Sage TestSuite and forwarding hooks are left out of the public surface. API-03 may cover. — *Source:* `CARD/` sets mapping. — *Audits:* A6 (S13).
- **U-b-22.** Decide `Sets().Topological()` and `Sets().Metric()` navigation. — *Source:* `CARD/` topology mapping. — *Audits:* A6 (S14).
- **U-b-23.** Reject `display` and `display_comp` as public API. API-03 may cover. — *Source:* `CARD/` tensor mapping. — *Audits:* A6 (S16).
- **U-b-24.** Reject `TensorWithIndices` and Einstein index notation. API-03 may cover. — *Source:* `CARD/` tensor mapping. — *Audits:* A6 (S17).
- **U-b-25.** Reject `Homset.natural_map()`: it is coercion interop, not a natural transformation. A6 says a TRAPS row or an API-03 note would do. — *Source:* `CARD/` homsets mapping. — *Audits:* A6 (T23).
- **U-b-26.** Reject `Homset.reversed()`: it returns only Hom(B, A), not an opposite category or an adjoint (the Sage fact is in U-a-12). — *Source:* `CARD/` homsets mapping; `P/` homset cards. — *Audits:* A6 (T24); A10 (A8).
- **U-b-27.** `random_element` is not a ring obligation. — *Source:* `CARD/` rings mapping (R22). — *Audits:* A6 (S26).
- **U-b-28.** Reject `has_standard_involution` as a general algebra surface (Sage side U-a-26; the mathematics U-d-31). — *Source:* `CARD/` algebras mapping (A2). — *Audits:* A6 (S27).

## (c) sage-extensions operations whose notion lean-categories declares

Each declaration was located with `rg` in `LC/` on 2026-12-09.

- **U-c-1.** Lattice scale ideal and norm ideal: `scale()` returns the ideal ⟨b(x,y) : x,y ∈ L⟩ and the norm ideal ⟨b(x,x)⟩, not a similarity factor. LC: `Lattices/Valued/ScaleAndEvenness.lean:34` (`scaleIdeal`), `:38` (`normIdeal`). A3 counts the scale absorbed at the same LC line; A5 counts a gap because the sage-extensions name `scale()` (`form_modules.py:679`) means a similarity factor. — *Source:* `M/tests/LATTICE_TEST_STYLE.md`; `LL/…/category-abc-spec.md`. — *Audits:* A5; A3 (disagrees).
- **U-c-2.** Dual of a lattice for a chosen value ring R′, Hom(L, R′), beside the metric dual L^#; `SE/lattices.py:7830` takes no value ring. LC: `Catalogue/Semantics/Modules/Bilinear/Valued/Constructions.lean:136` (`metricDual`), `Lattices/Valued/MetricDual.lean:401` (`metricDualToValueDual`). A1 routed this to lean-categories#34 when it found no value-ring dual. The codual is U-d-70. — *Source:* `M/category_specs/lattices/__init__.py`, `dual_lattices.py`. — *Audits:* A1.
- **U-c-3.** Elementary divisors: the prime-power decomposition of a finite abelian group (in particular of A_L = L^#/L), distinct from the existing `invariant_factors` (`SE/modules/framed/finitely_generated/finitely_presented_modules.py:1544`). LC: `Lattices/Valued/SmithNormalForm.lean:48` (`adjointSmithNormalForm`). — *Source:* `M/category_specs/modules/` (A2); `M/src.bak/…/module_operations.py` (A3). — *Audits:* A2; A3 (G1).
- **U-c-4.** Orbits of a subgroup of O(q_L) on arbitrary subsets of the discriminant form; orbits exist only on subgroups (`SE/modules/framed/formed/form_modules.py:2826`). LC: `Lattices/Valued/DiscriminantAction.lean:322` (`actOnDiscriminantForm`); the action on subsets is the induced action on the power set. The specimen is U-e-208. — *Source:* `M/category_specs/lattices/discriminant_form_actions.py`. — *Audits:* A1.
- **U-c-5.** Centralizer of a subgroup of the orthogonal group (sage-extensions has only the element case, `PS CentralizerSubgroups`). LC declares `OrthogonalGroup` (`Modules/Bilinear/Valued/OrthogonalGroup.lean:35`) and uses Mathlib `Subgroup.centralizer` (`AlgebraicGeometry/BorelSubgroupData.lean:56`). A2 states the unit for Aut_C(A) in any category; LC declares no general Aut_C(A) group, so the general case needs a lean-categories request. — *Source:* `M/category_specs/cat/`, `homsets/`. — *Audits:* A2.
- **U-c-6.** Denominator and clearing denominators: for a finitely generated subgroup of L⊗ℚ, the least positive n that multiplies it into L, and the integral representative. LC states the element-level fact: every element of ℚ⊗_ℤ M is a single elementary tensor with a natural-number denominator (`RingTheory/Localization/TensorProduct.lean:114`). The fractional sublattice as an object is U-d-71. — *Source:* `M/category_specs/lattices/__init__.py`; `M/src.bak/…/category.py`. — *Audits:* A1; A3 (G1).

## (d) lean-categories requests

### lean-categories#102 (rings)

- **U-d-1.** Topological rings: rings with a compatible topology, with forgetful functors to Top and to Ring. A1 and A10 (D12) count a gap; A6 counts it owned by lean-categories#230 and sage-extensions#630; A10 reclassified SPEC-4 rows 54–55 to ISSUE-OWNED but kept D12. — *Source:* `M/category_specs/rings/subcategories/topological*`; `P/` SPEC-3, CS-A cards. — *Audits:* A1; A6 (disagrees); A10 (D12).
- **U-d-2.** Discretely valued fields; complete DVRs and complete DV fields; `lift_to_precision`, the lift of an element to a finite precision; the inclusions DV ⊆ Valued and DVR ⊆ DV. A6 counts the categories owned by the closed research#93. — *Source:* `M/category_specs/rings/subcategories/dv_field*`, `cdv*`. — *Audits:* A1; A6 (L5; disagrees on the categories).
- **U-d-3.** Algebraically closed fields as a category, with the algebraic closure as an owned construction (now only an engine call at `sage_extensions/group/profinite/absolute_galois_groups.py:890`); ℚ̄ and 𝔸 (real algebraic numbers) as owned rings with `polynomial_root` and `nth_root` (sage-extensions#170 names only the morphism ℚ̄ → ℂ). LC has only `IsAlgClosed` hypotheses. — *Source:* `M/category_specs/rings/subcategories/algebraically_closed*`, `qqbar*`, `field.py`. — *Audits:* A1; A3 (G1 ring labels); A6 (L5).
- **U-d-4.** Global fields, archimedean and non-archimedean, with NumberFields ≤ GlobalFields ≤ Fields. A6 counts this owned by #102. lean-categories#102 c7237828000 keeps it as a source requirement; cas-dsl#7 c7238078482 says not to reopen it (U-n-7). — *Source:* `M/category_specs/rings/subcategories/global*`. — *Audits:* A1; A6 (L5; disagrees); A8.
- **U-d-5.** Local fields as a category and construction (LC has only the hypothesis `IsNonarchimedeanLocalField`, `Algebra/CompletedMaximalUnramifiedExtensionData.lean:42`), with LocalFields ⊆ Fields, Complete and DV. — *Source:* `M/category_specs/rings/subcategories/local_field*`. — *Audits:* A1; A6 (L5).
- **U-d-6.** General p-adic extensions: ramified and arbitrary finite extensions of ℚ_p, composita, `subfields_of_degree`, `maximal_unramified_subextension`. sage-extensions#630 covers only the unramified extension. — *Source:* `M/category_specs/rings/p_adic_ring.py`, `p_adic_field.py`. — *Audits:* A1.
- **U-d-7.** The characteristic of a ring, and rings of characteristic n as a full subcategory. — *Source:* `M/category_specs/rings/constructions/characteristic.py`; `P/` MAPPING-RINGS card. — *Audits:* A1; A10 (D3).
- **U-d-8.** The monoid of ideals of a ring under product. — *Source:* `M/category_specs/rings/__init__.py`. — *Audits:* A1.
- **U-d-9.** Element predicates `is_nilpotent` and `is_idempotent` (the nilradical exists for commutative rings only). — *Source:* `M/category_specs/rings/__init__.py`. — *Audits:* A1.
- **U-d-10.** `is_unit` and `inverse_of_unit`. — *Source:* `P/` MAPPING-RINGS card. — *Audits:* A10 (D5).
- **U-d-11.** Inclusion theorems among ring classes: Fields ⊆ Euclidean ⊆ PID ⊆ UFD ⊆ GCD ⊆ ID; PID ⊆ Dedekind (Mathlib has it; no LC file uses it); Dedekind ⊆ integrally closed (both categories exist, no functor); DVR ⊆ PID ∩ Local ∩ DV; LocalFields ⊆ complete DV fields; Complete ⊆ Topological; the slice inclusion. — *Source:* `M/tests/sage_spec/category_construction_structure_spec.sage` (CT-3 … CT-8); `M/category_specs/modules/`, `rings/` (A2; sage-extensions `ring_foundation.py:3934`). — *Audits:* A2; A3 (G5); A6 (L5).
- **U-d-12.** Quotient and subring families as subcategories of the coslice and slice (`QuotientsOf`, `SubringsOf`; `PolynomialRingsOver ⊆ ObjectsUnder`); `SE/abstract_categories/cat.py:1060-1074` has only the generic slice and coslice. — *Source:* `M/tests/sage_spec/category_construction_structure_spec.sage` (CT-8, CT-10); `CARD/` rings mapping. — *Audits:* A3; A6 (L5).
- **U-d-13.** Membership of the standard rings (ℤ, ℚ, ℚ̄, 𝔸, ℝ, ℂ, RDF, CDF, SR, finite fields, number rings, ℤ_p, ℚ_p, polynomial, Laurent and power-series rings, products, matrix rings) in the ring categories above. The specimens are U-e-103 … U-e-205. — *Source:* `M/tests/sage_spec/category_construction_spec.sage`, `…_structure_spec.sage`, `category_examples_spec.sage`. — *Audits:* A3 (G1).
- **U-d-14.** The group μ(R) of roots of unity of a commutative ring. — *Source:* `P/` MAPPING-RINGS card. — *Audits:* A10 (D1).
- **U-d-15.** Ore (noncommutative) localization. The provenance README names lean-categories#232, which is Ore-polynomial modules, not Ore localization; this needs a new issue. — *Source:* `CARD/` rings mapping (R12, tentative); `P/` MAPPING-RINGS card. — *Audits:* A6 (L4); A10 (D2).
- **U-d-16.** A ring that is finite free over its base, with the maps between the ring and its underlying free module. — *Source:* `P/` MAPPING-RINGS card. — *Audits:* A10 (D4).
- **U-d-17.** The Frobenius endomorphism. — *Source:* `P/` MAPPING-RINGS card. — *Audits:* A10 (D6).
- **U-d-18.** The module of derivations Der(R). — *Source:* `P/` MAPPING-RINGS card. — *Audits:* A10 (D7).
- **U-d-19.** Cyclotomic cosets. — *Source:* `CARD/` rings mapping (R31); `P/` MAPPING-RINGS card. — *Audits:* A6 (S26); A10 (D8).
- **U-d-20.** Field operations: algebraic closure, embeddings (`an_embedding`), prime subfield, `is_perfect`; finite fields are perfect. — *Source:* `CARD/` rings mapping (R33, R41); `P/` MAPPING-RINGS card. — *Audits:* A6 (S26, L4); A10 (D9).
- **U-d-21.** Partial fractions. — *Source:* `CARD/` rings mapping (R43); `P/` MAPPING-RINGS card. — *Audits:* A6 (S26); A10 (D10).
- **U-d-22.** The product of rings, with its projections. — *Source:* `P/` MAPPING-RINGS card. — *Audits:* A10 (D11).
- **U-d-23.** For n ≥ 2 and R ≠ 0, M_n(R) is neither a division ring nor a domain. — *Source:* `P/` PLAN-SAGE-SURFACE-CONSTRUCTOR-ADMISSION cards. — *Audits:* A10 (D22).
- **U-d-24.** M_n(R) is a free R-module of rank n² on the matrix units (specimen M₂(ℤ)). A9 names sage-extensions or lean-categories#102. — *Source:* `P/deleted-history/plans/category_specs/modules/smoketest.sage:497`. — *Audits:* A9 (#16).
- **U-d-25.** For an integral domain R, an invertible fractional ideal I is a finitely generated projective R-module of rank 1: if 1 = Σ aᵢbᵢ with aᵢ ∈ I, bᵢ ∈ I⁻¹, then x ↦ (bᵢx) splits Rⁿ → I. A9 names lean-categories#102 or `W/…/Modules-and-Forms.md` (`def:projective-module`). — *Source:* `P/deleted-history/plans/category_specs/modules/smoketest.sage:454`. — *Audits:* A9 (#15).
- **U-d-26.** I-adic completion facts: I = R gives the zero ring; a field with I = 0; ℤ_p; an algebraically closed field. — *Source:* `P/` QC feature cards. — *Audits:* A10 (D23).
- **U-d-27.** Enumerations at the highest owner: countable rings and finite products of enumerated sets inherit an enumeration; ℤ-lattices inherit a bounded canonical vector enumeration (the input of Vinberg's algorithm). — *Source:* `P/GOAL.md:49-56`; `P/agents/plans/`. — *Audits:* A4 (H); A10 (D24).
- **U-d-28.** Remaining ring operations: the zero map is a unital morphism only into the zero ring (R7); `is_subring` as injectivity of the canonical map (R9); precision `epsilon` (R23); `gcd_free_basis` (R39); a ring automorphism category (R52, tentative); diagonal matrices (R60); `change_prime` (R65); ring subquotients (R71, tentative); `im_gens`/`base_map` (R78, tentative). — *Source:* `CARD/` rings mapping. — *Audits:* A6 (S26).

### lean-categories#231 (algebras)

- **U-d-29.** Magma algebras and semigroup algebras, and their additive versions (additive semigroup, monoid and group algebras). lean-categories#41 names monoid and group algebras only; sage-extensions has only affine semigroup algebras (`SE/algebras/semigroup_algebras.py:33`). — *Source:* `M/category_specs/algebras/__init__.py`; `CARD/` algebras mapping (A26–A28). — *Audits:* A1; A6 (S27).
- **U-d-30.** The ungraded subalgebra generated by a set; `SE/algebras/algebras.py:2118` refuses non-homogeneous generators. Specimen U-e-11. — *Source:* `M/category_specs/algebras/category_obligations.sage`. — *Audits:* A1.
- **U-d-31.** Algebras with an involution σ, an anti-automorphism with σ² = id, and algebras with a standard involution. — *Source:* `CARD/` algebras mapping (A2); `P/` SPEC-3, CS-A cards. — *Audits:* A6 (S27); A10 (D14).
- **U-d-32.** The Cartan invariants matrix, isotypic projective modules, and a decomposition of 1 into orthogonal idempotents. — *Source:* `CARD/` algebras mapping (A19); `P/` MAPPING-ALGEBRAS card. — *Audits:* A6 (L4); A10 (D15).
- **U-d-33.** Cellular algebras with a cell datum. The provenance README names lean-categories#241, which is Hecke cell modules, not cellular algebras. — *Source:* `CARD/` algebras mapping (A22); `P/` MAPPING-ALGEBRAS card. — *Audits:* A6 (L4); A10 (D16).
- **U-d-34.** The Hopf algebra structure on group algebras. — *Source:* `CARD/` algebras mapping (A29). — *Audits:* A6 (L4).
- **U-d-35.** A Semisimple axiom; the structure maps of algebra slices and coslices; homomorphisms of graded commutative algebras (A6 ran no search for this item); topological algebras by inheritance. — *Source:* `CARD/` algebras mapping (A45, A48, A51, A52). — *Audits:* A6 (S27).
- **U-d-36.** The free associative unital algebra on a set, `free_algebra(R)`. — *Source:* `CARD/` sets mapping. — *Audits:* A6 (S5).
- **U-d-37.** The module, tensor, exterior and symmetric algebras of a ℤ-module (LC uses Mathlib `SymmetricAlgebra` at `Schemes/ProjectiveBundleData.lean:50` and declares none of them). — *Source:* `M/tests/sage_spec/module_methods.sage`, `misc.sage`, `category_*_spec.sage`, `M/tests/category_specs/test_spec_obligations.py`. — *Audits:* A3 (G1).

### lean-categories#108 (tensors)

- **U-d-38.** For a finite free module M over a commutative ring, T(p,q)(M)* ≅ T(q,p)(M) canonically, and both equal Hom_R(T(p,q)(M), R) (a rigidity instance; `LC/CategoryTheory/Monoidal/Rigid/DualFunctor.lean:221` is generic only). lean-categories#108 is adjacent and does not state it. — *Source:* `M/category_specs/tensor_algebra_components/`; `CARD/` modules (54b) and tensor mappings; `P/` SPEC-2, SPEC-3, SPEC-4, CS-B cards; vault legacy card (VAULT-LEGACY row 24). — *Audits:* A2; A6 (L3); A10 (D21).
- **U-d-39.** Multiplication of an algebra as a (1,2) structure tensor, not a form; its structure constants; the finite-dimensional algebra (with dimension) built from a structure-constant tensor over ℚ or ℤ. — *Source:* `M/category_specs/algebras/__init__.py`, `subcategories/finite_dimensional*.py`, `with_basis.py`; `M/category_specs/tensor_algebra_components/`; `P/` SPEC-3 (twice) cards; vault legacy card (VAULT-LEGACY row 24). — *Audits:* A1; A2; A6 (L3); A10 (D17).
- **U-d-40.** Tensor submodules with slot symmetries or antisymmetries; contraction over several index pairs at once (`contract_many`). — *Source:* `M/category_specs/tensor_algebra_components/`; `CARD/` tensor mapping. — *Audits:* A2; A6 (S15).

### lean-categories#195 and #229 (posets and order lattices)

- **U-d-41.** Finite-poset operations: order ideals and filters (generated and principal), toggles; chains and antichains, minimal and maximal elements, `has_top`/`has_bottom`/`is_bounded`; intervals; the dual poset, induced subposets, the product order; height, width, `is_ranked`, linear extensions, J(P); `compare_elements` and the relations iterators; Hasse data (cover relations, Hasse diagram, `lequal_matrix`); the finite recognition predicates (connected, eulerian, series-parallel, isomorphic subposet). LC declares the category `PartiallyOrderedSets` (`Foundation/Sets.lean:519`) but none of these operations; Mathlib `LowerSet`, `IsAntichain`, `OrderDual`, `Set.Icc` exist unused. — *Source:* `M/category_specs/posets/`; `CARD/` posets mapping. — *Audits:* A2; A6 (S18, L6).
- **U-d-42.** Order-lattice operations: atoms and coatoms; pseudocomplement and complements; semidistributivity; join- and meet-irreducibles, double irreducibles, primes, modular elements, canonical joinands; the meet and join matrices; the generated sublattice, sublattice constructions and the lattice of sublattices; congruences and quotient lattices; the predicates semimodular, geometric, supersolvable, dismantlable, breadth. — *Source:* `M/category_specs/posets/`; `CARD/` posets mapping. — *Audits:* A2; A6 (L6).
- **U-d-43.** Finite-poset invariants, constructions and dynamics: the Dilworth, dimension, jump and Sperner invariants; ordinal sum and ordinal product, lexicographic sum, Dedekind–MacNeille completion, `with_bounds`; promotion, rowmotion and birational dynamics; the order polynomial Ω(P, n). — *Source:* `CARD/` posets mapping; `P/` SPEC-3 card. — *Audits:* A6 (L6); A10 (D20).
- **U-d-44.** The semilattice constructor route (lean-categories#195 owns only the categories) and `FinitePosets_n`. — *Source:* `CARD/` posets mapping. — *Audits:* A6 (L6).
- **U-d-45.** A finite poset from generating data: the reflexive-transitive closure of a Hasse digraph, of a cover list or predicate, or of a relation list. Specimens: covers 0⋖1, 0⋖2, 1⋖3, 2⋖3; the chain generated by b = a+1. — *Source:* `M/category_specs/posets/`; `P/deleted-history/plans/category_specs/posets/smoketest.sage:84-197`. — *Audits:* A2; A9 (#18).

### lean-categories#228 (set partitions)

- **U-d-46.** Set partitions with a fixed number of blocks or fixed block sizes (`SetPartitions(s,k)`, `SetPartitions(s, part)`); the set of all finite set partitions with no fixed base set; the rook-placement bijections (arcs, Wachs–White γ and ρ, Yip ψ). — *Source:* `M/category_specs/sets/`; `CARD/` sets mapping. — *Audits:* A2; A6 (L2).
- **U-d-47.** Set-partition element methods that lean-categories#228 does not name: shape, standard form, openers and closers, `to_permutation`, conjugate, restriction, `number_of_blocks`. — *Source:* `CARD/` sets mapping. — *Audits:* A6 (L2).
- **U-d-48.** Sets with several realizations, and the change-of-realization bijections. — *Source:* `M/category_specs/sets/`. — *Audits:* A2.

### lean-categories#230 (topology and real sets)

- **U-d-49.** The category Met: metric spaces with 1-Lipschitz (short) maps, isometries as automorphisms (bijective isometries), and the faithful functor Met → Top. A9 counts connected and complete metric spaces owned by an LC#230 comment; only short maps remain. — *Source:* `M/category_specs/topological_spaces/`; `P/deleted-history/plans/category_specs/topological_spaces/smoketest.sage:68`, `docs/TRIAGE.md`; `P/` SPEC-2, SPEC-3, CS-B cards. — *Audits:* A2; A9 (#17); A10 (D18).
- **U-d-50.** Connected spaces as an axiom; interior, closure and frontier (boundary) of a subset of an arbitrary topological space (lean-categories#230 covers ℝ only). A9 counts connected spaces owned by an LC#230 comment; A10 counts the relative topology operations owned by LC#230 ("ambient-relative openness, closedness, closure, interior and boundary"). A2 counts both gaps. — *Source:* `M/category_specs/topological_spaces/`. — *Audits:* A2; A9 (disagrees); A10 (disagrees).
- **U-d-51.** The product topology: the initial topology of the projections, with its universal property (sage-extensions `topological_spaces.py:747-889` has only coproduct and coequalizer). A2 says lean-categories has the formal side of products; `rg` finds only Mathlib uses, no LC declaration. — *Source:* `M/category_specs/topological_spaces/`; `CARD/` topology mapping. — *Audits:* A2; A6 (S20).
- **U-d-52.** A metric-space API: `metric()` as d: X×X → ℝ≥0, `dist` on the space and on elements, `ball`. — *Source:* `CARD/` topology mapping. — *Audits:* A6 (S21).
- **U-d-53.** Topological modules whose topology comes from the topological-space, module and ring owners. — *Source:* `CARD/` modules mapping. — *Audits:* A6 (S23).
- **U-d-54.** Homeomorphisms are the automorphisms in Top. — *Source:* `P/` SPEC cards. — *Audits:* A10 (D13).
- **U-d-55.** The product metric on a finite product of metric spaces is the maximum of the factor distances (the Sage fact is U-a-106). — *Source:* `P/` SPEC-2, SPEC-3 cards. — *Audits:* A10 (D19).
- **U-d-56.** An addition to lean-categories#230: the convex hull of finitely many nonempty subsets of ℝ is the interval from the least infimum to the greatest supremum, closed at an endpoint exactly when that endpoint is finite and attained; the convex hull belongs to affine and convex spaces. — *Source:* `P/realset_update_session.md:569, 1147, 3963, 4273`. — *Audits:* A4 (L).

### New issue: categories

- **U-d-57.** The empty category as the initial object of Cat and the bottom of the subcategory order; the empty meet of categories. — *Source:* `M/category_specs/cat/`. — *Audits:* A2.
- **U-d-58.** Whether Cat is an object of Cat. A2 and A5 ask for the ruling Cat ∉ Cat (`LL/category-spec-subtrees/subtrees.md:31`). A10 classes "Cat is not an object of itself" as WRONG, because `SE/abstract_categories/cat.py:120-126` and the protected expectation `tests/categories/test_categories_as_objects_in_cat.sage:26` give `Cat() in Cat()`. The code inconsistency is U-n-2. — *Source:* `M/category_specs/cat/`; `LL/category-spec-subtrees/subtrees.md:31`. — *Audits:* A2; A5; A10 (disagrees).
- **U-d-59.** Quotient categories C/∼ for a congruence on hom-sets, with the full, identity-on-objects quotient functor, and subquotients of categories (Mathlib `CategoryTheory.Quotient` exists, unused). — *Source:* `CARD/` cat mapping. — *Audits:* A6 (L1).
- **U-d-60.** `Modules(R)` slices: ObjectsOver(M) and ObjectsUnder(M) with `structure_module` and `structure_map`. — *Source:* `CARD/` modules mapping (row 64). — *Audits:* A6 (S22).
- **U-d-61.** The order of an automorphism f as an element of the group Aut_C(A) (`SE/abstract_categories/mor_categories.py:1836-1837` says the name is Aut's, but none is defined). — *Source:* `CARD/` cat mapping. — *Audits:* A6 (S1).

### New issue: modules over a PID

- **U-d-62.** The classification of finitely generated modules over a PID as a classifier; an isomorphism decision, with the isomorphism, for finitely presented modules over a PID; free modules of equal rank are isomorphic (`LC/Modules/RankFunctor.lean` proves only that rank is an isomorphism invariant). — *Source:* `M/category_specs/modules/`; `M/src.bak/…/module_operations.py`. — *Audits:* A2; A3 (G1).
- **U-d-63.** The p-primary part of a module without a form (it exists only for formed modules, `LC/Modules/Bilinear/Valued/Primary.lean:256`), the p-elementary test, and `rank_p`/`length_p`. — *Source:* `M/category_specs/modules/`; `M/src.bak/…/module_operations.py`. — *Audits:* A2; A3 (G1).
- **U-d-64.** The torsion-free quotient M → M/T (`free_part`) and the torsion submodule (`torsion_part`). A splitting M ≅ F ⊕ T is selected data, not an equality (A3 drops the source's `free_part() == F`). — *Source:* `LL/…/category-abc-spec.md:459-494`; `M/src.bak/…/bilinear_modules.py`. — *Audits:* A5 (C); A3 (G1).
- **U-d-65.** Re-framing a module by a given generating family. — *Source:* `M/category_specs/modules/`. — *Audits:* A2.
- **U-d-66.** The pushforward of a torsion quadratic form along an isomorphism or an admissible quotient. — *Source:* `M/category_specs/forms/` (A1); `M/src.bak/…/module_operations.py` (A3). — *Audits:* A1; A3 (G1).
- **U-d-67.** The symbolic bilinear polynomial xᵀGy and quadratic polynomial Σ m_ij x_i x_j of a form. — *Source:* `M/src.bak/…/bilinear_modules.py`, `quadratic_modules.py`. — *Audits:* A3 (G1).

### New issue: lattice operations (lean-categories#34 adjacent)

- **U-d-68.** Divisibility for a symmetric formed module with an arbitrary value module: for b: M⊗M → S, div(v) = ⟨b(v,w) : w ∈ M⟩ ⊆ S, on `BilinearFormModules.Symmetric` (only S = R is stated; `LC/LatticeResearch/Divisibility.lean:61` is for integer Gram matrices only). A10 routes the statement to `W/` beside `def:form-categories`. — *Source:* `CARD/` forms mapping; `P/` MWF row 109. — *Audits:* A6 (S19); A10 (E4).
- **U-d-69.** Integral rescaling: the least n with n·b integral, and the rescaled module (twisting by a given n exists at `SE/modules/framed/formed/form_modules.py:2492`). — *Source:* `M/category_specs/forms/rational.py`. — *Audits:* A1.
- **U-d-70.** The codual of a lattice. A1 found no codual in lean-categories#34. — *Source:* `M/category_specs/lattices/__init__.py`, `dual_lattices.py`. — *Audits:* A1.
- **U-d-71.** Fractional sublattices: the ℤ-lattice spanned by finitely many vectors of L⊗ℚ, as an object (the denominator is U-c-6). — *Source:* `M/category_specs/lattices/__init__.py`. — *Audits:* A1.
- **U-d-72.** Enumeration of the vectors of a given norm in a definite lattice modulo ±1. — *Source:* `M/category_specs/lattices/positive_definite.py`. — *Audits:* A1.
- **U-d-73.** The induced morphism L/M → L′/M′ of a morphism L → L′ that maps M into M′. — *Source:* `M/category_specs/lattices/homsets.py`. — *Audits:* A1.
- **U-d-74.** Integral quadratic form operations: the Bezoutian form; random quadratic forms; `is_triangular_number`, `extend_to_primitive`, `least_quadratic_nonresidue`; the content, primitive part and adjoint primitive form; representation-number and representation-vector lists and `is_zero`; `split_local_cover`. A6 routes these to sage-extensions; lean-categories declares none of them. — *Source:* `CARD/` forms mapping (U15b, U16, U20, U24, U46, U50). — *Audits:* A6 (S25).

### lean-categories#109 and #243 (geometry)

- **U-d-75.** Variety, divisor and sheaf predicates and constructions: `is_irreducible`, `is_reduced`, `is_snc`, `is_hypersurface`, `is_general_type`, `is_rational`, `is_unirational`, `is_pencil`, χ(O_X), blowup along any center, resolution, the local ring at a point, `is_Q_cartier`, `is_big`, `is_very_ample`, `is_nef`, the index of speciality, `is_canonical_divisor`, the pushforward of a divisor, `is_finite`, `is_regular` and the inverse of a birational map, `is_nodal` and the nodes of a curve, the rank of a sheaf, χ(F), the twist F(n), the dual of a sheaf (28 units). LC declares related notions only: `IsAmpleInvertibleSheaf` (`AlgebraicGeometry/AmpleSheaf.lean:80`), `IsBirationalOnDenseOpens` (`Schemes/BirationalSurfaceModels.lean:56`), Kodaira-dimension data (`Schemes/KodairaDimensionData.lean:79`). — *Source:* `M/src.bak/…/varieties.py`. — *Audits:* A3 (G1).
- **U-d-76.** Weil, Cartier and ℚ-Cartier divisors are distinct predicates (sage-extensions#168; `SE/../schemes.py:1013-1026` has no ℚ-Cartier predicate; `lean-categories/FOUNDATIONS.md:4640` uses "ℚ-Cartier" without a definition). — *Source:* `P/` HISTORICAL/COBLE-CUSP features (HIST row 67). — *Audits:* A10 (C1).
- **U-d-77.** Arithmetic and geometric genus are invariants of proper varieties of any dimension (Stacks 0BYG); `SE/../varieties.py:266-271` puts them on curves only. — *Source:* `P/` geometry feature cards (GEO). — *Audits:* A10 (C2).

## (e) cas-dsl acceptance specimens

### cas-dsl#7: sets, modules, rings, categories

**Sets** (A2 source `M/category_specs/sets/`)

- **U-e-1.** The primes P: 5 ∈ P; 100 ∉ P; 2 ∈ P and 4 ∉ P; |P| = ℵ₀; in the increasing enumeration from p₀ = 2, unrank(5) = 13 and unrank(42) = 191; next(5) = 7. — *Audits:* A2.
- **U-e-2.** Condition sets: Evens ∪ Odds = ℤ; the induced enumeration of the odd integers is 1, −1, 3, −3, 5, −5, …; the prime elements of ℤ/8 are {2, 6}; Evens and Odds are subsets of ℤ. — *Audits:* A2.
- **U-e-3.** Integer progressions: the stated ranges have 28, 9 and 0 points; rank(23) = 10; equality of two progressions with different bounds; enumeration from a middle start. — *Audits:* A2.
- **U-e-4.** Disjoint unions: a disjoint union of 6 points; Σ_{n≤3} n! = 10 points in the union of the permutation sets; the permutation family. — *Audits:* A2.
- **U-e-5.** Products and map sets: |GF(5) × {0,1,2}| = 15 with its coordinate maps; the product along ℤ → ℚ; |Y^X| = 9 and 81; composition in End({1,2,3}). — *Audits:* A2.
- **U-e-6.** Images and finite sets: the image of n ↦ n+1 on {0,1,2}; the order a < b < c; the maps {1,2} → {1,2} (4 of them, including the transposition); i ↦ i² on {0,1,2} (value 4 at 2, image of cardinality 3, key 2); the set from an iterator over [0,1,2]; {7}; the rank of an element in [1,2,3]. — *Audits:* A2.
- **U-e-7.** ℚ̄ has characteristic 0 (the list at `research/tests/constructions/test_rings_construct.sage:182-198` has no ℚ̄ entry). A6 names `research/tests/constructions` or cas#7. — *Source:* `CARD/` rings mapping. — *Audits:* A6 (R2).

**Rings and algebras**

- **U-e-8.** ℚ(ζ₇) has degree 6 and discriminant −7⁵. A1 lists it unmatched; A3 counts it owned by lean-categories#235, which states it. — *Source:* `M/category_specs/rings/` regression files. — *Audits:* A1; A3 (disagrees).
- **U-e-9.** |M₂(𝔽₂)| = 16. — *Source:* `M/category_specs/rings/` regression files. — *Audits:* A1.
- **U-e-10.** Over R = 𝔽₂[t], the modules R/(t) and R/(t+1) have the same underlying group C₂ and are not isomorphic as R-modules (t acts by 0 on the first and by the identity on the second). Also a sage-extensions#109 unit. — *Source:* issue texts (A8 unit 7.8). — *Audits:* A8.
- **U-e-11.** The subalgebra of M₂(ℚ) generated by the diagonal matrices has dimension 2. — *Source:* `M/category_specs/algebras/category_obligations.sage`. — *Audits:* A1.

**Modules** (A2 source: `M/category_specs/modules/` obligations, `free_modules.sage`, `lattices_and_torsion_quadratic.sage`, `modules_with_basis.sage`. The A2 worker counted these owned by the class-level phrase of cas-dsl#7; A2's merged report counts them gaps.)

- **U-e-12.** Free modules over ℤ/6, ℤ[x], ℤ, ℚ, RDF and CDF lie in the category of free modules over their base. — *Audits:* A2.
- **U-e-13.** A free module on keys {a, b} has 2 basis elements; with `with_basis=None` it has rank 2. — *Audits:* A2.
- **U-e-14.** A free module over ℤ/6 and over ℚ with a recorded Gram matrix keeps that Gram matrix. — *Audits:* A2.
- **U-e-15.** ℚ² is free, over a field, of dimension 2. — *Audits:* A2.
- **U-e-16.** Subspaces and quotients of ℚ² lie in the refined categories. — *Audits:* A2.
- **U-e-17.** The combinatorial free module on {a, b}. — *Audits:* A2.
- **U-e-18.** `FiniteRankFreeModule(QQ, 2)` has rank 2. — *Audits:* A2.
- **U-e-19.** (ℚ³/⟨e₃⟩)/⟨ē₁⟩ has dimension 1. — *Audits:* A2.
- **U-e-20.** ⟨a+b⟩ and its quotient have bases. — *Audits:* A2.
- **U-e-21.** ℤ³/⟨2e₀, 4e₁, e₂⟩ is finitely presented over a PID. — *Audits:* A2.
- **U-e-22.** Integer lattices of ranks 3 and 4 (the rank-4 one from ℤ[ζ₅]). — *Audits:* A2.
- **U-e-23.** The torsion quadratic form with Gram [[1, ½], [½, 1]]. — *Audits:* A2.
- **U-e-24.** ℤ/6 as a free module of rank 1 on the unit 5. — *Audits:* A2.
- **U-e-25.** (6) ⊂ ℤ is an ideal; (1) is projective. — *Audits:* A2.
- **U-e-26.** Polynomial, power-series, Laurent, Puiseux and matrix rings are ℤ-modules. — *Audits:* A2.
- **U-e-27.** ℤ³ has the identity as basis matrix; ℚ³ has dimension 3 and is infinite. — *Audits:* A2.
- **U-e-28.** span((1,2,5),(2,2,2)): its echelon basis over ℚ and its Hermite basis over ℤ (values under-specified). — *Audits:* A2.
- **U-e-29.** ℚ³ modulo the span of U-e-28: cover, relations, lift (values under-specified). — *Audits:* A2.
- **U-e-30.** A rank-one module; the structure map of ℤ[x]. — *Audits:* A2.
- **U-e-31.** An integer lattice: its Gram matrix and the norm of a shortest vector. The source also asserts an LLL-reduced basis, which depends on the algorithm and is not a well-posed specimen. — *Audits:* A2.
- **U-e-32.** Torsion quadratic forms with invariants (2, 2) and (12,), and a Gram entry 7/12. — *Audits:* A2.
- **U-e-33.** The free module on {a, b, c}: its monomials and coefficients. — *Audits:* A2.
- **U-e-34.** The map x_i ↦ y_{|i|}. — *Audits:* A2.
- **U-e-35.** ℚ³/⟨x₀−x₁, x₁−x₂⟩ has basis key {2}; a lift; the retract of x₀+x₁+x₂ is 3x₂. — *Audits:* A2.

**Tensors**

- **U-e-36.** Structure constants ((1,2),(5,11)) and ((0,3),(7,13)) of the source's multiplication tensors. — *Source:* `M/category_specs/tensor_algebra_components/`. — *Audits:* A2.

**Posets and order lattices** (A2 source `M/category_specs/posets/`)

- **U-e-37.** The diamond 0 < 1, 2 < 3 and the 3-chain built through each input shape and constructor (9 input shapes × 4 constructors; details under-specified). — *Audits:* A2.
- **U-e-38.** The diamond poset: top 3, bottom 0, bounded; minimal elements [0], maximal [3]; covers [[0,1],[0,2],[1,3],[2,3]]; the ideal and the filter of 1; its intervals; height 3 with chain [0,1,3]; width 2 with antichain [1,2]; ranked; its chains and antichains; linear extensions [0,1,2,3] and [0,2,1,3]. — *Source:* also `P/deleted-history/plans/category_specs/posets/smoketest.sage:198-307`. — *Audits:* A2; A9 (#19).
- **U-e-39.** The diamond lattice B₂: complements 0 ↔ 3 and 1 ↔ 2; atoms = coatoms = {1, 2}; meet(1,2) = 0, join(1,2) = 3; pseudocomplement(1) = 2; the sub-semilattices on {0,1,3} have size 3; distributive, modular and semidistributive; the sublattice {0,1,3}; 13 sublattices, ∅ included; the congruence generated by 0 ≡ 1 is {{0,1},{2,3}}; 4 congruences. — *Source:* also `P/deleted-history/plans/category_specs/posets/smoketest.sage:198-307`. — *Audits:* A2; A9 (#19).

**Categories**

- **U-e-40.** `Modules(ZZ).OverPID()` refines `Modules(ZZ)`. — *Source:* `M/category_specs/modules/`. — *Audits:* A2.

**`M/tests/sage_spec/module_methods.sage` (MM; M = ℤ³ ⊕ ℤ/2 unless stated)** — all *Audits:* A3.

- **U-e-41.** MM-5: |M| = ∞.
- **U-e-42.** MM-6: M is a Cartesian product; F = ℤ³ is free; T = ℤ/2 is torsion.
- **U-e-43.** MM-11: M is finitely generated and finitely presented.
- **U-e-44.** MM-15: the generator orders are ∞, ∞, ∞, 2.
- **U-e-45.** MM-17: e₁·(2e₁+3e₂+5e₃) = 2 for the dual-basis functional e₁.
- **U-e-46.** MM-20: 2M is the span of twice the generators.
- **U-e-47.** MM-21: functionals have domain M and codomain ℤ.
- **U-e-48.** MM-23: ℤ³ ⊗ ℤ³ is generated by the eᵢ ⊗ eⱼ.
- **U-e-49.** MM-24: the dual basis of ℤ³.
- **U-e-50.** MM-27: multiplication by 2 on ℤ has image 2ℤ of index 2.
- **U-e-51.** MM-29: lifts along a surjection (value under-specified).
- **U-e-52.** MM-33: Ann(3) = 0 in ℤ and Ann(0) = ℤ.
- **U-e-53.** MM-34: annihilators of elements of ℤ/3.
- **U-e-54.** MM-38: ℤ[x,y]³ is free of rank 3.
- **U-e-55.** MM-40: 2ℤ → ℤ has index 2, saturation ℤ, cokernel ℤ/2 and kernel 0.
- **U-e-56.** MM-48: ℤ³ ⊗ ℤ/3 ≅ (ℤ/3)³ is finite.
- **U-e-57.** MM-49: base change of the swap (value under-specified).
- **U-e-58.** MM-50: base change to ℤ₃ (`Zp(3)`).
- **U-e-59.** MM-52: the natural map ℤ → ℤ is the identity.
- **U-e-60.** MM-54: composition of module maps (value under-specified).
- **U-e-61.** MM-55: Hom(ℤ², ℤ²) has 4 module generators.
- **U-e-62.** MM-56: multiplication by 3 on ℤ has cokernel ℤ/3, is not primitive and has index 3.
- **U-e-63.** MM-57: Aut(ℤ) is a group.
- **U-e-64.** MM-58: ½ℤ is a ℤ-module and not a ℚ-subspace.
- **U-e-65.** MM-59: ½ℤ/ℤ ≅ ℤ/2.
- **U-e-66.** MM-61: the underlying element of an element (value under-specified).
- **U-e-67.** MM-62: the free module on the set {CC, ZZ, RR}.
- **U-e-68.** MM-63: the tensor algebra T(ℤ³) has infinite ℤ-rank, algebra rank 3 and the degree-0, 1, 2 pieces.
- **U-e-69.** MM-66: T(ℤ²) is infinite and not commutative.
- **U-e-70.** MM-67: `tensor_module(p, q)` (value under-specified).
- **U-e-71.** MM-68: the functional [1,2,3] applied to (1,1,1) is 6.
- **U-e-72.** MM-69: a ∧ a = 0.
- **U-e-73.** MM-71: the graded pieces, the generators and the determinant module of Λ(ℤ³).
- **U-e-74.** MM-72: Λ(ℤ³) has ℤ-rank 8 and algebra rank 3.
- **U-e-75.** MM-74: S(ℤ³) ≅ ℤ[a,b,c].
- **U-e-76.** MM-75, corrected: in S(M), the product a·b is not the tensor a ⊗ b; it is the image of a ⊗ b under T(M) → S(M). The source asserts a·b = a ⊗ b, which is false.
- **U-e-77.** MM-76: S⁰, S¹ and S² of ℤ³; S² has rank 6.
- **U-e-78.** MM-77: rank Sⁿ(ℤ³) = C(n+2, 2).
- **U-e-79.** MM-78: S(M) is commutative.

**`M/tests/sage_spec/misc.sage` (MI)** — all *Audits:* A3.

- **U-e-80.** MI-2: (ℤ/2)² ≇ ℤ/4.
- **U-e-81.** MI-3: ℤ and ℤ/2 are ℤ-modules; ℤ/2 is a ℤ/2-module.
- **U-e-82.** MI-6: ℤ/2 is a field; ℤ/4 is not.
- **U-e-83.** MI-8: ℤ³/2ℤ³ ≅ ℤ³ ⊗ ℤ/2.
- **U-e-84.** MI-9: the free and torsion parts of ℤ² ⊕ ℤ/5 and of ℤ³ ⊕ ℤ/7.
- **U-e-85.** MI-11: rank(ℤ² ⊗ ℤ³) = 6.
- **U-e-86.** MI-13: the functional with images (1, 3, 5).
- **U-e-87.** MI-14: in ℚ/ℤ, ½ ≡ 3/2, and the lift lies in [0, 1).
- **U-e-88.** MI-15: the completion of ℤ at 5 is ℤ₅.
- **U-e-89.** MI-16: ℤ³ ⊗ ℤ₅.
- **U-e-90.** MI-18: Frac(ℤ₅) = ℚ₅.
- **U-e-91.** MI-19: ℤ[1/5] contains 1/5 and does not contain 1/3.
- **U-e-92.** MI-26: ℤ⁴ completed at 2.
- **U-e-93.** MI-27: Hom(ℤ², ℤ²) is a ℤ-module.
- **U-e-94.** MI-28: the swap on ℤ².
- **U-e-95.** MI-30: diag(2, 3) has cokernel ℤ/2 ⊕ ℤ/3.
- **U-e-96.** MI-31, corrected: the invariant factors of the cokernel of diag(2, 3) are (6), since ℤ/2 ⊕ ℤ/3 ≅ ℤ/6. The source gives invariants [2, 3], which is false.
- **U-e-97.** MI-32: a morphism with a malformed codomain is rejected (the source specimen is malformed; correct form under-specified).
- **U-e-98.** MI-33: End(M) is a monoid and Aut(M) is a group.
- **U-e-99.** MI-34: the natural map ℤ³ → ℤ² with matrix [I | 0] (the source specimen is malformed; correct form under-specified).
- **U-e-100.** MI-35: ℤ → ℤ/2 has kernel 2ℤ.
- **U-e-101.** MI-36: multiplication by 2 on ℤ has kernel 0 and cokernel ℤ/2.
- **U-e-102.** MI-37: ℤ/4 as a set (value under-specified).

**`M/tests/sage_spec/category_construction_spec.sage` (CS)** — all *Audits:* A3. A3's corrections are applied.

- **U-e-103.** CS-2: ℤ is a GCD domain, a UFD and Euclidean.
- **U-e-104.** CS-5: ℚ is a global field.
- **U-e-105.** CS-7: 𝔸 (real algebraic numbers) is a real field and not algebraically closed.
- **U-e-106.** CS-9: ℚ̄ is algebraically closed and not a number field.
- **U-e-107.** CS-11: ℝ is a real field and complete. The source also places ℝ in LocalFields; whether ℝ is a local field depends on the definition (CT-7 makes local fields discretely valued, which excludes ℝ). See U-e-142.
- **U-e-108.** CS-12, corrected: ℝ is not a global field. The source places ℝ in `GlobalFields().Archimedean`, which is false.
- **U-e-109.** CS-14: ℂ is a complex field, algebraically closed and complete (the LocalFields placement as in U-e-107).
- **U-e-110.** CS-15, corrected: ℂ is not a global field.
- **U-e-111.** CS-17: RDF and CDF are a real and a complex field and complete.
- **U-e-112.** CS-18: the symbolic ring SR (labels under-specified).
- **U-e-113.** CS-19: 𝔽₂ (labels under-specified).
- **U-e-114.** CS-22: GF(9) and GF(25) (labels under-specified).
- **U-e-115.** CS-26: the global, quadratic and cyclotomic field labels.
- **U-e-116.** CS-28: ℤ[i] is integrally closed.
- **U-e-117.** CS-29: the ring of integers of ℚ(ζ₇) (labels under-specified).
- **U-e-118.** CS-31: ℤ[1/2] (labels under-specified).
- **U-e-119.** CS-32: ℤ₅ (labels under-specified; the nearest active assertion is for p = 3).
- **U-e-120.** CS-33: ℚ₅ is a local field.
- **U-e-121.** CS-34, corrected: ℚ₅ is not a global field.
- **U-e-122.** CS-36: ℚ[x] is a GCD domain, a UFD, Euclidean and a polynomial ring.
- **U-e-123.** CS-38: ℚ[x,y] is a UFD and not Euclidean.
- **U-e-124.** CS-40: ℤ[x] is a UFD.
- **U-e-125.** CS-42: 𝔽₅[x] is a UFD and Euclidean.
- **U-e-126.** CS-43, corrected: 𝔽₅[x] is infinite. The source places it in Finite, which is false.
- **U-e-127.** CS-45: ℚ[t, t⁻¹] is a domain and a UFD.
- **U-e-128.** CS-48: ℚ[[t]] is a valuation ring in the power-series family.
- **U-e-129.** CS-53: the category of fraction fields; ℚ(t) is not a number field.
- **U-e-130.** CS-55: ℚ[x]/(x²+1) is a number field.
- **U-e-131.** CS-56: the alternative presentation F25_alt of 𝔽₂₅ (labels under-specified).
- **U-e-132.** CS-57: ℤ × ℚ and 𝔽₂ × 𝔽₃ (labels under-specified).
- **U-e-133.** CS-59: M₂ₓ₃(ℚ) (labels under-specified).
- **U-e-134.** CS-61: the ideal (x², xy) (labels under-specified).
- **U-e-135.** CS-63: ℚ[x,y]/(x) (labels under-specified).
- **U-e-136.** CS-66: the combinatorial free module on {a,b,c} over ℚ.
- **U-e-137.** CS-67: a submodule S ⊂ ℤ³ and the quotient ℤ³/S.
- **U-e-138.** CS-68 and CS-69: kernel, column module and cokernel of a matrix over ℤ and over ℚ (values under-specified).
- **U-e-139.** CS-73: the exterior algebra on 3 generators.
- **U-e-140.** CS-75: `SymmetricFunctions` (labels under-specified).
- **U-e-141.** CS-76: ObjectsUnder and ObjectsOver memberships.

**`M/tests/sage_spec/category_construction_structure_spec.sage` (CT)** — all *Audits:* A3. CT-3 … CT-8 and CT-10 are the theorems U-d-11 and U-d-12; the specimens are:

- **U-e-142.** CT-7: local fields are discretely valued and complete. This contradicts CS-11 and CS-14, which place ℝ and ℂ in LocalFields; one convention must be chosen before either is admitted.
- **U-e-143.** CT-11b: the other labels of the singleton categories (under-specified).
- **U-e-144.** CT-12b: ℤ is Euclidean.
- **U-e-145.** CT-13b: ℚ is a global field.
- **U-e-146.** CT-14: ObjectsUnder and ObjectsOver memberships.
- **U-e-147.** CT-15: ℚ̄ labels.
- **U-e-148.** CT-16: ℝ and ℂ labels.
- **U-e-149.** CT-17: SR labels.
- **U-e-150.** CT-20: GF(9) labels.
- **U-e-151.** CT-23b: O_{ℚ(ζ₇)} labels.
- **U-e-152.** CT-24: ℤ₅ and ℚ₅ labels.
- **U-e-153.** CT-25: Euclidean and UFD labels, and membership in PolynomialRingsOver.
- **U-e-154.** CT-27b: ℚ[[t]] is discretely valued and in its family.
- **U-e-155.** CT-31: F25_alt labels.
- **U-e-156.** CT-32: 𝔽₂ × 𝔽₃ labels.
- **U-e-157.** CT-34: 6ℤ as a subobject of ℤ.
- **U-e-158.** CT-35: ⟨(2,0), (0,3)⟩ ⊂ ℤ² and its quotient ℤ/2 ⊕ ℤ/3.
- **U-e-159.** CT-36: the kernel, column module and cokernel of [[2,4],[0,6]].

**`M/tests/sage_spec/category_examples_spec.sage` (CE)** — all *Audits:* A3.

- **U-e-160.** CE-2: ℤ is Euclidean, a UFD, of class number 1, not local, not Artinian.
- **U-e-161.** CE-3b: ℚ is a global field.
- **U-e-162.** CE-4: ℚ̄ (labels under-specified).
- **U-e-163.** CE-5: ℝ and ℂ as local archimedean fields; the same LocalFields convention question as U-e-142 (A3 lists "LocalFields vs ℝ, ℂ" among the corrections needed before admission).
- **U-e-164.** CE-6b: ℤ[i] is Euclidean.
- **U-e-165.** CE-7: the Eisenstein integers are Euclidean with class number 1.
- **U-e-166.** CE-8b: O_{ℚ(√−5)} is not a UFD.
- **U-e-167.** CE-11: ℤ/4 (labels under-specified).
- **U-e-168.** CE-12b: ℤ/6 is Artinian and reduced.
- **U-e-169.** CE-13: the Chinese remainder theorem for ℤ/6 and ℤ/12.
- **U-e-170.** CE-14b: the Krull dimension of ℤ[x,y] is 3.
- **U-e-171.** CE-15: ℚ[x] is Euclidean.
- **U-e-172.** CE-16b: ℚ[x,y] and ℤ[x] are UFDs.
- **U-e-173.** CE-17: the Hilbert basis theorem for R[x].
- **U-e-174.** CE-18: heights of primes in ℚ[x,y,z].
- **U-e-175.** CE-19: ℤ localized at ℤ∖{0} is ℚ.
- **U-e-176.** CE-20: ℤ_(3) is a DVR.
- **U-e-177.** CE-22: ℤ[x]_(2) is a UFD.
- **U-e-178.** CE-23b: ℤ[x]_(2) has depth 2.
- **U-e-179.** CE-24: the completion of ℤ_(5) is ℤ₅.
- **U-e-180.** CE-25: the completion of ℚ[x]_(x) is ℚ[[x]].
- **U-e-181.** CE-26b: ℚ[[x,y]] is regular.
- **U-e-182.** CE-27: 𝔽₅[[t]] is a DVR.
- **U-e-183.** CE-28: 𝔽₅((t)) is a local field.
- **U-e-184.** CE-30: ℚ₅ (labels under-specified).
- **U-e-185.** CE-31b: ℚ[x]/(x²) is irreducible (its spectrum), of depth 0, and not regular.
- **U-e-186.** CE-32b: ℚ[x,y]/(xy) is reduced and not irreducible.
- **U-e-187.** CE-33: the node ℚ[x,y]/(xy) localized at the origin.
- **U-e-188.** CE-34: `InfinitePolynomialRing` is not Noetherian.
- **U-e-189.** CE-35: ℚ × 𝔽₅.
- **U-e-190.** CE-36: dim(ℤ × ℚ[x]).
- **U-e-191.** CE-37: ℚ[x]/(x(x−1)) ≅ ℚ × ℚ.
- **U-e-192.** CE-38: the ideal (6, 10) of ℤ equals (2) and is free of rank 1.
- **U-e-193.** CE-39: (x, y) ⊂ ℚ[x,y] is not principal.
- **U-e-194.** CE-40: multiplication by 6 on ℤ.
- **U-e-195.** CE-41: multiplication by x on ℚ[x]/(x²).
- **U-e-196.** CE-42: the maximal ideal and the residue field of ℤ₅.
- **U-e-197.** CE-43 … CE-47: the ring maps evaluation at 0, derivative, Frobenius, f ↦ f⁵ over ℚ, and n ↦ 2n (the source's expected verdicts are under-specified; of these maps, evaluation at 0 and the Frobenius of an 𝔽_p-algebra are ring homomorphisms, while the derivative, f ↦ f⁵ over ℚ and n ↦ 2n are not).
- **U-e-198.** CE-51: (x) ⊂ ℤ[x] has height 1.

**`M/tests/category_specs/test_spec_obligations.py` (SO)** — all *Audits:* A3.

- **U-e-199.** SO-1 (L29–32, 86–87): ℤ² is free and finitely presented.
- **U-e-200.** SO-3 (L38–41, 83–84): the ideal (6) has generator 6.
- **U-e-201.** SO-4b: GF(7), GF(11) and ℤ₅ are rings.
- **U-e-202.** SO-8 (L108–116): `VectorSpace(QQ, 4)`.
- **U-e-203.** SO-9 (L118–123): the combinatorial free module over ℚ on ℤ is free and not finitely presented.
- **U-e-204.** SO-10b: `MatrixSpace(ZZ, 2, 3)` is free and finitely presented.
- **U-e-205.** SO-14 (L165–172): ℤ/9 has order 9 and is finitely presented.

### cas-dsl#8: lattices, forms, groups

- **U-e-206.** ⟨2⟩ ⊕ U has |det| = 2 (Gram determinant −2) and discriminant group of order 2. The source writes "disc = 2"; a specimen must state which invariant. — *Source:* `M/category_specs/lattices/category_obligations.sage`. — *Audits:* A1.
- **U-e-207.** Gluing ⟨4⟩ along the order-2 element e/2 = 2g of its discriminant group (g = e/4) gives the overlattice ⟨1⟩, Gram [[1]]. — *Source:* `M/category_specs/lattices/category_obligations.sage`; `M/tests/…/category_obligations.sage` (A3 S7). — *Audits:* A1; A3 (S7).
- **U-e-208.** The torsion form diag(½, ½) on (ℤ/2)² with the swap: an element orbit of size 2, one orbit on the relevant subsets, trivial stabilizer. — *Source:* `M/category_specs/lattices/category_obligations.sage`. — *Audits:* A1.
- **U-e-209.** S2: the Gram matrix of U ⊗ ℚ. — *Source:* `M/tests/…/category_obligations.sage`. — *Audits:* A3.
- **U-e-210.** S3c: (A₂^#)^# = A₂. — *Audits:* A3.
- **U-e-211.** S4b: 2·id on a lattice is rejected as a form morphism (it does not preserve the form). — *Audits:* A3.
- **U-e-212.** S5: the discriminant group of [[4,2],[2,−4]] is ℤ/2 ⊕ ℤ/10 (Gram determinant −20). — *Audits:* A3.
- **U-e-213.** S6: |O(q)| = 6 for the torsion quadratic form of A₁³, diag(½,½,½) on (ℤ/2)³. — *Audits:* A3.
- **U-e-214.** The free part of a lattice with torsion (src.bak). — *Source:* `M/src.bak/…/bilinear_modules.py`. — *Audits:* A3.
- **U-e-215.** U ⊕ U has rank 4; U has infinite cardinality. — *Source:* `M/src.bak/…/bilinear_modules.py`. — *Audits:* A3.
- **U-e-216.** e ∈ U has divisibility 1 and is primitive. — *Source:* `M/src.bak/…/free_bilinear_modules.py`. — *Audits:* A3.
- **U-e-217.** det A₁ = −2 (negative-definite convention); ℤ = ⟨1⟩ is odd; the quadratic Gram matrix of E₈ has diagonal 1. — *Source:* `M/src.bak/categories/lattices.py`. — *Audits:* A3.
- **U-e-218.** The bilinear Gram matrix of E₈ is twice its quadratic Gram matrix. — *Source:* `M/src.bak/…/quadratic_modules.py`. — *Audits:* A3.
- **U-e-219.** U ⊗ ℚ and U ⊗ ℝ have signature (1,1); U and L^# are rational lattices; the orthogonal complement of span(e) in U ⊗ ℚ is span(e). — *Source:* `M/src.bak/…/rational_lattices.py`. — *Audits:* A3.
- **U-e-220.** The rational Gram matrix of F₄ has entries ½. — *Source:* `M/src.bak/core/rational.py`. — *Audits:* A3.
- **U-e-221.** The Gram matrices of B₃ and C₃; the Gram matrix of F₄(2) is integral; the G₂ constructor gives [[−2,3],[3,−6]]. — *Source:* `M/src.bak/…/lattices_written_spec_backup.py`. — *Audits:* A3.
- **U-e-222.** O(U(2)) ≅ (ℤ/2)², with a witness. — *Source:* codex `.sage` file in `M/src.bak` (C1). — *Audits:* A3.
- **U-e-223.** In O(U), Stab(e+f) = ⟨swap⟩ and Stab(e−f) = ⟨−swap⟩. — *Source:* codex `.sage` (C10). — *Audits:* A3.
- **U-e-224.** The hyperbolic space of U is H¹ (one sheet of the hyperbola). The source comment "complex upper half plane" is wrong. — *Source:* codex `.sage` (C14). — *Audits:* A3.
- **U-e-225.** ⟨−2⟩: O(L) contains the map 1 ↦ −1 and SO(L) does not; ⟨−4⟩: O(L) contains 1 ↦ −1 and the discriminant kernel does not. — *Source:* `M/tests.bak/test_dawes_orbit_backend.py`. — *Audits:* A3.
- **U-e-226.** U ⊕ U(2): the summand embeddings are primitive; the cokernel of each is the other summand; the summands are mutual orthogonal complements; the sum of the embeddings is an isomorphism of index 1; (U ⊕ U(2))/U ≅ U(2). — *Source:* `M/tests.bak/…/interface_extensions.sage`. — *Audits:* A3.
- **U-e-227.** O(U(2)) = {±I, ±swap} = ⟨−I, swap⟩ ≅ (ℤ/2)², finite; the swap built from a matrix; centralizer(−I); the identity lies in the kernel; a raw matrix is not a morphism. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-228.** U(2): Stab(e) and Stab(ℤe); the isotropic orbits {e′} and {0} ∪ {ne′}. — *Source:* `M/tests.bak/…/interface_extensions.sage`. — *Audits:* A3.
- **U-e-229.** The swap is an involution and a permutation, not a shear. — *Source:* `M/tests.bak/…/interface_extensions.sage`. — *Audits:* A3.
- **U-e-230.** The Coxeter diagram equals the Dynkin diagram for C₃, E₈, F₄ and G₂. — *Source:* `M/tests.bak/…/interface_extensions.sage`. — *Audits:* A3.
- **U-e-231.** The Eichler group E(U) is trivial; for e isotropic and r ⊥ e with r² = −2, t_{e,r} = s_{r+e} s_r and t ∈ E(L). The writing statement is U-h-33. — *Source:* `M/tests.bak/…/interface_extensions.sage`; `P/deleted-history/plans/category_specs/` P05:626, P5:648. — *Audits:* A3; A9 (#14).
- **U-e-232.** ℤ has Gram [1] and ℤ(2) has Gram [2]. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-233.** II(0,8) ≅ E₈ (sage-extensions `lattices.py:3857-3861` refuses II(0,8)); II(3,19) ≅ the K3 lattice; I(1,10) has signature (1,10). — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-234.** The identity of the K3 lattice has image ≅ K3 and orthogonal complement of rank 0. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-235.** On A₂ with −I: invariant lattice of rank 0; coinvariant lattice of full rank with the same Gram matrix; the centralizer of −I contains −I. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-236.** On A₁ ⊕ A₁ with diag(1, −1): invariant and coinvariant ranks 1 and 1; the swap is in O and not in the centralizer. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-237.** On U: the intersection of the centralizer of −I with Stab(e₁) contains I and not −I. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-238.** [[−2]] is an integral form; [[−1,½],[½,−1]] is only rational; F₄ is defined rationally and integrally alike; the Gram matrix of U(½); the Hom identity is the identity matrix. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-239.** Named routing: A₁ ≅ ℤ(2) up to the sign convention of `SE/lattices.py:3785`; −A₁, −E₈ and U. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-240.** A_n for n = 8, 9, 10: discriminant form q = −n/(n+1) for n ≥ 3, the sign of the determinant, norms and divisibilities. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-241.** B_n (n = 2 … 10): the determinant, odd, trivial discriminant group. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-242.** C_n: the determinant; discriminant ℤ/4 with ⟨−n/4⟩ or (ℤ/2)². — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-243.** D_n for n = 8, 9, 10: the discriminant form and the sign of the determinant. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-244.** E₆ and E₇: discriminant forms ⟨2/3⟩ and ⟨1/2⟩ (signs as in the source). — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-245.** F₄: divisibilities (2, 2, 1, 1) and discriminant group (ℤ/2)²; G₂: divisibilities (1, 3) and discriminant form ⟨4/3⟩. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-246.** ℤ ≇ U; ℤ ≇ A₁; ⟨2⟩ ⊕ ⟨2⟩ and ⟨1⟩ ⊕ ⟨4⟩ have the same rank, signature and determinant but discriminant groups (ℤ/2)² and ℤ/4, so they are not isometric. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-247.** In the K3 lattice, the orthogonal complement of the first U is U² ⊕ E₈(−1)²; E₈ ⊕ E₈ and D₁₆⁺ lie in the same genus. — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-248.** The centralizer generators TL23–TL31 lie in O(A₂). — *Source:* `M/tests.bak/`. — *Audits:* A3.
- **U-e-249.** CX-1: A₄ is spanned by its roots, with index 1. — *Source:* `M/tests/sage_spec/coxeter.sage`. — *Audits:* A3.
- **U-e-250.** CX-8: the simple roots are roots. — *Source:* `M/tests/sage_spec/coxeter.sage`. — *Audits:* A3.
- **U-e-251.** CX-12: the root set is closed under reflections, and reflections are integral isometries. — *Source:* `M/tests/sage_spec/coxeter.sage`. — *Audits:* A3.
- **U-e-252.** CX-15: W is generated by the simple reflections. — *Source:* `M/tests/sage_spec/coxeter.sage`. — *Audits:* A3.
- **U-e-253.** −id on A₂ is not in the discriminant kernel: A_{A₂} ≅ ℤ/3 and −id acts on it by −1. — *Source:* `P/deleted-history/plans/category_specs/` P05:772. — *Audits:* A9 (#20).
- **U-e-254.** For the degenerate sublattice ⟨e⟩ ⊂ U (e isotropic), the dual {x ∈ ℚe : b(x, e) ∈ ℤ} is ℚe. The A10 SPEC-1 worker counts row 58 absorbed, but A10 notes the example is stated nowhere. — *Source:* `P/` SPEC-1 card row 58 (`SPEC:717-730, 926-946`). — *Audits:* A10 (disagrees with its worker).

### cas-dsl#9: geometry

The A3 variety worker counts these owned at file level by cas-dsl#9; A3's merged report counts them gaps. All *Source:* `M/tests/…/variety_spec*` and fixture files (A3 worker `ae28c1194fb551cd7`). All *Audits:* A3.

- **U-e-255.** Affine: the node is an A₁ (ODP) singularity of multiplicity 2; set operations on the smooth locus, and SNC; the blowup of the node is smooth, normal and birational, has 2 components over the node, and is ≅ the normalization; the coordinate ring and the local ring at the node (dimension 1, not regular, not a UFD); V(x−y) is smooth and ≅ 𝔸¹; V(x−y, x+y) is a point with local ring ℂ.
- **U-e-256.** Ampleness: H on ℙ³ is ample, nef and big, and −H is anti-ample; on the Fermat quartic, K is nef, not ample and not big, and H is ample; on a quintic surface, K is ample and big; E on Bl₁ℙ² is not nef; on an Enriques surface, K is nef, not ample and not big.
- **U-e-257.** Automorphisms: an involution of ℙ¹ has order 2 and is neither symplectic nor non-symplectic; negation on a complex torus of dimension 2 is symplectic with 16 fixed points; φ₂ = diag(1,1,1,−1) on the Fermat quartic has order 2, is non-symplectic and fixes a curve; a symplectic involution has Lefschetz number 8.
- **U-e-258.** Automorphisms, corrected: the involution of Km(A) induced by −1 on A is the identity; φ₃ = diag(1, ζ₃, 1, 1) does not preserve the Fermat quartic; Aut of the Fermat quartic is infinite. The source states each of these falsely.
- **U-e-259.** Singularity resolutions, corrected: chains of (−2)-curves come from resolving surface ADE singularities (A₁, A₂, D₄, E₆), not curve germs. The source attributes them to curve germs.
- **U-e-260.** Blowups: Bl₁ℙ² has p_g = q = 0, χ(O) = 1, e = 4, E ≅ ℙ¹, h⁰(K) = 0, Noether's formula, the Hodge numbers and the plurigenera; Riemann–Roch on Bl₁ℙ²: χ(H) = 3, χ(−K) = 9, χ(E) = 1; Bl₆ℙ²: e = 9, h¹¹ = 7, and the source's six (−1)-curves (a general Bl₆ℙ² has 27; the specimen must name which six); Bl_kℙ² (k = 1 … 8): e = 3+k, h¹¹ = k+1; Bl₀𝔸²: its charts and E² = −1; the strict transform of the node is smooth and meets E in 2 points.
- **U-e-261.** Del Pezzo surfaces: Bl_nℙ² (n = 3, 4, 5) has degree 9−n and −K ample; the root systems A₁×A₂ … E₈; Bl₉ℙ² is not del Pezzo, K² = 0, −K not big; an infinitely-near blowup is weak del Pezzo with (−2)-curves orthogonal to −K; Enriques and quintic surfaces are not del Pezzo.
- **U-e-262.** Enriques surfaces: χ(O) = 1; plurigenera [1, 0, 1, 0, 1]; the K3 deck involution, the quotient, and Cartier branch and ramification divisors.
- **U-e-263.** Families: the section [0:1:0] of the Legendre family specializes; the quartic K3 family has general fibre a K3 with e = 24, p_g = 1, q = 0; a quartic family with singular special fibre, nontrivial monodromy, and H specializing; the conic pencil of genus 0 with a special fibre of two lines; V(T(x²+y²+z²)) is not flat; the double-cover model z² − f with R = f*B/2; a triple cover over a cubic; for a Lefschetz cubic fibration, e equals the number of nodal fibres; x³ − y² + t has general fibre of genus 1 and special fibre with an A₂ cusp (p_a = 1, p_g = 0); y² = x³ − t has cuspidal special fibre, discriminant {0} and j = 0; the nodal Weierstrass family; the period map is holomorphic.
- **U-e-264.** K3 surfaces: all plurigenera are 1; H is ample; χ(nH) = 2 + 3n² and χ(nH) = 2 + 4n² for the two polarizations of the source (both of the form 2 + n²H²/2, with H² = 6 and H² = 8).
- **U-e-265.** Linear systems: dim|O(d)| on ℙ² is (d+1)(d+2)/2 − 1 for d = 1 … 6; base-point free, very ample and with smooth general member for d ≤ 3; the Fermat quartic lies in |O(4)| (dimension 14) and a cubic does not; on ℙ¹×ℙ¹, dim|O(a,b)| = (a+1)(b+1) − 1, very ample iff a, b ≥ 1; membership of a (4,4) curve; a pencil of cubics has dimension 1 and a base locus of length 9; the anticanonical system on Bl_nℙ² has dimension 9−n and members of genus 1; on the quartic K3, |H| has dimension 3 and is very ample, (2H)² = 16 and dim|2H| = 9; rational normal curves of degree d = 2 … 5.
- **U-e-266.** Plane curves: lines and conics have genus 0; for the Fermat cubic, χ(dH) = 3d, the Hodge numbers and the Hilbert polynomial; for a plane quartic, K = O(1) and the plurigenera are [1, 3, 6, 10, 14]; the Fermat quintic has genus 6; g = (d−1)(d−2)/2 for d = 1 … 6.
- **U-e-267.** Projective spaces: ℙ² has K² = 9, Noether's formula, its Hilbert polynomial, χ(O(d)) and plurigenera; all invariants of ℙ³; the plurigenera, Hilbert polynomial and Hodge numbers of ℙ¹.
- **U-e-268.** Rationality: ℙ¹ and a conic are rational; an elliptic curve and a plane quartic are neither rational nor unirational; quadric and cubic surfaces are rational; a quartic surface is not rational; a quintic surface is neither rational nor unirational.
- **U-e-269.** Riemann–Hurwitz: the power maps of degree d = 2 … 7 have deg R = 2(d−1) and 2 branch points; hyperelliptic curves of genus g = 1 … 5 have deg R = 2g+2; an étale double cover of an elliptic curve; an étale 3:1 cover of a genus-2 curve has genus 4, from g_C = d(g_D − 1) + 1; a sextic branch curve has χ(B₆) = −18 and R = f*B/2; the double cover of ℙ¹×ℙ¹ branched in a (4,4) curve has e = 24 and χ(B) = −16; K_X = f*K_Y for étale covers; the quartic double plane has e = 10 and χ(B₄) = −4; the consistency loop.
- **U-e-270.** Singular curves: a nodal cubic has its Hodge numbers and κ = −∞; the projective closures of the affine node and cusp; a conic of two lines has p_a = 0, e = 3 and Hilbert polynomial 2t+1; A_n has Milnor number n (n = 1 … 10) and D_n has Milnor number n (n = 4 … 10); the Milnor fibre is a wedge of μ circles; the node has two preimages in the normalization; the triangle xyz has 3 nodes, p_a = 1 and a 3-cycle dual graph; the banana curve has 2 nodes and p_a = 1.
- **U-e-271.** Stability of curves: a smooth plane quartic of genus 3 is stable; the triangle is semistable and not stable; an elliptic curve with 3 rational tails is not semistable; a genus-2 curve and a ℙ¹ meeting in 3 points is stable; the banana and a ℙ¹ meeting an elliptic curve twice are semistable and not stable; a component meeting the rest in a single point is not semistable; ℙ¹ with n marked points is stable iff n ≥ 3; an elliptic curve is semistable and not stable, and a pointed elliptic curve is stable.
- **U-e-272.** Stability, corrected: the Hilbert polynomial (6t − 1)(g − 1) is that of the tricanonical model, not of the plane model. The source assigns it to the plane model.
- **U-e-273.** Surfaces in ℙ³: the quadric has e = 4 and χ(nH) = (n+1)²; the Fermat cubic has e = 9, h⁰(−K) = 4 and its χ; the Fermat quartic has χ(nH) = 2 + 2n² and lies in |4H|; the Fermat quintic has e = 55, p_g = 4, h¹¹ = 45 and its plurigenera; the Noether loop for d = 2 … 5.
- **U-e-274.** Toric varieties: ℙⁿ (n = 1 … 4) has n+1 fixed points and n+1 rays, is complete, smooth and given by a simplex; ℙ¹×ℙ¹ has 4 fixed points and ℙ¹×ℙ² has 6; the square polytope; the Hirzebruch surfaces F_n (n = 0 … 4) have 4 fixed points and 4 rays; toric blowups have n+3 fixed points; WP(1,1,2) has one ½(1,1) point; an elliptic curve, the genus-6 curve, a K3, an Enriques surface and the quintic threefold are not toric; toric Riemann–Roch h⁰(O_{ℙ²}(d)) and (a+1)(b+1) on ℙ¹×ℙ¹.
- **U-e-275.** Pairs: (ℙ², cubic) basics and a Cartier boundary; (ℙ², aL) is not stable; (C₅, 0) is stable, (E, 0) and (ℙ¹, 0) are not; the sextic surface with ½H is stable and slc; a K3 with ½D is klt, with D is lc and not klt, with a nodal D; a multi-component D on ℙ² is not stable.

## (f) sage-indefinite-port: fixtures, oracles, traps

- **U-f-1.** Õ⁺(U ⊕ U(2) ⊕ A₂): the indices 20 and 27 and its Tits building. — *Source:* `M/…/external/buildings.sage`. — *Audits:* A3 (G2).
- **U-f-2.** Õ⁺(U ⊕ U(m) ⊕ A₂) for general m. — *Source:* `M/…/external/buildings.sage`. — *Audits:* A3 (G2).
- **U-f-3.** The shear isometry of I_{1,8}: isometric and odd. — *Source:* `M/tests.bak/` (A3 G2). — *Audits:* A3 (G2).
- **U-f-4.** The facet, cusp and Vinberg-vector counts derived from the Scharlau–Kirschmer table. The table import is U-g-1. — *Source:* `M/…/fixtures/lorentzian_lattices.json`; `P/deleted-history/theory/computations/fixtures/lorentz/`. — *Audits:* A3 (G2).
- **U-f-5.** Brandhorst–Mezzedimi fixtures: the 360 hyperbolic lattices of rank ≥ 3 with virtually solvable Aut(D_L), of which 118 have finite Aut, 194 are parabolic and 48 hyperbolic; the K3 corollary, 359 lattices with abelian rank ≤ 8; the rank-3 Gram enumeration [[−2,a,b],[a,−2,c],[b,c,−2]]. — *Source:* `P/deleted-history/theory/papers/notes/brandhorst_2025…:55`. — *Audits:* A9 (#21).
- **U-f-6.** Dawes 2016 cusp counts: the numbers of 0- and 1-cusps of L_{6,2p²} for p = 1, 3, 5 through the Lemma 5.2 normal form. The source gives no values. — *Source:* `P/deleted-history/theory/papers/notes/dawes_2021…:39`. — *Audits:* A9 (#22).
- **U-f-7.** Shimada 2013 fixtures: the NS Gram [[−2,0,1],[0,−2,1],[1,1,−2]]; the singular K3 with T_X = [[2,1],[1,6]] has 767 generators and at most 347 smooth rational curves modulo Aut; discriminants 3, 4, 7 and 8 as prior cases. — *Source:* `P/deleted-history/theory/papers/notes/shimada_2013…:72`. — *Audits:* A9 (#23).
- **U-f-8.** Peters–Sterk 2024 §19.4 Vinberg run for L = I^⊥/I = E₈(−1)² ⊕ U ⊕ ⟨v⟩, v² = −2 (rank 19, signature (1,18)), control vector x = e+f. Simple roots by distance: 0: α₁…α₈, α′₁…α′₈, f−e, v; ½: ω₈+e, ω′₈+e, −v+e; 8: ω₁+ω′₁+2e+2f−v; 72: β = 2ω₂+2ω′₇+6e+6f−3v and β′ = 2ω′₂+2ω₇+6e+6f−3v. b(β,β′) = b(β,v) = b(β′,v) = 6; the three distance-½ roots are mutually orthogonal, orthogonal to α₁…α₇ and α′₁…α′₇, and pair +1 with f−e. Maximal parabolic subdiagrams Ã₁₇, Ẽ₈+Ẽ₈+Ã₁, D̃₁₆+Ã₁, D̃₁₀+Ẽ₇; the dashed vertices span a hyperbolic plane with complement A₁₁ ⊕ E₆ (Figure 19.4.1). A9 names `PORT/tests/acceptance/test_reflective.sage`; A10 names `W/coble/compactifications/reflection-groups-and-vinberg.md` or a port fixture. — *Source:* `P/deleted-history/theory/backends/vinbergs_algorithm/AGENTS.md:82-170`; `P/agents/memories/theory/backends/vinberg-algorithm.md:82-127`. — *Audits:* A9 (#24); A10 (E18).
- **U-f-9.** [[0,3],[3,0]] ≅ [[0,3],[3,6]] through P = [[0,1],[1,1]] (Pᵀ G P = [[0,3],[3,6]], checked by hand by A9). — *Source:* `P/deleted-history/theory/backends/indefinite-isometry.md:130`. — *Audits:* A9 (#26).
- **U-f-10.** Build trap: the build needs `boost/archive/tmpdir.hpp`. — *Source:* `P/deleted-history/theory/backends/indefinite-isometry.md:170`. — *Audits:* A9 (#27).
- **U-f-11.** OSCAR conventions: `root_lattice(:E, 8)` is positive definite and the negative form is `root_lattice(:E, 8, -1)`; `primitive_embeddings` has the modes `:emb` (embeddings up to isomorphism) and `:sub` (primitive sublattices). A4 names TRAPS or a port issue. — *Source:* `M/theory/foundations/reflective-two-elementary-lattices.md:27-33, :805-809`. — *Audits:* A4 (F).
- **U-f-12.** OSCAR `TorQuadModule` has no orbit or stabilizer of a subset. — *Source:* `P/` SPEC-5 specs. — *Audits:* A10 (A19).

## (g) lattice-database

- **U-g-1.** Import the Scharlau–Kirschmer reflective Lorentzian table into `lattice-database/sources/<table>/` from the upstream List and Gram files in `P/deleted-history/theory/computations/fixtures/lorentz/` (18 pairs, N = 3 … 19 and 21; 675 records; every Gram matrix symmetric with determinant −(listed value)). Records per N: 3: 202, 4: 61, 5: 80, 6: 53, 7: 77, 8: 38, 9: 50, 10: 24, 11: 27, 12: 15, 13: 17, 14: 8, 15: 10, 16: 2, 17: 5, 18: 2, 19: 3, 21: 1. Do not import from `lorentzian_lattices.json`: of its 674 records, 212 have no Gram matrix and 237 have a Gram determinant different from the stated one; it lacks II_{17,1}(2⁶) (det 64, 90 897 634 cusps, `List17:6`); its `gram_matrix` values are mis-paired (for example `lorentz_3_det3_0` carries the det −36 matrix, and the det −3 matrix is absent; A9 confirmed this for n = 3). The upstream site is offline (`Lorentz.zip` returns 404; the Wayback Machine holds only `index.html`). — *Source:* `P/deleted-history/theory/computations/fixtures/lorentz/`; `M/…/fixtures/lorentzian_lattices.json`. — *Audits:* A3 (G2′); A9 (#29, #30); run checks in `RD/work.md`.
- **U-g-2.** The Lorentz README count table: A9 finds that its total says 781 while its values sum to 681; the run checks find each per-N count one higher than the files give (675 records in all). The maintained copy, wherever it is kept, must be checked against the files. — *Source:* `P/deleted-history/theory/computations/fixtures/lorentz/README*`. — *Audits:* A9 (#37); run checks in `RD/work.md`.

## (h) research `writing/`: statements with a source in hand

- **U-h-1.** Beside `prop:fixed-norm-orbit-finiteness` in `W/lattice-theory/embeddings-and-overlattices.md`: Siegel's main theorem (Schulze-Pillot 2004, pp. 305–306), Kitaoka, and the MathOverflow answers (Verbitsky, Rydin Myerson). — *Source:* `M/theory/…/finiteness-orbits-indefinite-lattices.md:11-30`. — *Audits:* A4 (A).
- **U-h-2.** In `W/lattice-theory/discriminant-forms-and-genus.md`: the Smith–Minkowski–Siegel mass formula m(f) = 2π^{−n(n+1)/4} ∏Γ(j/2) ∏_p 2m_p(f) with m_p = α_p/2; the masses of unimodular lattices through Bernoulli numbers (Conway–Sloane SPLAG ch. 16, Thms 1–2) and the values for n = 8, 16, 24; every nondegenerate finite quadratic form is A_L of an even lattice (Nikulin Thm 1.10.1). — *Source:* `M/theory/foundations/reflective-two-elementary-lattices.md:109-138, :1194-1195`. — *Audits:* A4 (B).
- **U-h-3.** In `W/lattice-theory/Lattices-and-Discriminant-Forms.md`: the scale ideal s(L) = ⟨Φ(x,y)⟩; the norm ideal n(L) = ⟨Φ(x,x)⟩ ⊆ s(L); the volume ideal v(L) = [L^# : L]_{O_E} and its rescaling rules. — *Source:* `M/theory/…/Lattices-and-Discriminant-Forms.md` (retired) :311-325, :709-725, :943-961, :1113-1129. — *Audits:* A4 (C).
- **U-h-4.** In `W/lattice-theory/arithmetic/eichler-transvections.md`: the hypotheses (L even, containing U ⊕ U) under which Eichler transvections generate Õ(L). — *Source:* retired `eichler-transvections` note :390-392 (A4). — *Audits:* A4 (D).
- **U-h-5.** At research#915 or the symmetric-spaces page: a generalized Kummer variety of dimension 2n has BBF lattice 3U ⊕ ⟨−2(n+1)⟩; on K3^[n]-type manifolds, Lagrangian fibrations correspond to nef primitive isotropic Picard classes. — *Source:* `M/theory/…` :470-480, :594-605 (A4 E). — *Audits:* A4 (E).
- **U-h-6.** In `W/coble/coble-surfaces/rational-sextic-calculations.md`: the isotropic anchors v = e₀ ± eᵢ in S_Co are the pullbacks of the pencils |H − Eᵢ|. — *Source:* `P/GOAL.md:203`. — *Audits:* A4 (G2).
- **U-h-7.** In the annotated bibliography: a reading note on Pieroni's thesis (isotropic-sequence extension, quintic models, classification of involutions, link to Enriques surfaces). — *Source:* retired annotated-bibliography index 101-106 (A4 I). — *Audits:* A4 (I).
- **U-h-8.** In the annotated bibliography: Nikulin's factor-groups paper (Nik79a in AE22's numbering; Doklady 248, 1979). — *Source:* retired annotated-bibliography index 85-88 (A4 I). — *Audits:* A4 (I).
- **U-h-9.** In `W/coble/computations/isotropic-orbits-and-tits-buildings.md`, beside `prop:dawes-building-descent`: the refinement also computes the G₁-orbits of primitive isotropic vectors from the G₂-orbits and a transversal of G₂/G₁. — *Source:* `dawes2022orbits_source_notes` 32-33 (A4 J). — *Audits:* A4 (J).
- **U-h-10.** In `W/…/Elements-and-Containment.md` (Subobjects): a subobject A ↪ X is all of X iff its inclusion is an isomorphism (the top subobject); disjoint and pairwise disjoint subobjects. — *Source:* `P/realset_update_session.md:93-96, 3963, 3988, 4270, 4309`. — *Audits:* A4 (K).
- **U-h-11.** Pieroni: the moduli space of ten-nodal rational sextics is U//PGL(2) with U open in Gr(3, H⁰(O_{ℙ¹}(6))) ≅ Gr(3,7), dim U = 12. — *Source:* `M/…/coble_literature_fixtures.json` (Pieroni 1271-1283). — *Audits:* A3 (G3).
- **U-h-12.** The fourth explicit ten-nodal sextic: parametrization P = t⁶−t⁵−t⁴+t, R = −t⁶−t⁵+t⁴+t²−1, Q = −t⁶+t⁵+t³−t²+1, with claimed implicit equation F = 137x⁶ − 79x⁵y − … − 13z⁶; claims: degree 6, irreducible, rational, p_a = 10, ten A₁ nodes in z = 1 over ℚ̄, none on z = 0, nonzero Hessian at each node, 20 ordered self-intersection parameter pairs, p_g = 0. Unverified; the source checks omit t = ∞ and [1:0:0]. A3 counts the P,R,Q curve (6 specimens) and the 137 curve (2 specimens) separately; A9 identifies the 137 equation as the implicit form of this parametrization, and `M/tests.bak/test_rational_sextic.py:6-8` has the same P, R, Q. Destination: beside `ex:two-more-explicit-ten-nodal-sextics` in `rational-sextic-calculations.md` with a certificate, or a named cas-dsl#9 row. — *Source:* `P/deleted-history/computations/verify_rational_sextic.sage:13-15`; `P/deleted-history/tests/fixtures/sage/enriques_coble.sage:91-108`; `…/singular_curves.sage`; `M/tests.bak/test_rational_sextic.py`. — *Audits:* A3 (G3); A9 (#4).
- **U-h-13.** RW-13: Stab(S) = Stab(T) = Cent(I). — *Source:* `M/tests/sage_spec/research_workflows.sage:103-105`. — *Audits:* A3 (G3).
- **U-h-14.** RW-15: the restriction of Cent(I_en) maps onto O(S_en) and onto O(T_en). — *Source:* `M/tests/sage_spec/research_workflows.sage:112-121`. — *Audits:* A3 (G3).
- **U-h-15.** RW-23: there are two Γ_En2-orbits of (−4)-vectors. The writing gives 2 orbits under O(T_En), a different group. — *Source:* `M/tests/sage_spec/research_workflows.sage:149-150`. — *Audits:* A3 (G3).
- **U-h-16.** The hyperbolic even 2-elementary lattices that embed primitively in the K3 lattice are exactly the invariants (r, a, δ) for which E(1, r−1, a, δ) and E(2, 20−r, a, δ) hold, 1 ≤ r ≤ 20, a ≤ min(r, 22−r): 75 triples. Destination `W/lattice-theory/classification/two-elementary-lattices.md`, and a cas-dsl#8 specimen. — *Source:* issue texts (A8 unit 10.12). — *Audits:* A8.
- **U-h-17.** Pieroni Thm 46: on an unnodal Coble surface with irreducible boundary, every isotropic sequence E₁, …, E_r with r ≤ 8 extends to a maximal sequence E₁, …, E₁₀. Destination `W/coble/coble-moduli/` or the annotated bibliography. — *Source:* `P/early-records/…/literature_connections.md:18-245`; `P/early-records/audit/literature_connection_audit.md:23`; `P/deleted-history/GAPS.md:14, :53`. — *Audits:* A9 (#1).
- **U-h-18.** Pieroni Prop 71 and Thm 72: on an unnodal Coble surface with irreducible Coble curve C, no involution fixes C, and every involution lifts a Bertini involution. — *Source:* as U-h-17 (`literature_connection_audit.md:36`). — *Audits:* A9 (#2).
- **U-h-19.** Pieroni §3.2, quintic Coble surfaces: the normalization of αX₀X₂²X₃² + βX₀X₁²X₃² + γX₀X₁²X₂² + X₁X₂X₃q = 0 in ℙ³, with plane model |6L − 2E₁ − … − 2E₇ − E₈ − E₉ − E₁₀|. — *Source:* as U-h-17 (`literature_connection_audit.md:46`). — *Audits:* A9 (#3).
- **U-h-20.** Sterk's Γ_En equals centralizer(ι) ∩ discriminant kernel ∩ Stab(h). Unverified; it may be equivalent to `prop:sterk-group-identification`. Destination `W/coble/computations/discriminant-form-descent.md:383` or `sterk-root-counts-and-computed-chambers.md:218`, after it is checked. — *Source:* `P/deleted-history/src/coble_geometry_foundation.py:1201`. — *Audits:* A9 (#5).
- **U-h-21.** Dawes Lemma 2.4. Setting of Algorithm 2.3: L even; v₁ non-isotropic with K₁ = v₁^⊥ indefinite; O(L) → O(q_L) surjective; 𝒜 ≤ O(q_L). If K₁ represents both 2 and −2, then v₁ ∼_{O_𝒜(L)} v₂ ⟺ v₁ ∼_{SO⁺_𝒜(L)} v₂ (a (−2)-reflection has determinant −1 and spinor norm −1). Destination `W/lattice-theory/arithmetic/spinor-norm.md` (A9) or `isotropic-orbits.md` beside `prop:dawes-orbit-decision` (A10). — *Source:* `P/agents/memories/theory/…/algorithms/dawes-nonisotropic-vector-orbits.md:386-396`; `P/deleted-history/theory/algorithms/buildings.md`. — *Audits:* A9 (#6); A10 (E8).
- **U-h-22.** Dawes Lemma 2.5: K indefinite with discriminant form q_K and signature (t₊, t₋); S = ⟨±2⟩; δ = q_S ⊕ (−q_K), or δ = ((q_S ⊕ (−q_K)) | Γ_γ^⊥)/Γ_γ; K unique in its genus; some lattice of the stated signature has discriminant form −δ. Then S ⊂ K; with Theorem 2.3 this gives the input of Lemma 2.4. Check the signature against [Daw22, Lemma 2.5] before transcribing. — *Source:* `P/agents/memories/theory/…/dawes-nonisotropic-vector-orbits.md:398-415`. — *Audits:* A10 (E9).
- **U-h-23.** Proof data of Dawes Example 2.6: L = U ⊕ A₃ with the Gram matrices of `ex:dawes-u-a3`; v₁ = (1,−1,0,0,0), v₂ = (1,0,1,0,0), v² = −2; G(K₂) = [[0,1,0,0],[1,−2,3,−1],[0,3,−6,2],[0,−1,2,−2]] (G(K₁) at source ~:640); D(K_i) ≅ C₂ ⊕ C₄ with q_{K₁}(a,b) = −3a²/2 − b²/4 − ab and q_{K₂}(a,b) = −3a²/2 − 3b²/4 (mod 2ℤ), so K₁ ≅ K₂ by Theorem 2.3; discriminant generators x₁ = ½(3,3,2,−2,4), x₂ = ¼(2,2,1,−2,3), y₁ = ½(1,0,−1,2,−2), y₂ = ¼(0,0,−1,2,−3); gluing subgroups H₁ ≅ H₂ ≅ ⟨(1,0)⟩; the induced θ is trivial on D(L), so v₁ ∼ v₂ under Õ(L), and Lemma 2.4 gives equivalence under S̃O⁺(L). The page states only the conclusion. — *Source:* `P/agents/memories/theory/…/dawes-nonisotropic-vector-orbits.md:600-774`. — *Audits:* A10 (E10).
- **U-h-24.** Dawes Lemma 3.6: for L = U ⊕ L₁ with L₁ = U ⊕ L₀ and {x₁, x₂} a canonical basis of the first U, O⁺(L) = ⟨t(x₁,v), t(x₂,v), O⁺(L₁) : v ∈ L₁⟩. `eichler-transvections.md` has only `thm:eichler-U-U`. — *Source:* `P/deleted-history/theory/algorithms/buildings.md:132-137`. — *Audits:* A9 (#7); A10 (E12).
- **U-h-25.** Dawes Lemma 3.8: for L′ split maximal and Π a totally isotropic plane with adapted basis (x₁ = e₁, x₃ = e₂; {x₁,x₂} and {x₃,x₄} canonical bases of the two U summands), L′₀ = ⟨x₅, …, x_{n+2}⟩ (the source writes 5, …, n): Stab_{O⁺(L′)}(Π) = ⟨t(x₁,x₄), t(x₂,x₃), t(x₁,x₃), t(x₁,v), t(x₃,v), O⁺(L′₀) : v ∈ L′₀⟩; the Jacobi group Γ^J(L′), the subgroup acting trivially on L′₀, is generated by the listed transvections. Destination `primitive-vector-stabilizer-generators.md`. — *Source:* `P/deleted-history/theory/algorithms/buildings.md:156-162`. — *Audits:* A9 (#8); A10 (E13).
- **U-h-26.** Dawes Lemma 3.9: for a maximal overlattice L ⊂ L′, Õ⁺(L) ⊂ O⁺(L′), and the line and plane stabilizers in Õ⁺(L) lie in those of O⁺(L′), all with finite index. Proof: with M the exponent of L′/L, L′(M) ⊂ L ⊂ L′; elements of O⁺(L′) stabilizing I = L/L′(M) ⊂ Q = L′/L′(M) lie in O⁺(L); the index is finite by orbit–stabilizer on subgroups of the finite group Q; generators follow by Schreier's lemma from Lemma 3.6. Destination `W/lattice-theory/unimodular-splittings-and-isotropic-orbits.md`. — *Source:* `P/deleted-history/theory/algorithms/buildings.md:169-177`. — *Audits:* A9 (#9); A10 (E14).
- **U-h-27.** Dawes Algorithm 3.2: plane orbits correspond to classes in gen(0, n−2, D(L′)), and the building is a star. Destination `isotropic-orbits-and-tits-buildings.md`. — *Source:* `P/deleted-history/theory/algorithms/buildings.md`. — *Audits:* A9 (#10).
- **U-h-28.** Dawes Algorithm 3.3: τ(x, y) through θ: SL₂ × SL₂ → O⁺(2U). The source derivation at `buildings.md:251-260` is garbled; re-extract from [Daw22]. Destination USI near :175. — *Source:* `P/deleted-history/theory/algorithms/buildings.md:251-260`. — *Audits:* A9 (#11).
- **U-h-29.** Dawes Lemma 3.10 (congruence level): L ⊂ L′ a maximal overlattice, M > 0 with L′(M) ⊂ L, N the exponent of L^∨/L′(M). SL₂(ℤ) ⊂ Stab_{O⁺(L′)}(Π) for every totally isotropic plane Π, through θ; Γ(N) ⊂ Stab_{Õ⁺(L)}(Π); the cosets Γ(N)\SL₂(ℤ) applied to e₁ give representatives of every Stab_{Õ⁺(L)}(Π)-orbit of isotropic lines in Π. Values: N = 3 for 2U ⊕ A₂; N = 6 for U ⊕ U(2) ⊕ A₂ and for 2U(2) ⊕ A₂. For 2U ⊕ ⟨−6⟩ ⊕ ⟨−2⟩ the source leaves M open; Example 4.3 gives L′/L ≅ ℤ/2, so M = 2. research#728 names the lemma only as prior art. — *Source:* `P/deleted-history/theory/algorithms/buildings.md:306-340`. — *Audits:* A9 (#12); A10 (E15).
- **U-h-30.** Dawes Algorithm 3.4 (coarsening ℬ(G₁) to ℬ(G₂)): G₁ ⊂ G₂ ⊂ O⁺(L) of finite index, G₁ ⊂ O⁺(L′) for a split maximal overlattice L′. Take a transversal ℋ of G₁ in G₂; for lines and planes separately, for each h ∈ ℋ and each pair of node classes [E₁], [E₂], find ĝ ∈ O⁺(L′) with ĝ(hE₁) = E₂ (Algorithm 3.3 for lines, the Jacobi-group generators for planes); take a transversal 𝒥 of Stab_{G₁}(hE₁) in Stab_{O⁺(L′)}(hE₁), and identify [E₁] with [E₂] if ĝ𝒥 ∩ G₁ ≠ ∅; the edges of ℬ(G₂) are the images of the edges of ℬ(G₁). Destination: a third item of `prop:dawes-building-descent`. research#728 names it only as prior art. — *Source:* `P/deleted-history/theory/algorithms/buildings.md:341-375`. — *Audits:* A9 (#13); A10 (E11).
- **U-h-31.** Dawes Example 4.1 (Vinberg chamber of U ⊕ A₂): Gram rows (0,1,0,0), (1,0,0,0), (0,0,−2,−1), (0,0,−1,−2); control vector x₀ = e₁+e₂; claimed simple roots v₁ = (1,−1,0,0), v₂ = (0,0,−1,0), v₃ = (0,0,0,1), v₄ = (0,1,1,−1) and O⁺(U ⊕ A₂) = W ⋊ ⟨j⟩ with j: (x₁,x₂,x₃,x₄) ↦ (x₁,x₂,−x₄,−x₃) [Daw22 eq. (13)]. The transcription is inconsistent: with this Gram, v₄² = −2 and (v₁, v₄) = +1, against the source's −6 and −1. Re-extract the roots from [Daw22 §4] before writing. — *Source:* `P/deleted-history/theory/algorithms/buildings.md:431-461`. — *Audits:* A10 (E16).
- **U-h-32.** Dawes Example 4.3: L = 2U ⊕ ⟨−6⟩ ⊕ ⟨−2⟩; D(L) ≅ C₂² ⊕ C₃ with q(a,b,c) = −a²/2 − 3b²/2 − 2c²/3 (mod 2ℤ); the isotropic elements are 0 and (1,1,0); with H = ⟨(1,1,0)⟩, H^⊥/H ≅ q_{A₂}; the maximal overlattice is 2U ⊕ A₂ (A₂ Gram [[−2,−1],[−1,−2]]) through (x₁,…,x₆) ↦ (x₁,x₂,x₃,x₄,−2x₅,x₆+x₅) (checked by hand by A10: norms −6 and −2, pairing 0, index 2). The building counts are already in a port fixture. A9 names port references (part of it is at `dawes-L2-boundary.md`); A10 names `W/`. — *Source:* `P/deleted-history/theory/algorithms/buildings.md:489-502`. — *Audits:* A9 (#25); A10 (E17).
- **U-h-33.** Eichler transvection as two reflections: for e isotropic and r ⊥ e with r² = −2, E_{e,r} = s_{r+e} ∘ s_r. Proof: with y = s_r(x), y·(r+e) = x·e − x·r, which gives x + (x·e)r + (x·e)e − (x·r)e. Also U has trivial Eichler group. Destination `eichler-transvections.md`. The specimen is U-e-231. — *Source:* `P/deleted-history/plans/category_specs/` P05:626, P5:648; `P/` MWF row 84. — *Audits:* A9 (#14); A10 (E3).
- **U-h-34.** The isometry morphisms Mor(L, L′) of formed modules are contained in the R-linear morphisms of the underlying modules. — *Source:* `P/` SPEC-2 card; SPEC-4 G4. — *Audits:* A10 (E1).
- **U-h-35.** The discriminant convention (−1)^r·det of the writing, set against Sage's (−1)^⌊rank/2⌋·det (U-a-62). — *Source:* `P/` SPEC-1 card. — *Audits:* A10 (E2).
- **U-h-36.** For a lattice L with Gram matrix G, the sublattice n·L has Gram matrix n²G, so n·L ≅ L(n²); the twist L(n) has Gram matrix nG. A10's worker counted MWF row 23 absorbed; A10 reclassified it a gap. The naming rule is U-b-3. — *Source:* `P/` MWF row 23; vault legacy card (VAULT-LEGACY row 73). — *Audits:* A10 (E5).
- **U-h-37.** General cokernel descent to K/R and K/2R. — *Source:* vault legacy card (VAULT-LEGACY row 61). — *Audits:* A10 (E6).
- **U-h-38.** An isometry g of L acts trivially on A_L iff g·x − x ∈ L for the generators x of L^# given by the rows of G⁻¹. — *Source:* vault legacy card (VAULT-LEGACY row 62). — *Audits:* A10 (E7).

## (i) research open questions

- **U-i-1.** The Steiner sextic as a source of explicit ten-nodal rational sextics. Destination `W/open-questions.md` or the owning issue. — *Source:* `P/GOAL.md:93`. — *Audits:* A4 (G1).

## (j) research policy and docs

- **U-j-1.** `tests/constructions/CONTRIBUTING.md`: group tests by family and state invariants as functions of the family parameter. — *Source:* `M/tests/LATTICE_TEST_STYLE.md`. — *Audits:* A5 (G).
- **U-j-2.** `docs/sage-inventory` generator (it now records only axioms and constructions) should record method surfaces: `Sets.ParentMethods.an_element` is cached and `is_parent_of` does no coercion; `_test_elements_eq_*`; `FiniteSets` extra supercategories (Subquotients adds FiniteSets; Algebras adds `ModulesWithBasis(R).FiniteDimensional()`); category method surfaces and `required_methods()`; Subobjects and Quotients supercategories join Subquotients; `CartesianProductsCategory` is idempotent; `SetsWithGrading`; `Posets` requires `le`; `LatticePosets` requires `meet` and `join`; the FinitePoset, semilattice and FiniteLatticePoset surfaces; `MetricSpacesCategory` joins `Topological()`; MetricSpaces homsets are the 1-Lipschitz maps. — *Source:* SAGE-INV(sets), SAGE-INV(posets), SAGE-INV(topological_spaces). — *Audits:* A5 (E).
- **U-j-3.** `docs/sage-inventory` lacks the Sage module files `free_module_pseudohomspace`, `free_module_pseudomorphism`, `filtered_vector_space`, `multi_filtered_vector_space`, `ore_module_element`, `complex_double_vector`, `diamond_cutting`, `misc` and `module_functors`. — *Source:* `CARD/` modules mapping. — *Audits:* A6 (R1).
- **U-j-4.** `references/lattice-engines/method-inventories/crystallographic_stack/`: the CARAT command-line interface: formats, flags, the dimension ≤ 6 limit and integer overflow, and Examples 2–4. — *Source:* `P/deleted-history/theory/backends/carat.md:81-270`. — *Audits:* A9 (#28).
- **U-j-5.** research `CONTRIBUTING.md`: Magma, Mathematica, MATLAB and hosted services are excluded dependencies. — *Source:* `P/deleted-history/theory/backends/software-capability-map.md:49`. — *Audits:* A9 (#36).

## (k) sage-stubs issues

- **U-k-1.** `MagmaticAlgebras.ParentMethods.algebra_generators` (and its `.WithBasis` version) is typed as a tuple, but Sage returns a family (`magmatic_algebras.pyi:9, 12`). — *Source:* SAGE-INV(algebras). — *Audits:* A5 (D).
- **U-k-2.** `VectorSpaces.ParentMethods.dimension` is typed `-> int`, but Sage returns `Integer` (`vector_spaces.pyi:6`). — *Source:* SAGE-INV(modules). — *Audits:* A5 (D).
- **U-k-3.** `PolynomialRing.completion` types `prec: int` and returns `Parent`; Sage accepts `prec=infinity` and then returns a `LazyPowerSeriesRing` (`polynomial_ring.pyi:22`). — *Source:* SAGE-INV(rings). — *Audits:* A5 (D).
- **U-k-4.** The `inner_product_ring=` keyword of `FreeQuadraticModule` is unimplemented (Sage fact U-a-60). — *Source:* SAGE-INV(lattices). — *Audits:* A5 (D).
- **U-k-5.** Mark the twelve `is_*` predicates of U-a-50 as deprecated. — *Source:* SAGE-INV(modules). — *Audits:* A5 (D).
- **U-k-6.** `reduced_ternary_form__Dickson` raises `NotImplementedError` (U-a-79). — *Source:* SAGE-INV(forms). — *Audits:* A5 (D).

## (l) Zotero

**Works cited by retired theory notes, with no `references.bib` entry.** Each needs author, title, year and DOI from the cited text; A7 found none in Zotero by author and year.

- **U-l-1.** Mihnea Popa, *Notes for 483-3: Kodaira dimension of algebraic varieties* (lecture notes, PDF created 2022-11-02; no DOI). The only PDF in the retired tree. — *Source:* `M/…/popa_kodaira.pdf`, `popa_kodaira.md`. — *Audits:* A7.
- **U-l-2.** `beauville1983varietes`: Beauville, *Variétés kählériennes dont la première classe de Chern est nulle*, 1983. — *Source:* `M/theory/foundations/reflective-two-elementary-lattices.md:592`. — *Audits:* A7.
- **U-l-3.** `rapagnetta2008beauville`: Rapagnetta, on the Beauville form, 2008. — *Source:* same file :480. — *Audits:* A7.
- **U-l-4.** `bruinier2002borcherds`: Bruinier, *Borcherds products on O(2,l) and Chern classes of Heegner divisors*, 2002. — *Source:* same file :1220. — *Audits:* A7.
- **U-l-5.** `boylan2015hecke`: Boylan, on Hecke operators, 2015. — *Source:* same file :1220. — *Audits:* A7.
- **U-l-6.** `eichler1952quadratische`: Eichler, *Quadratische Formen und orthogonale Gruppen*, 1952 (Zotero has only the later editions Eic58 and Eic74). — *Source:* same file :384. — *Audits:* A7.

**Reading-list entries of `M/theory/references/references.bib` before line 944.** The file has 380 entries; the reading list is the 84 entries before line 944 (the OSCAR bibliography copy starts at line 948, `ABGJ18`). `RD/audit7/bib_result.json` shows 51 of the 84 unmatched in Zotero (the other 33: 18 title+author, 8 DOI, 5 near, 2 arXiv). The 51 follow, with their bib line; 50 are units, and `coble1917ten` is excluded because its data is wrong and the paper (Cob19) is already in Zotero. All *Audits:* A7.

- **U-l-7.** :60 `nikulin1984k3` — Nikulin, *K3 surfaces with a finite group of automorphisms and a Picard group of rank three*, 1984, Trudy Mat. Inst. Steklov; no DOI.
- **U-l-8.** :69 `nikulin1999interesting` — Nikulin, *K3 surfaces with interesting groups of automorphisms*, 1999, doi:10.1007/bf02169159.
- **U-l-9.** :163 `vinberg2007classification` — Vinberg, *Classification of 2-reflective hyperbolic lattices of rank 4*, 2007, doi:10.1090/s0077-1554-07-00160-4.
- **U-l-10.** :209 `borcherds1990leech` — Borcherds, *Lattices like the Leech lattice*, 1990, doi:10.1016/0021-8693(90)90110-a.
- *(excluded)* :239 `coble1917ten` — wrong bibliographic data; the paper is Coble 1919, *The ten nodes of the rational sextic and of the Cayley symmetroid*, Amer. J. Math. 41(4), 243–265 (Zotero `Cob19`).
- **U-l-11.** :261 `coolidge1931treatise` — Coolidge, *A treatise on algebraic plane curves*, 1931, Oxford University Press; no DOI. Also cited as an inline link in `W/coble/coble-surfaces/rational-sextic-calculations.md:187`.
- **U-l-12.** :329 `garza2026compact` — Garza, *Compact moduli of numerically polarized degree 2 Enriques surfaces*, 2026, University of Georgia (dissertation); no DOI.
- **U-l-13.** :340 `ebeling2013lattices` — Ebeling, *Lattices and codes*, 2013, doi:10.1007/978-3-658-00360-9.
- **U-l-14.** :367 `nebesloane2024catalogue` — Nebe and Sloane, *A catalogue of lattices*, 2024 (online database); no DOI.
- **U-l-15.** :385 `cantat2001dynamics1` — Cantat, *Dynamics of automorphisms of K3 surfaces*, 2001, doi:10.1007/bf02392831.
- **U-l-16.** :396 `cantat2001dynamics2` — Cantat, *On the dynamics of the automorphism group of K3 surfaces*, 2001, doi:10.1007/bf01263089.
- **U-l-17.** :407 `mcmullen2002dynamics` — McMullen, *Dynamics on K3 surfaces: Salem numbers and Siegel disks*, 2002, doi:10.1515/crll.2002.036.
- **U-l-18.** :417 `oguiso2007automorphisms` — Oguiso, *Automorphisms of hyperkähler manifolds in the view of topological entropy*, 2007, doi:10.1090/conm/422/08060.
- **U-l-19.** :432 `brandhorst2018automorphisms` — Brandhorst, *Automorphisms of Salem degree 22 on supersingular K3 surfaces of higher Artin invariant*, 2018, doi:10.4310/mrl.2018.v25.n4.a4.
- **U-l-20.** :443 `brandhorst2022borcherds` — Brandhorst and Mezzedimi, *Borcherds lattices and K3 surfaces of zero entropy*, 2022, arXiv:2211.09600.
- **U-l-21.** :452 `brandhorst2025virtually` — Brandhorst and Mezzedimi, *Virtually abelian symmetry groups of hyperbolic lattices*, 2025, arXiv id given as 2501.01234 (A9 cites this work as 2507.20743; see Under-specified).
- **U-l-22.** :460 `brandhorst2025ancillary` — Brandhorst and Mezzedimi, ancillary files of U-l-21, 2025; no identifier.
- **U-l-23.** :488 `mukai2010numerically` — Mukai, *Numerically trivial involutions of Kummer type of an Enriques surface*, 2010, doi:10.1215/0023608x-2010-017.
- **U-l-24.** :499 `martin2022enriques` — Martin, Mezzedimi and Veniani, *Enriques surfaces of non-degeneracy 3*, 2022, arXiv:2203.08000.
- **U-l-25.** :511 `magma1997` — Bosma, Cannon and Playoust, *The Magma algebra system I: the user language*, 1997, doi:10.1006/jsco.1996.0125.
- **U-l-26.** :529 `oscar2025book` — Decker, Eder, Fieker, Horn and Joswig (eds.), *The computer algebra system OSCAR: algorithms and examples*, 2025, doi:10.1007/978-3-031-62127-7.
- **U-l-27.** :550 `fincke1985improved` — Fincke and Pohst, *Improved methods for calculating vectors of short length in a lattice, including a complexity analysis*, 1985, doi:10.2307/2007966.
- **U-l-28.** :561 `brandhorst2024hensel` — Brandhorst and Veniani, *Hensel lifting algorithms for quadratic forms*, 2024, doi:10.1090/mcom/3909.
- **U-l-29.** :572 `kirschmer2013single` — Kirschmer and Lorch, *Single-class genera of positive integral lattices*, 2013, doi:10.1112/s1461157013000107.
- **U-l-30.** :586 `ogus1983crystalline` — Ogus, *A crystalline Torelli theorem for supersingular K3 surfaces*, 1983, in *Arithmetic and Geometry, Vol. II*; no DOI.
- **U-l-31.** :597 `madapusipera2015tate` — Madapusi Pera, *The Tate conjecture for K3 surfaces in odd characteristic*, 2015, doi:10.1007/s00222-014-0557-5.
- **U-l-32.** :608 `artin1974supersingular` — Artin, *Supersingular K3 surfaces*, 1974, doi:10.24033/asens.1279.
- **U-l-33.** :628 `lieblich2018note` — Lieblich and Maulik, *A note on the cone conjecture for K3 surfaces in positive characteristic*, 2018, doi:10.4310/mrl.2018.v25.n6.a9.
- **U-l-34.** :643 `tits1972free` — Tits, *Free subgroups in linear groups*, 1972, doi:10.1016/0021-8693(72)90058-0.
- **U-l-35.** :653 `ratcliffe2006foundations` — Ratcliffe, *Foundations of hyperbolic manifolds*, 2006, Springer; no DOI in the entry.
- **U-l-36.** :663 `galluzzi2010automorphs` — Galluzzi, Lombardo and Peters, *Automorphs of indefinite binary quadratic forms and K3-surfaces with Picard number 2*, 2010, Rend. Semin. Mat. Univ. Politec. Torino; no DOI.
- **U-l-37.** :673 `voight2007quadratic` — Voight, *Quadratic forms that represent almost the same primes*, 2007, doi:10.1090/s0025-5718-07-01976-x.
- **U-l-38.** :684 `shimada2020enriques` — Shimada and Veniani, *Enriques involutions on singular K3 surfaces of small discriminants*, 2020, doi:10.2422/2036-2145.201902_004.
- **U-l-39.** :694 `shioda2013elliptic` — Shioda, *Elliptic fibrations of maximal rank on a supersingular K3 surface*, 2013, doi:10.1070/im2013v077n03abeh002649.
- **U-l-40.** :705 `schutt2016dynamics` — Schütt, *Dynamics on supersingular K3 surfaces*, 2016, doi:10.4171/cmh/400.
- **U-l-41.** :716 `yu2018elliptic` — Yu, *Elliptic fibrations on K3 surfaces and Salem numbers of maximal degree*, 2018, doi:10.2969/jmsj/75907590.
- **U-l-42.** :727 `yu2025k3` — Yu, *K3 surface entropy and automorphism groups*, 2025, doi:10.1090/jag/834.
- **U-l-43.** :738 `keum2009conjecture` — Keum, Oguiso and Zhang, *Conjecture of Tits type for complex varieties and theorem of Lie–Kolchin type for a cone*, 2009, doi:10.4310/mrl.2009.v16.n1.a13.
- **U-l-44.** :749 `detinko2011algorithms` — Detinko, Flannery and O'Brien, *Algorithms for the Tits alternative and related problems*, 2011, doi:10.1016/j.jalgebra.2011.06.036.
- **U-l-45.** :759 `chan2021explicit` — Chan, Gao and Li, *Explicit result on equivalence of rational quadratic forms avoiding primes*, 2021, doi:10.1016/j.jnt.2021.02.006.
- **U-l-46.** :769 `simon2005solving` — Simon, *Solving quadratic equations using reduced unimodular quadratic forms*, 2005, doi:10.1090/s0025-5718-05-01729-1.
- **U-l-47.** :780 `watson1960integral` — Watson, *Integral quadratic forms*, 1960, Cambridge Tracts; no DOI.
- **U-l-48.** :789 `mezzedimi2021k3` — Mezzedimi, *K3 surfaces of zero entropy admitting an elliptic fibration with only irreducible fibers*, 2021, doi:10.1016/j.jalgebra.2021.08.005.
- **U-l-49.** :799 `esnault2013algebraic` — Esnault and Srinivas, *Algebraic versus topological entropy for surfaces over finite fields*, 2013, Osaka J. Math.; no DOI.
- **U-l-50.** :809 `esnault2016automorphisms` — Esnault, Oguiso and Yu, *Automorphisms of elliptic K3 surfaces and Salem numbers of maximal degree*, 2016, doi:10.14231/ag-2016-023.
- **U-l-51.** :820 `kim20162adic` — Kim and Madapusi Pera, *2-adic integral canonical models*, 2016, doi:10.1017/fms.2016.23.
- **U-l-52.** :883 `PS97` — Plesken and Souvignier, *Computing isometries of lattices*, 1997, doi:10.1006/jsco.1996.0130.
- **U-l-53.** :897 `Shi15` — Shimada, *An algorithm to compute automorphism groups of K3 surfaces and an application to singular K3 surfaces*, 2015, doi:10.1093/imrn/rnv006.
- **U-l-54.** :910 `Shi18` — Shimada, *Connected components of the moduli of elliptic K3 surfaces*, 2018, doi:10.1307/mmj/1528941621.
- **U-l-55.** :922 `Kir16` — Kirschmer, *Definite quadratic and hermitian forms with small class number* (Habilitationsschrift), 2016; no DOI.
- **U-l-56.** :930 `BE23` — Brandhorst and Elkies, *Equations for a K3 Lehmer map*, 2023, doi:10.1090/jag/810.

**Rekeying rule for any retired citation that moves to `W/`**

- **U-l-57.** Retired keys map to writing keys (A7 §5): for example `aegs2023compact` → `AEGS25` (the retired author "Matthew Schaffler" and eprint 2208.10383 are wrong; the work is Nagoya Math. J. 259 (2025) 581–624, doi:10.1017/nmj.2025.10), `coble1917ten` → `Cob19`, `Nik79` → `Nik80` (near), `dolgachev2013rationality` → `DK13`/`DK13a` (the retired data, Algebr. Geom. 1(5) 2014, is a different item). Fourteen keys are defined in both places for unrelated works and must be rekeyed: `Nik79`, `Ste91`, `BG24`, `Cor21`, `HT17`, `Kol13`, `Loo84`, `MP12`, `Mil20`, `Mur14`, `SS03`, `Sch20`, `TW15`, `BN07`. — *Source:* `M/theory/references/references.bib`; `M/index.md`. — *Audits:* A7.

## (m) agent-memory vault

**Dead links.** `projects/github.com__dzackgarza__lattice-research/` does not exist; 14 files carry 50 links into it. Targets are relative to `~/.agent-memory-vault/projects/`. All *Audits:* A5 (Check 2).

- **U-m-1.** `~/.agent-memory-vault/index.md:10` → `lattice-research/index.md`: no target; remove the entry.
- **U-m-2.** `~/.agent-memory-vault/_meta/projects.toml:2` registers lattice-research with root `/home/dzack/research` (line 82 registers `github.com__dzackgarza__research` with the same root): remove the stale registration.
- **U-m-3.** `VC/advice/category-spec-{audit:27, planning:61, retirement:25, sage-mapping:27, smoke-triage:23, subtrees:36, triage:24, visuals:26}.md` → `advice/category-spec-workflow`: re-point to `github.com__dzackgarza__category-specs/advice/category-spec-workflow.md`.
- **U-m-4.** `VC/advice/category-spec-how-work-should-proceed.md:171` → `advice/foundation-serves-research-not-itself`: re-point to `github.com__dzackgarza__research/advice/foundation-serves-research-not-itself.md`.
- **U-m-5.** `VC/advice/category-spec-retirement.md:42` and `VC/advice/category-spec-workflow.md:626` → `advice/category-spec-epistemic-foundation`: re-point to `category-specs/advice/category-spec-epistemic-foundation.md` (a copy also exists at `sage-categories/traps/`).
- **U-m-6.** `VC/advice/category-spec-subtrees.md:23, 25` → `advice/category-spec-subtrees`: re-point to `category-specs/advice/category-spec-subtrees.md`.
- **U-m-7.** `VC/advice/category-spec-triage.md:35` → `priority-rubric` and `:36` → `complexity-rubric`: re-point to `category-specs/advice/category-spec-priority-rubric.md` and `category-spec-complexity-rubric.md`.
- **U-m-8.** `VR/advice/vinberg-algorithm.md:36` → `advice/research-math-boundary`: re-point to `research/advice/research-math-boundary.md`.
- **U-m-9.** `VR/references/sage-category-source-maps.md:24, 25` → `references/sage-category-source-maps`: re-point to the file itself, `research/references/sage-category-source-maps.md`.
- **U-m-10.** `VR/context/onboarding.md`, lines 39, 63, 75, 93, 99, 121, 127, 133, 149, 155, 171–175, 179–184, 189, 193, 196, 197: re-point each link to the `research/` or `category-specs/` card named in A5 Check 2 (for example `context/repo-purpose-mathematical-research-machine` → `research/context/…`; `traps/private-stubs-are-not-types` → `category-specs/traps/…`; `advice/lattice-redesign` → `research/advice/lattice-redesign.md`).

**Cards to delete**

- **U-m-11.** The 25 legacy cards under `VR/references/legacy-lattice-research/`. Many (a) and (b) units cite these cards (`LL/`) as their source; the originals are in `P/agents/skills/`. — *Audits:* A5; A10 (VAULT-LEGACY).
- **U-m-12.** The 11 archived SPEC-MAPPING cards under `CARD/`. A6 audited them; their gaps are the A6 units above. A5 did not audit their 7,475 lines. — *Audits:* A5; A6.

**Wrong statements in active cards**

- **U-m-13.** `VR/references/sage-integral-lattice/quick-reference.md:45` says `discriminant()` is det(G); it is (−1)^⌊rank/2⌋·det for `FreeQuadraticModule` (U-a-62). — *Audits:* A5.
- **U-m-14.** `VG/advice/api-design-literature-conventions-over-host-conventions-positive-forms-no-convenience-wrappers.md` calls p − q the "Witt index"; the Witt index is min(p, q). — *Audits:* A5.
- **U-m-15.** `VG/decisions/abstract-lattice-category-replaces-sage-s-lattice-surface-not-wraps-it.md:33` keeps compatibility aliases, against the rule of no compatibility shims. — *Audits:* A5.
- **U-m-16.** Stale copies: `VR/advice/research-repo-structure.md` is a stale copy; `VR/advice/category-spec-failed-assertion-classification.md` contradicts its own banner; `VR/references/sage-category-source-maps.md` §1 presents the retired `CountableSets`/`ObjectsOver` hierarchy as Sage's, which is false. — *Audits:* A5.
- **U-m-17.** `VR/references/monodromy-computations.md:207ff`: the Legendre M∞ = (−1,−2; 2,3) generating Γ(2) is wrong (sage-extensions#129 c7238685685 gives M∞ = [[−3,−2],[2,1]], a proper subgroup of Γ(2)); y² = x³ − t has a type II fibre with monodromy of order 6, not I₁ (`W/coble/computations/periods-and-local-monodromy.md:84`); the Hesse pencil has four I₃ fibres, not four I₁ (sage-extensions#129 c7238674449). — *Audits:* A10.
- **U-m-18.** `VR/references/theory-backend-routing.md:42` and `VR/references/abstract-to-external-mapping.md:29` take κ to be the degree of the interpolant of h⁰(nK); for an Enriques surface the interpolant has degree 3 but κ = 0. — *Audits:* A10.
- **U-m-19.** `VR/references/carat.md`: the "A2" `Aut_grp` example has order 8; O(A₂) has order 12, and the input is A₁ ⊕ A₁. — *Audits:* A10.
- **U-m-20.** `VR/advice/theory-backends-vinberg-algorithm.md`: the Gram matrix diag(−1, 1) gives Weyl group ℤ/2, not an infinite dihedral group. — *Audits:* A10.
- **U-m-21.** `VR/references/theory-backend-routing.md` and `theory-orbit-and-building-backends.md` route to Indefinite.jl; sage-indefinite-port replaced it. — *Audits:* A10.
- **U-m-22.** `VC/context/bilinear-form-category-semantics.md:55` uses the banned name `centralizer_of_involution`. — *Audits:* A10.
- **U-m-23.** `VR/references/coble-and-moduli-claim-boundaries.md:30-33` calls plane transitivity, J^⊥/J ≅ A₁⁷ and the uniqueness of B̃₇(2) "unverified"; the manuscript proves all three. — *Audits:* A9.
- **U-m-24.** `VR/references/theory-graph-monodromy-hodge-methods.md:47` routes Picard–Fuchs through Macaulay2 `PeriodIntegrals`; the archived negative finding says no such route was found. Reconcile the two. — *Source:* `P/` geometry feature cards (GEO rows 14, 21). — *Audits:* A10 (F2).

**Lessons to add**

- **U-m-25.** The gcd on the generic fibre must run over `FractionField(A)`; a refactor to `PolynomialRing(A)` silently gives a wrong gcd, so a refactor must keep the base ring (vault advice). — *Source:* `P/early-records/audit/thrashing_analysis_2026-03-30.md:12`. — *Audits:* A9 (#32).
- **U-m-26.** Browser PTY notes for `global/traps`: three streams PTY → WebSocket → xterm.js, with RPC polling and resize; the Nerd Font through `@font-face`; tsx `__name` breaks `page.evaluate`, so pass a string. — *Source:* `P/agents/memories/` (hermes `MEMORY.md:38-41`). — *Audits:* A10 (F1).
- **U-m-27.** Task atomicity, for the `speckit-tasks` or `writing-goals` skill in `/home/dzack/ai`: a task is atomic only if a zero-context subagent can finish it in one pass; "all <dir>" is a survey and must be split; determine, classify and decide are coordinator verbs. — *Source:* `P/agents/skills/` (AGSKILLS row 3). — *Audits:* A10 (F3).

## (n) defects in active files not from lattice-research

- **U-n-1.** `signature` naming: research `CONTRIBUTING.md:489` and `tests/constructions/CONTRIBUTING.md:184` use `signature_pair()`; TERM-14 and `VR/references/spike-style-guide.md:52` give `signature` as the public name. — *Audits:* A5.
- **U-n-2.** Cat in Cat: `SE/abstract_categories/cat.py:159` (and `:120-126`) places Cat in itself and `tests/categories/test_categories_as_objects_in_cat.sage:26` asserts `Cat() in Cat()`, while the comments `owned_category.py:537` and `cat.py:1195` say Cat ∉ Cat. The ruling is U-d-58. — *Audits:* A5; A9; A10.
- **U-n-3.** `W/dissertation/sections/1-part-combinatorial/2-chapter-lattice-theory/300-classification.md:54` cites `[@Nik79a, Prop. 1.8.1]`; Prop. 1.8.1 is in Nik80, and `Nik79a` exists only in the stale `W/.assets/references.bib` as the wrong paper. — *Audits:* A7.
- **U-n-4.** `W/coble/results-f-en-2/main-theorem-and-cusps.md` cites `[@Nik79, Thm. 1.14.4]` and `[@Nik79, Props. 1.5.2, 3.6.3]`; these are in Nik80 (in the writing bibliographies Nik79 is *Finite groups of automorphisms of Kählerian K3 surfaces*). — *Audits:* A7.
- **U-n-5.** `W/talks/2026-07 PCRM/pcrm_pres.tex:121` cites `\cite{Nik79}` for the 75 possibilities of non-symplectic involutions; which bibliography the talk resolves `Nik79` against is unchecked. — *Audits:* A7.
- **U-n-6.** Thas's first name is "Charles" at `W/coble/coble-surfaces/rational-sextic-calculations.md:97` and "Christiaan" at `research/formalization/coble-enriques/references.bib:269`. — *Audits:* A9.
- **U-n-7.** cas-dsl#7 c7238078482 says not to reopen the fraction-field and global-field defects; lean-categories#102 c7237828000 keeps them as source requirements. — *Audits:* A8.
- **U-n-8.** cas-dsl#8 keeps the Indefinite.jl `U_I3_mat1`/`U_I3_mat2` pair as an isometry; `PORT/fixtures/DATA_SOURCES.md:306` excludes it. — *Audits:* A3.
- **U-n-9.** The Brandhorst–Shimada arXiv identifiers in `PORT/CITATIONS.md` disagree with the archive stubs. — *Audits:* A9.
- **U-n-10.** Vault commit `c53bc7608` says "every notion has a durable destination"; the audits' gap counts refute it. — *Audits:* A5.

## (o) citations of the provenance copy to re-point before its deletion

All *Audits:* A10 (§5). Links to `main` break when the copy is deleted; links pinned to a commit SHA survive.

- **U-o-1.** `research/AGENTS.md:936` ("`archives/provenance/lattice-research/` retains the frozen original lattice-research records… do not revive the retired submodule") — states that the copy must be kept.
- **U-o-2.** `research/README.md:72` — navigation link to the provenance README.
- **U-o-3.** `research/computations/AGENTS.md:905` — link to "exact sources and current mathematical owners"; states that the copy is retained.
- **U-o-4.** `research/docs/agents/repository-layout.md:57` — historical note on the archival tags and provenance records.
- **U-o-5.** `research/docs/agents/repository-layout.md:86` — `source-main/category_specs/` as the requirement locator for parity-audit issues.
- **U-o-6.** `research/formalization/coble-enriques/README.md:58` — historical note citing the tag `archive/lattice-research/main`.
- **U-o-7.** `research/references/databases/alexeev-engel-two-elementary/README.md:14` — provenance locator `source-main/tests/fixtures/`.
- **U-o-8.** `VR/advice/category-spec-failed-assertion-classification.md:26` — `mem:` load instruction for the legacy category-spec workflow.
- **U-o-9.** `VR/advice/lattice-redesign.md:24-26` — three `mem:` legacy lattice-redesign references.
- **U-o-10.** `VR/context/research-vault-layout-contract.md:24` — "the forward-ported legacy corpus under `references/legacy-lattice-research/`".
- **U-o-11.** `VR/plans/features/FEATURE-category-foundations/plans/PLAN-threading-set-behaviour/PLAN-threading-set-behaviour.md:383` — cites `archives/provenance/lattice-research/agents/skills/category-spec-style/references/style.md` (~:832) as design evidence.
- **U-o-12.** cas-dsl#7 c7237855862 — `source-main/category_specs`, scope locator.
- **U-o-13.** cas-dsl#8 body — `early-records/tasks`, requirement locator.
- **U-o-14.** cas-dsl#9 body — `early-records/tasks`, requirement locator.
- **U-o-15.** cas-dsl#9 c7238674797 — `deleted-history/…/monodromy-computations.md`, Hesse pencil correction.
- **U-o-16.** lean-categories#108 c7237827580 — `early-records/STATUS.md`, requirement locator.
- **U-o-17.** lean-categories#230 body — `realset_update_session.md`, `session-ses_1914.md`, requirement locators.
- **U-o-18.** lean-categories#243 body and c7334853867 — `foliation-lib-reusable-procedures.md`, `theory-graph-monodromy-hodge-methods.md`, requirement locators.
- **U-o-19.** research#102 body — `vulture_whitelist.py`, `.semgrepignore`; a retention statement that deleting provenance would not satisfy the preservation obligation.
- **U-o-20.** research#645 c7219040284 — `deleted-history/GAPS.md`, requirement locator.
- **U-o-21.** research#669 c7238215127 — `early-records/proofs/solved/task6_1_slc_stability.md`, requirement locator.
- **U-o-22.** research#690 c7219039778 — `deleted-history/computations`, requirement locator.
- **U-o-23.** research#725 body — a retention statement that the completed row must not be deleted because a generic checker scans it.
- **U-o-24.** research#726 body, c7219038940, c7237380225, c7238930405 — the archive tags, historical.
- **U-o-25.** research#727 c7237386243 — `early-records/tasks`, requirement locator.
- **U-o-26.** research#851 body — `GAPS.md`, `reports/desargues_thas_source_trace.md`, `notes/thas_vs_task1_1_comparison.md`, requirement locators.
- **U-o-27.** sage-extensions#129 c7238674449 — `monodromy-computations.md`, Hesse pencil correction.

Pinned links that survive and need no change: lean-categories#228 body (953e30f), #229 body; research#851 c7220316668 (7cd0360); sage-extensions#628 body and c7258476467; #629 body and c7365984774.

## Under-specified in the audits

| Gap | What is known | Re-read |
|---|---|---|
| U-e-28, U-e-29: span((1,2,5),(2,2,2)) and the quotient of ℚ³ by it | The source asserts an echelon basis over ℚ, a Hermite basis over ℤ, and the cover, relations and lift of the quotient; A2 records no values. By hand (not by an audit): echelon basis {(1,0,−3),(0,1,4)}; Hermite basis {(1,0,−3),(0,2,8)}. | `M/category_specs/modules/` obligations and `free_modules.sage`; A2 worker report for modules |
| U-e-31: integer-lattice LLL row | Gram and shortest vector are well-posed; the LLL basis is not | same |
| U-e-37: 9 input shapes × 4 constructors | The shapes and constructors are not listed in the audits | `M/category_specs/posets/` |
| MM, MI, CS, CT, CE ids marked "under-specified" (MM-29, 49, 54, 61, 67; MI-32, 34, 37; CS-18, 19, 22, 29, 31, 32, 56, 57, 59, 61, 63, 68, 69, 75; CT-11b; CE-4, 11, 30, 43–47) | The audit gives the object, not the asserted value or labels; MI-32 and MI-34 are malformed in the source | `M/tests/sage_spec/{module_methods,misc,category_construction_spec,category_construction_structure_spec,category_examples_spec}.sage` at the lines in A3 worker `a7eaa7346383ec807` |
| The (2,4) torsion form with Gram [[0,¼],[¼,0]], and the lift-and-project section on U(2) | A3: the first is ill-posed (2·¼ ∉ ℤ, so b is not well defined on ℤ/2 × ℤ/4); the source value of the second is wrong; no correction is recorded for either | `M/src.bak/…/torsion_bilinear_modules.py` |
| U-e-264 and U-e-271/272 family rows | A3's variety worker lists the rows; some values ("its χ", "basics") are names, not values | A3 worker `ae28c1194fb551cd7`; `M/tests/…/variety_spec*` |
| About 25 signature-only Sage rows (A5 part F) | The rows give a method signature and no behaviour | A5 worker `a1f29c44de0a1bfa2`; SAGE-INV(modules), SAGE-INV(algebras), SAGE-INV(tensor_algebra_components) |
| "Concrete-parent extras" (A5) | Named only; destination TRAPS or the inventory | A5 worker `aaa7e28c518173053`; SAGE-INV(sets) |
| Topic-only Sage rows: U-a-64 (`local_modification` algorithm), U-a-41 (how `inverse_image` is computed), U-a-71 (value-moduli inheritance), U-a-44 (`Filtered`/`WithBasis` interaction) | The audit names the topic; the fact is in the source row | A5 worker `ac0c917b322f3b274` (row 9 and neighbours); SAGE-INV(lattices), SAGE-INV(modules) |
| The 11 SPEC-MAPPING cards beyond A6 | A5 did not audit their 7,475 lines; A6 audited them as slice 1 | `CARD/` before deletion (U-m-12) |
| U-f-6: Dawes 2016 cusp counts | The source gives no values | `P/deleted-history/theory/papers/notes/dawes_2021…:39` and the paper |
| U-l-21: `brandhorst2025virtually` | references.bib gives arXiv 2501.01234; A9 cites the Brandhorst–Mezzedimi virtually-solvable paper as 2507.20743 | `M/theory/references/references.bib:452`; `P/deleted-history/theory/papers/notes/brandhorst_2025…` |
| U-l-3, U-l-5: `rapagnetta2008beauville`, `boylan2015hecke` | Only key, author and year are known | `M/theory/foundations/reflective-two-elementary-lattices.md:480, :1220` |
| U-h-3, U-h-4, U-h-5: retired-note locators | A4 gives line numbers without the full retired file path | A4 report sections C, D, E |
| U-d-27: "enumeration of countable rings at the highest owner" | A10 states the item only in this form | `P/agents/plans/` (A10 slice AGPLANS) |
| A6 tentative ring rows R12, R52, R71, R78 and algebra row A51 (no search run) | Placed in U-d-15, U-d-28, U-d-35 as tentative | `CARD/` rings and algebras mappings |
| A10 MEM-THEORY rows (U-h-21 … U-h-32, U-f-8) | Issues sage-indefinite-port #28, #45, #53, #64, #69, research#79, #728 and sage-extensions#251 were not opened; any of them could own a row | those issues |
| U-a-96 owner | A6 names TRAPS or `docs/sage-inventory` | `CARD/` posets mapping |

## Counts

| Section | Units |
|---|---:|
| (a) sage-extensions TRAPS.md | 112 |
| (b) sage-extensions CONTRIBUTING.md | 28 |
| (c) sage-extensions operations (lean-categories declares the notion) | 6 |
| (d) lean-categories requests | 77 |
| (e) cas-dsl specimens | 277 |
| (f) sage-indefinite-port | 12 |
| (g) lattice-database | 2 |
| (h) research writing | 38 |
| (i) research open questions | 1 |
| (j) research policy and docs | 5 |
| (k) sage-stubs | 6 |
| (l) Zotero | 57 |
| (m) agent-memory vault | 27 |
| (n) defects in active files | 11 |
| (o) provenance citations | 28 |
| **Total** | **687** |

Merged duplicates: 119. This counts, for each unit, the audits beyond the first that reported it (from the *Audits* fields); duplicates that one audit had already merged inside its own report are not counted again. Reading-list count for (l): 84 entries before line 944; 51 unmatched in `bib_result.json`; 50 are units and `coble1917ten` is excluded.
