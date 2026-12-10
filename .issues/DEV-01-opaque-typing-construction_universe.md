# Bug: Opaque `Any`/`object` typing in `construction_universe.py`

## Violated statement

CONTRIBUTING.md `DEV-01`: "Type all public functions, methods, and classes explicitly.
Do not use `Any`, `object`, `unknown`, or silent type ignores."

Rationale: types communicate mathematical intent and enable static correctness checks.
`object`/`Any` assert nothing.

## Evidence

- `src/dzack_research/utilities/construction_universe.py:20`: `from typing import Any`
- Same file: `parameters: list[dict[str, Any]]` (:134), `def _arguments(...) -> list[dict[str, Any]]` (:76),
  `record(...) -> dict[str, Any]` (:155), `def _closure(...) -> dict[str, Any]` (:847),
  `witnessed: dict[str, dict[str, Any]]` (:862), and many further `dict[str, Any]` / `list[dict[str, Any]]` sites
  (:865, :956-957, :988-989, :1149).
- All of these are public-facing utility functions in a module that inspects category declarations,
  methods, and construction closures — precisely where mathematical intent should be typed.

## Policy search

Rules searched: DEV-01 (strict typing), DEV-17 (QC suppression), DEV-35 (enforce architecture in types).
Why none applies: none of these rules permits `Any`/`object`; the correct response when a type is
genuinely unnameable is to make it importable or define one mathematically named alias — not to annotate
`-> object` or `dict[str, Any]` throughout.

## Required fix

Replace each `Any`/`object` annotation with the precise mathematical type the function produces or consumes
(parent, element, morphism, category, method name, etc.). If a type is genuinely unnameable because the
object is load-injected from Sage, move the code to `.py` with a stub or restructure the import boundary —
do not annotate around the absence.

## Impact

Every `Any`/`object` annotation is a hole in static checking for a module that decides what mathematical
objects can be constructed and how they relate. This lets incorrect constructions pass type review silently.

## Related

- DEV-01 violation examples in `megadoc.py` and `category_inference.py` (separate bug reports).
- DEV-17 (`# type: ignore`/`# noqa`) in the same files (separate bug reports).