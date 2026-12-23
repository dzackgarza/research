# research constitution

The existing repository governing sources are [AGENTS.md](../../AGENTS.md), [CONTRIBUTING.md](../../CONTRIBUTING.md), [INTENT.md](../../INTENT.md), [README.md](../../README.md). Preserve their requirements and the original mathematical and technical acceptance criteria.

Every authorized work unit follows the [shared native Spec Kit workflow](https://github.com/dzackgarza/ai/blob/main/spec-kit/workflows/README.md). The global policy supplies the common constitution defaults and required contribution alignment; the existing repository-specific rules govern the substantive work. The owning issue and its existing feature artifacts retain requirements, dependencies, proofs, tests and delivery evidence. No local copy of the global workflow or Frontier extension is required.

## Where the principles are stated

This constitution does not restate the repository's policies; it names where each binding rule is stated. Each source below is enforceable by its codes.

| Rule | Stated in |
| --- | --- |
| The architecture every decision is grounded against: single semantic authority in lean-categories, a kernel that authors no mathematics, leaves with no semantic authority, permanent leaf-agnostic acceptance tests as the only evidence | [INTENT.md](../../INTENT.md) |
| Development and verification `DEV-*`, statements `STMT-01`–`STMT-04`, talks `TALK-01`, `COMMIT-01`, writing house conventions | [CONTRIBUTING.md, Policy Index](../../CONTRIBUTING.md#policy-index) |
| Construction, representation and engine policies | [sage-extensions CONTRIBUTING.md](https://github.com/dzackgarza/sage-extensions/blob/main/CONTRIBUTING.md), by reference from CONTRIBUTING.md |
| Always-on agent rules: the evidence model, one line of record on `origin/main`, architecture before tests, the issue tree as product, expectation subtrees never edited to match an implementation, goal-integrity routing, writing and docs policy, review guidelines | [AGENTS.md](../../AGENTS.md) |
| Open work, its order and acceptance | the [native issue tree](https://github.com/dzackgarza/research/issues/46) and each issue's feature artifacts under `specs/` |

## Engineering defaults particular to this repository

### E1. Test tiers

The focused tier is the central Sage `test-file` recipe; the commit and push tiers are the central syntax checks and run no suite (AGENTS.md, QC integration); `test-ci` runs the full Sage suite through the central Sage profile on every push with correctness enforcement.

### E2. Feedback loop

The development feedback loop, its current state and its unmet requirements are specified in [specs/000-feedback-loop/spec.md](../../specs/000-feedback-loop/spec.md).

## Governance

An amendment names the source it follows from and updates the version and date.

**Version**: 1.0.0 | **Ratified**: 2026-12-12 | **Last Amended**: 2026-12-12
