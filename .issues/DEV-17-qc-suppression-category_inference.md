# Bug: QC suppression comments in `category_inference.py`

## Violated statement

CONTRIBUTING.md `DEV-17`: "Do not add code, wrappers, casts, suppressions, dynamic imports, or annotations
whose only function is to silence a linter/type checker or reduce a diagnostic count."

## Evidence

- `src/dzack_research/utilities/category_inference.py:40`: `return True, thunk()  # type: ignore[operator]`
- `src/dzack_research/utilities/category_inference.py:41`: `except Exception:  # noqa: BLE001 - a value that cannot be produced has no class to read`
- `src/dzack_research/utilities/category_inference.py:61`: `signature = inspect.signature(method)  # type: ignore[arg-type]`

The `type: ignore` and `noqa` comments exist solely to silence static-analysis diagnostics on code that
calls Sage runtime objects via `signal.alarm`/`inspect.signature`.

## Policy search

Rules searched: DEV-17, DEV-01, DEV-33.
Why none applies: DEV-17 bans suppressions that only silence. The correct fix is to type the thunk
properly and catch specific exceptions, not to annotate `-> object` with `# type: ignore`.

## Required fix

Remove `# type: ignore[operator]` and `# type: ignore[arg-type]`; give `thunk` a proper `Callable` type
and handle `inspect.signature` failures with specific exception types. Remove `# noqa: BLE001` and catch
specific exceptions.

## Impact

This module infers category placement from runtime values — a foundational fact consumed by the
construction graph. Silenced diagnostics mean type errors here are invisible to review.

## Related

- DEV-01 (opaque `object` types) in this same file (separate bug).
- DEV-17 in `megadoc.py` and `all.py` (separate bugs).