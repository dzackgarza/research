# Bug: Opaque `object` typing in `category_inference.py`

## Violated statement

CONTRIBUTING.md `DEV-01`: "Type all public functions, methods, and classes explicitly.
Do not use `Any`, `object`, `unknown`, or silent type ignores."

## Evidence

- `src/dzack_research/utilities/category_inference.py:37`: `def _value(thunk: object) -> tuple[bool, object]`
- `src/dzack_research/utilities/category_inference.py:47`: `def _category_of_class(value: object) -> str | None`

These functions take and return `object` while calling Sage category machinery (`instance.an_object()`,
`subject.an_element()`, `value.category()`, `value.parent().category()`). The types are knowable
(`Parent`, `Element`, `bool`, `str | None`) but are deliberately erased to `object`.

## Policy search

Rules searched: DEV-01, DEV-17, DEV-33 (understand host system before writing code around it).
Why none applies: DEV-33 says inspect the host documentation/source/API before inventing wrappers —
here the host types (`Parent`, `Element`) are imported at lines 19-21 and can be used in signatures.
No rule permits erasing them to `object`.

## Required fix

Annotate `_value(thunk: Callable[[], T]) -> tuple[bool, T | None]` generically, and
`_category_of_class(value: Parent | Element) -> str | None`, using the already-imported `Parent` and
`Element` types.

## Impact

This module infers the category of each method's return value — a foundational placement fact. Opaque
`object` types let incorrect category inferences pass type review silently.

## Related

- DEV-17 (`# type: ignore[operator]` at :40, `# type: ignore[arg-type]` at :61) in this same file (separate bug).
- DEV-01 in `construction_universe.py` and `megadoc.py` (separate bugs).