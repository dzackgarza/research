# Bug: Opaque `object` typing in `megadoc.py`

## Violated statement

CONTRIBUTING.md `DEV-01`: "Type all public functions, methods, and classes explicitly.
Do not use `Any`, `object`, `unknown`, or silent type ignores."

## Evidence

- `src/dzack_research/utilities/megadoc.py:69`: `f: Callable[..., object]` (in `WrapsAFunction` Protocol)
- `src/dzack_research/utilities/megadoc.py:74`: `type ClassMember = Callable[..., object] | CachedMethod | AbstractMethod | property | ObjectLevelOperation`
- `src/dzack_research/utilities/megadoc.py:77`: `type Inspectable = type | Callable[..., object]`
- `src/dzack_research/utilities/megadoc.py:805`: `def ask(value: Specimen, question: str, show: Callable[[object], str] = str) -> str | None`

These are module-level type aliases and public function signatures in the megadoc survey module,
which reports category operations and member signatures. Annotating with `object` asserts nothing
about what the callable actually is.

## Policy search

Rules searched: DEV-01, DEV-17, DEV-35.
Why none applies: no rule permits `object` return/parameter types. If a callable's exact type cannot
be named statically, define one mathematically named alias visible at the point of definition —
do not use `object`.

## Required fix

Replace `Callable[..., object]` with the precise callable signature (e.g. `Callable[[Parent], Parent]`
or the actual method type), and replace `object` parameters/returns with the specific Sage/owned types
they carry.

## Impact

The megadoc generates the construction inventory read by contributors under DEV-03. Opaque types there
mean the inventory's own types are unverified, weakening the artifact the whole project reads before
implementing.

## Related

- DEV-01 in `construction_universe.py` and `category_inference.py` (separate bugs).
- DEV-17 (`# noqa`/`# type: ignore`) in this same file (separate bug).