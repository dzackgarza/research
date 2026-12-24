# Feature Specification: Development feedback loop

**Feature Branch**: `000-feedback-loop`
**Created**: 2026-12-12
**Status**: Draft (records the measured current state; unmet requirements are marked)
**Input**: Global Spec Kit constitution defaults (feedback-loop spec, test tiers,
feedback cadence, timing history) applied to this repository's `justfile`,
`pyproject.toml`, AGENTS.md "QC integration" and workflows.

This is the one specification of how a change to research is exercised while
it is being made, and the only one that states timing.

## Current state (measured at eecfd83)

| Recipe | Visibility | What it runs |
| --- | --- | --- |
| `test-file file case=""` | public | central `sage.just test-file`: one `.py`/`.sage` file or case under Sage's Python, `timeout --kill-after=5s 60s` |
| `test-commit` | private | `ai-review-ci local-check --scope staged`: syntax of staged Python, JSON and TOML |
| `test-push` | private | `ai-review-ci local-check --scope push`: syntax of outgoing committed source |
| `test-ci` | private | central `sage.just test-ci`: the Sage suite and analyses, run on `.sage` sources preparsed into a temporary directory |
| `ambient` | private | central scheduled whole-tree audit |

`pyproject.toml` collects `tests/` (848 tracked files: `constructions`,
`engineering`, `user_simulations`, `utilities`); `addopts` bound each test
with `--timeout=60 --timeout-method=signal`, report every phase's duration and
write `tests/.report/junit.xml` and `tests/.report/run.jsonl`, which the next
run overwrites (`tests/.report/` is ignored).

Workflows: `development.yml` runs the central `test-ci` tier on every push with
`enforcement: correctness`, over the tests of this repository's tooling
(`tests/engineering`, `tests/utilities`), except those marked `hard_computation`:
whole records recomputed from their scripts, which `expectation-suite.yml` runs every
night, each naming the push test that decides the same claim on a small case;
`expectation-suite.yml` also runs the
expectation subtrees (`tests/constructions`, `tests/user_simulations`) with the
same tier and enforcement every night and on dispatch, because they need hours of
machine time and measure the preamble; `ambient.yml` runs the scheduled audit;
`docs.yml`, `readme-example.yml` and `research-statement.yml` cover the
documentation; the `coble-*`, `cat-runtime-acceptance` and
`construction-closure-source` workflows run long computations outside the
development loop. Experiments under `computations/experiments` have their own
entrypoints and are not invoked by the hooks (AGENTS.md, QC integration).

## User Scenarios & Testing

### User Story 1 - Exercise one specification while editing (Priority: P1)

A contributor changing one construction's specification runs the file that
covers it and gets a pass/fail answer with per-phase durations.

**Independent Test**: `just test-file <file under tests/constructions> [case]`
runs one file or case within the 60 s bound.

**Acceptance Scenarios**:

1. **Given** the shared Sage environment, **When** the contributor runs
   `just test-file <file> [case]`, **Then** only that file or case runs.
2. **Given** a test that blocks, **When** it passes 60 s, **Then**
   pytest-timeout kills it and dumps the stack of every thread.

### User Story 2 - Hooks gate only what is leaving (Priority: P1)

**Independent Test**: stage a Python file with a syntax error and run
`just test-commit`; the commit tier rejects it naming the file.

### User Story 3 - The complete suite runs at a declared boundary (Priority: P1)

**Independent Test**: push a commit to `main` that breaks a test; the
`Development diagnostics` run on that commit fails.

## Requirements

- **FR-001**: A public focused recipe MUST run one file or case through the
  shared Sage focused runner within its 60 s bound. *Current state: met.*
- **FR-002**: `test-commit` and `test-push` MUST check only staged and
  outgoing files and MUST NOT install tools, run a suite, scan the tree or
  deploy documentation. *Current state: met.*
- **FR-003**: The complete suite MUST run at a declared CI boundary for every
  change to `main` and a regression MUST fail that run. *Current state: met for
  the tooling tests (`development.yml`, `enforcement: correctness`); the
  expectation subtrees run every night (`expectation-suite.yml`, same
  enforcement).*
- **FR-004**: Long computations and experiments MUST stay out of the focused,
  hook and push tiers. *Current state: met.*
- **FR-005**: Each run's timing record MUST outlive the run. *Current state:
  not met; `tests/.report/run.jsonl` and `junit.xml` are overwritten by the
  next run and nothing copies them.*
- **FR-006**: Timing history MUST be kept where the global default says it
  ships with the repository. *Current state: not met (see FR-005). The
  conflict between the global default and the central implementation, which
  keeps history out of Git, is
  [dzackgarza/ai#84](https://github.com/dzackgarza/ai/issues/84).*

## Success Criteria

- **SC-001**: Any one test file or case runs with a single public command
  within 60 s.
- **SC-002**: No hook runs the suite.
- **SC-003**: A regression pushed to `main` fails a workflow run.
- **SC-004**: A timing question about a past run is answered from its record
  (not met while FR-005 is not met).

## Assumptions

- The implementation tests live with the code in sage-extensions; this
  repository's `tests/` holds the specifications that the implementation is
  checked against (`pyproject.toml` comment).
