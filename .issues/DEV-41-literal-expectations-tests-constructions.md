# Bug: DEV-41 — Literal mathematical expectations inline in tests with no citation (protected subtree)

## Violated statement

CONTRIBUTING.md `DEV-41` (line 517): "Cited mathematical facts -- named-lattice invariants, (r,a,δ) classes, genus separations, discriminant forms, cusp and orbit results, number-field facts -- are **data**, not test code. They live in one centralised fixtures subtree organised by mathematical topic, each fact carrying its value and its citation... The consuming test is a thin parametrised driver containing no literal expected values."

Violation example (line 521): "a literal invariant written inline in an assertion with no citation".

## Evidence (read-only findings; tests/constructions/ is a protected subtree)

- `tests/constructions/test_expected_vocabulary_construct.sage:203` — `assert e8.weyl_group().order() == 696729600`
- `tests/constructions/test_expected_vocabulary_construct.sage:209` — `assert e8.positive_roots().cardinality() == cardinal(120)`
- `tests/constructions/test_lattices_construct.sage:146` — `assert e8.roots().cardinality() == cardinal(240)`
- `tests/constructions/test_lattices_construct.sage:148` — `assert e8.O().order() == 696729600`
- `tests/constructions/test_lattices_construct.sage:186` — `assert a1.Emb(Lattices(ZZ)("E8")).cardinality() == cardinal(240)`

No citation accompanies any of these literals at the assertion site, and the same fact (240 roots; |W(E8)| = 696729600) is duplicated across files — exactly the scattering DEV-41 bans (cf. line 320: "Copy `240`... into several test functions with no citation").

## Policy search

Rules searched: DEV-41, DEV-18.
Why none applies in favor of the current code: DEV-41 requires facts to be centralised cited data consumed by thin drivers; these are literal values inline. DEV-18's second clause ("a test's expected value cites an independent source or proof") is also unmet at these sites.

## Required fix

Protected subtree: cannot be edited by implementation work. Each fact moves to the centralised fixtures corpus with its citation; the tests consume it parametrically. Owner ruling or test-side bridge required.

## Related

- DEV-39 / DEV-47 findings in tests/constructions/ (separate reports)
