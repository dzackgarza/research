# Bug: DEV-39 — Tautological weaker-notion assertions in tests/constructions/ (protected subtree)

## Violated statement

CONTRIBUTING.md `DEV-39`: "Isometry, isomorphism, same genus and same class are equivalence relations weaker than equality, and equality implies every one of them. Assert a weaker notion only between objects that are **not equal**."

"`L` is isometric to `L` by definition, so the assertion cannot fail and proves nothing about the isometry code."

## Evidence (read-only findings; tests/constructions/ is a protected subtree)

| File:Line | Assertion | Problem |
|---|---|---|
| `tests/constructions/test_torsion_quadratic_form_modules_construct.sage:29` | `assert form.is_isometric_to(form)` | isometry of object with itself |
| `tests/constructions/test_torsion_quadratic_form_modules_construct.sage:30` | `assert form.is_isomorphic(form)` | isomorphism of object with itself |
| `tests/constructions/test_torsion_quadratic_form_modules_construct.sage:31` | `assert form.is_anti_isometric(form)` | anti-isometry of object with itself |
| `tests/constructions/test_torsion_bilinear_form_modules_construct.sage:26` | `assert form.is_isometric_to(form)` | isometry of object with itself |
| `tests/constructions/test_torsion_bilinear_form_modules_construct.sage:27` | `assert form.is_isomorphic(form)` | isomorphism of object with itself |
| `tests/constructions/test_torsion_bilinear_form_modules_construct.sage:28` | `assert form.is_anti_isometric(form)` | anti-isometry of object with itself |
| `tests/constructions/test_toric_isomorphism_construct.sage:9` | `assert plane.is_isomorphic_to(plane)` | isomorphism of object with itself; file docstring: "A toric variety is isomorphic to itself" |
| `tests/constructions/test_discriminant_bilinear_modules_construct.sage:56` | `assert form.is_isometric_to(form)` | isometry of object with itself |
| `tests/constructions/test_discriminant_bilinear_modules_construct.sage:57` | `assert form.is_isomorphic(form)` | isomorphism of object with itself |
| `tests/constructions/test_discriminant_quadratic_modules_construct.sage:60` | `assert form.is_isometric_to(form)` | isometry of object with itself |
| `tests/constructions/test_discriminant_quadratic_modules_construct.sage:61` | `assert form.is_isomorphic(form)` | isomorphism of object with itself |
| `tests/constructions/test_forms_construct.sage:207` | `assert form.is_isometric_to(form)` | isometry of object with itself |

Not listed (valid, non-equal objects): `test_torsion_bilinear_form_modules_construct.sage:90,96` and `test_torsion_quadratic_form_modules_construct.sage:92,98` compare a regenerated/twisted form against the original.

## Policy search

Rules searched: DEV-39, DEV-02.
Why none applies in favor of the current code: DEV-39 explicitly bans asserting weaker notions between equal objects. Each assertion compares an object to itself, so none can fail and none proves anything about the corresponding operation.

## Required fix

These tests are in a protected expectation subtree and cannot be edited by implementation work. Each tautological assertion should be replaced with a comparison between two **different** constructions of the same object, or between two non-equal objects that are known to be isomorphic/isometric. The file-side `conftest.py` bridge or an owner ruling is needed.

## Impact

Each assertion passes whether or not the underlying operation works. None can falsify what it claims to verify.

## Related

- `.issues/DEV-39-isomorphic-to-itself-test_group_session.md` — the same violation in a non-protected file (fixable)
- DEV-38/DEV-37/DEV-40 findings in tests/constructions/ (separate bugs)
