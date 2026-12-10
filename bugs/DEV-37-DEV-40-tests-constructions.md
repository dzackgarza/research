# Bug: `len`/`tuple` extraction and matrix unwrapping in protected `tests/constructions/`

## Violated statements

CONTRIBUTING.md `DEV-37`: "Do not apply `tuple`, `list`, `sorted`, `len` or a comprehension to an owned
object in order to make an assertion. Ask the object: `cardinality()` rather than `len`."

CONTRIBUTING.md `DEV-40`: "An assertion about an element, morphism, image, kernel, cokernel or subobject
is made through the semantic interface, never by comparing coordinates, a Gram or morphism matrix, a rank,
a matrix kernel, a matrix image, or an eigenvalue list."

## Evidence (read-only findings; these tests are protected — `.githooks/pre-commit` rejects edits)

- `tests/constructions/test_torsion_quadratic_form_modules_construct.sage:53-55`:
  `assert len(tuple(form.orbits())) == 3`, `assert len(tuple(form.orbits_on_isotropic_subobjects())) == 2`,
  `assert len(tuple(form.orbits_on_subobjects())) == 4`
- `tests/constructions/test_torsion_bilinear_form_modules_construct.sage:49-51`: same `len(tuple(...))` pattern
- `tests/constructions/test_commutative_ideals_construct.sage:31`: `len(tuple(twelve.primary_decomposition()))`
- `tests/constructions/test_finitely_generated_modules_construct.sage:31`: `len(tuple(module.local_minimal_generators(point)))`
- `tests/constructions/test_finite_group_class_function_construct.sage:25`: `len(tuple(character.values()))`
- `tests/constructions/test_graded_modules_construct.sage:29`: `len(tuple(graded.module_generators_of_degree(1)))`
- `tests/constructions/test_matrix_spaces_construct.sage:47-48`: `len(tuple(matrix.rows()))`, `len(tuple(matrix.columns()))`
- `tests/constructions/test_compositions_construct.sage:176,183`: `morphism.matrix()` compared entry-wise
- `tests/constructions/test_matrix_spaces_construct.sage:41`: `matrix.matrix() == matrix`

## Policy search

Rules searched: DEV-37, DEV-40, DEV-47 (oracle and subject may not share a source).
Why none applies: extraction removes proof burden — `tuple(a) == tuple(b)` passes whether or not `a == b`
is implemented, silently declining to exercise the equality the preamble presents. Matrix unwrapping
proves a property of a chosen presentation, not the morphism itself.

## Required fix

These tests are in a protected expectation subtree and cannot be edited by implementation work. The fix
is test-side: replace `len(tuple(X))` with `X.cardinality()`, replace matrix-entry comparison with `f == g`
between Hom elements, and replace `matrix.matrix() == matrix` with semantic equality. Per AGENTS.md, an
older spelling can be bridged in the test-side `conftest.py` without changing the expectation.

## Impact

Each extracted assertion can pass on a broken implementation (it never exercises the owned equality),
and each matrix unwrap proves a presentation property, not the morphism. The suite cannot falsify what
it claims to verify.

## Related

- DEV-38 (assert the object, not a chosen presentation) — same test family.
- DEV-27 (verification needs a complete invariant or witness, not a proxy) — cardinality/len is a necessary proxy, not sufficient.