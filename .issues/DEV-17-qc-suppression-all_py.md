# Bug: QC suppression comment in `preamble/all.py`

## Violated statement

CONTRIBUTING.md `DEV-17`: "Do not add code, wrappers, casts, suppressions, dynamic imports, or annotations
whose only function is to silence a linter/type checker or reduce a diagnostic count."

## Evidence

- `src/dzack_research/preamble/all.py:10`: `from sage_extensions.all import *  # noqa: F401,F403`

This is the session's star-import entry point. The suppression's only function is to silence unused-import
and undefined-name diagnostics for a star import — it does not repair anything.

## Policy search

Rules searched: DEV-17, DEV-01, DEV-64 (read Sage mechanism in source before working around).
Why none applies: DEV-17 bans suppressions whose only function is silence. If the star import is
intended to be the complete session namespace (as the docstring states), the suppression is a workaround
for static analysis not understanding Sage's dynamic exports — the correct response is to improve the
stub or boundary, not `# noqa`.

## Required fix

Remove `# noqa: F401,F403`. Either make the star import statically understood (stub) or restructure
so static analysis can follow the session namespace without suppression.

## Impact

This is the single import every research notebook and script uses (`from dzack_research.preamble.all import *`).
A silenced suppression here means the session's own public surface is invisible to static checking.

## Related

- DEV-17 in `megadoc.py` and `category_inference.py` (separate bugs).