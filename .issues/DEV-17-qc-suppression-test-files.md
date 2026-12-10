# Bug: DEV-17 — QC suppression comments in non-protected test files

## Violated statement

CONTRIBUTING.md `DEV-17`: "Do not add code, wrappers, casts, suppressions, dynamic imports, or annotations whose only function is to silence a linter/type checker or reduce a diagnostic count."

## Evidence (fixable; these files are NOT in the protected tests/constructions/ subtree)

| File:Line | Suppression |
|---|---|
| `tests/conftest.py:28` | `from dzack_research.preamble.all import *  # noqa: F401,F403` |
| `tests/user_simulations/test_additive_session.sage` | (pattern repeated below) |
| `tests/user_simulations/test_coxeter_session.sage:11` | `from dzack_research.preamble.all import *  # noqa: F401,F403` |
| `tests/user_simulations/test_commutative_algebra_session.sage:11` | same |
| `tests/user_simulations/test_differential_calculus_session.sage:12` | same |
| `tests/user_simulations/test_elementary_session.sage:14` | same |
| `tests/user_simulations/test_galois_session.sage:9` | same |
| `tests/user_simulations/test_generated_sessions.sage:17` | same |
| `tests/user_simulations/test_group_session.sage:9` | same |
| `tests/user_simulations/test_group_session.sage:99` | `action = lambda h, point: h(point)  # noqa: E731` |
| `tests/user_simulations/test_group_session.sage:101` | `action = lambda h, point: point  # noqa: E731` |
| `tests/user_simulations/test_homological_algebra_session.sage:12` | same star-import suppression |
| `tests/user_simulations/test_k3_lattice_session.sage:12` | same |
| `tests/user_simulations/test_lattice_session.sage:9` | same |
| `tests/user_simulations/test_module_session.sage:11` | same |
| `tests/user_simulations/test_newcomer_session.sage:12` | same |
| `tests/user_simulations/test_number_field_session.sage:12` | same |
| `tests/user_simulations/test_representation_session.sage:11` | same |
| `tests/user_simulations/test_scheme_session.sage:9` | same |

Each `# noqa` exists solely to silence unused-import / undefined-name / lambda-assigned diagnostics. None repairs an underlying layer. The star import is the session's entry point; silencing static analysis of it makes the session's public surface invisible to type checking. The `E731` suppressions silence a style rule on lambda assignments rather than rewriting them as `def`.

## Policy search

Rules searched: DEV-17, DEV-01.
Why none applies: DEV-17 explicitly bans suppressions whose only function is silence. The correct response is to improve the stub/boundary so static analysis follows the session namespace, or assign lambdas to `def` names.

## Required fix

Remove all `# noqa: F401,F403` comments on star imports in `tests/conftest.py` and `tests/user_simulations/`. Either make the star import statically understood (stub) or restructure so static analysis can follow the session namespace. Replace `# noqa: E731` lambda assignments with `def` functions.

## Impact

Silenced suppressions in the session entry point and test conftest mean the session's own public surface is invisible to static checking. Every test that imports through `conftest.py` or `preamble.all` inherits the suppression.

## Related

- DEV-17 in `src/dzack_research/preamble/all.py`, `megadoc.py`, `category_inference.py` (separate bugs).
- DEV-01 (opaque `object`/`Any` typing) in `src/` utilities (separate bugs).