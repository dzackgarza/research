# Bug: DEV-38 — `isinstance(x, ...ElementType)` implementation-class checks in tests/constructions/

## Violated statement

CONTRIBUTING.md `DEV-38`: "Assert the mathematical entity and its defining property. Do not assert a presentation, a chosen datum that is not unique, or an implementation class. ... An `isinstance` check asserts an implementation accident, and one mathematical notion is realised here by several unrelated classes; the category is the type, so membership is the statement and the defining property is the proof."

"Assert through the public mathematical surface a consumer would actually use -- category objects, category-owned constructors, refinement declarations, and the membership and methods reached through them -- never a nested `ParentMethods` class, a handwritten dummy subclass, or a concrete type that happens to realise the notion today."

## Evidence (read-only findings; tests/constructions/ is a protected subtree)

53 assertion sites of the form `assert isinstance(..., ...ElementType)` across 53 test files:

| File:Line | Assertion |
|---|---|
| `tests/constructions/test_additive_endomorphism_rings_construct.sage:27` | `isinstance(identity, endomorphisms.ElementType)` |
| `tests/constructions/test_additive_magmas_construct.sage:11` | `isinstance(two + three, ZZ.ElementType)` |
| `tests/constructions/test_additive_groups_construct.sage:12` | `isinstance(element, ZZ.ElementType)` |
| `tests/constructions/test_algebra_root_construct.sage:31` | `isinstance(x, algebra.ElementType)` |
| `tests/constructions/test_augmented_algebras_construct.sage:13` | `isinstance(algebra.one(), algebra.ElementType)` |
| `tests/constructions/test_bilinear_form_modules_construct.sage:26` | `isinstance(e0, form.ElementType)` |
| `tests/constructions/test_biproduct_modules_construct.sage:29` | `isinstance(biproduct.zero(), biproduct.ElementType)` |
| `tests/constructions/test_cat_methods_construct.sage:61` | `isinstance(two(0), sets.ElementType)` |
| `tests/constructions/test_cochain_complexes_construct.sage:26` | `isinstance(complex_.zero(), complex_.ElementType)` |
| `tests/constructions/test_cohomology_algebras_construct.sage:13` | `isinstance(cohomology.one(), cohomology.ElementType)` |
| `tests/constructions/test_cohomology_modules_construct.sage:31` | `isinstance(cohomology_class, cohomology.ElementType)` |
| `tests/constructions/test_commutator_lie_algebras_construct.sage:20` | `isinstance(e, lie.ElementType)` |
| `tests/constructions/test_commutative_algebra_coproducts_construct.sage:23` | `isinstance(coproduct.one(), coproduct.ElementType)` |
| `tests/constructions/test_commutative_algebra_pushouts_construct.sage:30` | `isinstance(pushout.one(), pushout.ElementType)` |
| `tests/constructions/test_divided_power_algebras_construct.sage:17` | `isinstance(algebra.one(), algebra.ElementType)` |
| `tests/constructions/test_divided_power_modules_construct.sage:20` | `isinstance(square, divided.ElementType)` |
| `tests/constructions/test_divided_square_modules_construct.sage:25` | `isinstance(square.quadratic(x), square.ElementType)` |
| `tests/constructions/test_discriminant_modules_construct.sage:40` | `isinstance(generator, discriminant.ElementType)` |
| `tests/constructions/test_form_modules_construct.sage:85` | `isinstance(form.module_generator(0), form.ElementType)` |
| `tests/constructions/test_free_algebras_construct.sage:14` | `isinstance(x, algebra.ElementType)` |
| `tests/constructions/test_free_form_modules_construct.sage:25` | `isinstance(form.module_generator(0), form.ElementType)` |
| `tests/constructions/test_fraction_field_quotients_construct.sage:36` | `isinstance(element, quotient.ElementType)` |
| `tests/constructions/test_fractional_ideals_construct.sage:29` | `isinstance(ideal.an_element(), ideal.ElementType)` |
| `tests/constructions/test_framed_free_modules_construct.sage:19` | `isinstance(module.module_generator(0), module.ElementType)` |
| `tests/constructions/test_general_modules_construct.sage:24` | `isinstance(zero, module.ElementType)` |
| `tests/constructions/test_graphs_construct.sage:40` | `isinstance(graph(0), graph.ElementType)` |
| `tests/constructions/test_group_algebras_construct.sage:20` | `isinstance(algebra.one(), algebra.ElementType)` |
| `tests/constructions/test_hyperbolic_lattices_construct.sage:35` | `isinstance(e, lattice.ElementType)` |
| `tests/constructions/test_internal_mor_modules_construct.sage:29` | `isinstance(homs.zero(), homs.ElementType)` |
| `tests/constructions/test_isotropic_reductions_construct.sage:30` | `isinstance(reduction.zero(), reduction.ElementType)` |
| `tests/constructions/test_kahler_differential_modules_construct.sage:26` | `isinstance(dx, omega.ElementType)` |
| `tests/constructions/test_labelled_graphs_construct.sage:50` | `isinstance(graph(0), graph.ElementType)` |
| `tests/constructions/test_linear_mor_modules_construct.sage:34` | `isinstance(element, homs.ElementType)` |
| `tests/constructions/test_localized_modules_construct.sage:39` | `isinstance(fraction, localized.ElementType)` |
| `tests/constructions/test_matrix_algebras_construct.sage:17` | `isinstance(matrices.one(), matrices.ElementType)` |
| `tests/constructions/test_matrix_endomorphism_spaces_construct.sage:21` | `isinstance(identity, matrices.ElementType)` |
| `tests/constructions/test_matrix_spaces_construct.sage:34` | `isinstance(matrix, space.ElementType)` |
| `tests/constructions/test_magmas_construct.sage:11` | `isinstance(two * three, ZZ.ElementType)` |
| `tests/constructions/test_module_subobjects_construct.sage:28` | `isinstance(submodule.module_generator(0), submodule.ElementType)` |
| `tests/constructions/test_modules_over_commutative_rings_construct.sage:18` | `isinstance(element, category.ElementType)` |
| `tests/constructions/test_modules_with_chosen_finite_presentation_construct.sage:30` | `isinstance(module.module_generator(0), module.ElementType)` |
| `tests/constructions/test_mor_categories_construct.sage:151` | `isinstance(end.ElementType, type)` |
| `tests/constructions/test_noncrystallographic_root_lattices_construct.sage:28` | `isinstance(simple[0], lattice.ElementType)` |
| `tests/constructions/test_primitive_isotropic_subobjects_construct.sage:31` | `isinstance(isotropic.module_generator(0), isotropic.ElementType)` |
| `tests/constructions/test_quadratic_form_modules_construct.sage:25` | `isinstance(e0, quadratic.ElementType)` |
| `tests/constructions/test_restricted_scalars_algebras_construct.sage:23` | `isinstance(restricted.one(), restricted.ElementType)` |
| `tests/constructions/test_restricted_scalars_modules_construct.sage:34` | `isinstance(wrapped, restricted.ElementType)` |
| `tests/constructions/test_root_lattices_construct.sage:27` | `isinstance(simple[0], lattice.ElementType)` |
| `tests/constructions/test_tensor_product_modules_construct.sage:28` | `isinstance(pure, product.ElementType)` |
| `tests/constructions/test_topological_spaces_construct.sage:38` | `isinstance(space(0), space.ElementType)` |
| `tests/constructions/test_vinberg_invariant_matrices_construct.sage:30` | `isinstance(left, invariants.ElementType)` |
| `tests/constructions/test_vector_spaces_construct.sage:18` | `isinstance(space.module_generator(labels[0]), space.ElementType)` |

Plus `tests/constructions/test_cat_object_type_construct.sage:9-10` (`isinstance(Sets(), category.ObjectType)`) and `tests/constructions/test_discrete_categories_construct.sage:120` (`isinstance(category.ElementType, type)`).

## Policy search

Rules searched: DEV-38, DEV-47, DEV-02.
Why none applies: DEV-38 explicitly bans `isinstance` as a substitute for category membership. The correct assertion is category membership (`x in C` or `C(x)`) or a defining-property check, never an implementation class.

## Required fix

These tests are in a protected expectation subtree and cannot be edited by implementation work. Each `isinstance(x, X.ElementType)` should be replaced with category membership through the owned surface (e.g. `x in X` or `X.an_element() == x`-style defining-property checks), or removed if the operation already guarantees the return type through its signature.

## Impact

Each `isinstance` check passes for the wrong reason: it verifies that a particular implementation class was used, not that the returned value is an element of the mathematical category. A correct implementation using a different (but mathematically valid) element class would fail; a broken implementation returning the right class would pass. The test cannot falsify what it claims to verify.

## Related

- DEV-37/DEV-40 (extraction and matrix unwrapping) in the same test family (separate bug).
- DEV-02 (specimen-first) — these tests lack specimens that can falsify the isinstance claim.