# Bug: QC suppression comments in `megadoc.py`

## Violated statement

CONTRIBUTING.md `DEV-17`: "Do not add code, wrappers, casts, suppressions, dynamic imports, or annotations
whose only function is to silence a linter/type checker or reduce a diagnostic count."

## Evidence

- `src/dzack_research/utilities/megadoc.py:464`: `except Exception as error:  # noqa: BLE001 - see the docstring`
- `src/dzack_research/utilities/megadoc.py:701`: `return value._f, ...  # noqa: SLF001` (private-member access)
- `src/dzack_research/utilities/megadoc.py:818`: `except Exception as error:  # noqa: BLE001 - a specimen may raise anything`
- `src/dzack_research/utilities/megadoc.py:826`: `except Exception:  # noqa: BLE001 - an object that will not place itself is unplaced`

Each suppression's only function is to silence a diagnostic; none repairs the underlying layer. The
broad `except Exception` swallows errors that should propagate; `_f` is a private descriptor attribute
accessed to evade the public API.

## Policy search

Rules searched: DEV-17, DEV-01 (strict typing), DEV-34 (automated findings are inputs to structural diagnosis).
Why none applies: DEV-17 explicitly bans suppressions whose only function is silence. The correct
response is to repair the signature/owner when wrong, or improve the stub/plugin/QC rule centrally —
not to add `# noqa`.

## Required fix

Remove all four `# noqa` comments. Replace broad `except Exception` with specific exception types or
let errors propagate. Replace private `value._f` access with the public descriptor API.

## Impact

Suppressions hide real defects in the megadoc survey — the artifact contributors must read before
implementing anything under DEV-03. Swallowed exceptions mean failing categories are silently recorded
as "unplaced" rather than surfaced.

## Related

- DEV-01 (opaque `object` types) in this same file (separate bug).
- DEV-17 in `category_inference.py` and `all.py` (separate bugs).