# Bug: DEV-47 — Oracle and subject share a source: `assert product.factors()[0] is affine`

## Violated statement

CONTRIBUTING.md `DEV-47`: "The expected value in an assertion must come from somewhere the code under test did not. A test may not construct an object from ingredients and then assert that the object yields those ingredients back, and it may not compare two accessors that read the same stored datum."

"lattice = A1 + A2 + U_2 followed by `assert lattice.indecomposable_summands()[0] is A1` asserts that `+` remembers its arguments."

## Evidence (read-only finding; tests/constructions/ is a protected subtree)

- `tests/constructions/test_scheme_object_product_with_construct.sage:12` — `assert product.factors()[0] is affine`
  - Line 9: `product = affine.product_with(projective)` — the test constructs `product` from `affine` and `projective`
  - Line 12: `assert product.factors()[0] is affine` — asserts that `product_with` remembers its first argument
  - Line 13: `assert product.factors()[1] is projective` — same for the second argument

Both assertions at lines 12-13 assert that the constructor remembers its ingredients — the expected value comes from the same source as the actual value. Neither can fail.

## Policy search

Rules searched: DEV-47, DEV-41.
Why none applies in favor of the current code: DEV-47 explicitly bans assertions where the expected value and actual value come from the same place. `product.factors()[0]` reads the stored `affine` that was passed into `product_with`, so the assertion is a tautology. DEV-41 concerns inline expected values without citations; the same defect appears at the oracle level — the oracle is the implementation's own output.

## Required fix

This test is in a protected expectation subtree and cannot be edited by implementation work. The assertions should either:
1. Compare properties of `product` that are independent of its construction ingredients (e.g., dimension, scheme-theoretic properties); or
2. Use a separately sourced expected value.

The file-side `conftest.py` bridge or an owner ruling is needed.

## Impact

These assertions pass by construction and cannot detect errors in `product_with`.

## Related

- DEV-47 violation example is quoted verbatim from CONTRIBUTING.md
- DEV-39 findings in tests/constructions/ (separate bugs)
