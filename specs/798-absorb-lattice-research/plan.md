# Implementation Plan: Absorb lattice-research into the active repositories and retire it

**Branch**: `main` | **Date**: 2026-12-09 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/798-absorb-lattice-research/spec.md`; unit list [units.md](units.md).

## Summary

Each of the 683 units of `units.md` is placed at its destination in the form that spec FR-002 gives for its kind. Then the copies of lattice-research in research are deleted, and the GitHub repository is retired. The work is mostly text and issue edits in seven places; the code part is six operations in sage-extensions and one source importer in lattice-database.

## Technical Context

**Language/Version**: Python 3 with SageMath in `ghcr.io/dzackgarza/sage:develop` (sage-extensions, lattice-database probes and tests); Markdown (writing, policy, issues).

**Primary Dependencies**: `gh` (issues, archive), `agent-memory` CLI (vault), Zotero local API at `http://127.0.0.1:23119` (the `zotero` skill), `git`.

**Storage**: Git repositories; GitHub issues; the Zotero library; the vault.

**Testing**: sage-extensions: one focused test file per operation through its focused recipe. lattice-database: the source-intake selector for the new reader. Probes for `TRAPS.md`: one script per finding group, run once under `timeout` in the container. Prose: no render, test or checker (spec FR-008).

**Target Platform**: this host and its math container.

**Project Type**: migration across existing repositories.

**Performance Goals**: Not stated by the request.

**Constraints**: Not stated by the request.

**Scale/Scope**: 683 units; counts per destination are in `units.md`.

## Constitution Check

The constitution defers to `AGENTS.md`, `CONTRIBUTING.md`, `INTENT.md` and the shared workflow.

| Rule | How the plan meets it |
| --- | --- |
| `INTENT.md`, evidence model: leaves hold no semantic authority | sage-indefinite-port receives no expected values; specimens go to cas-dsl issues; no assertion file is written by this feature |
| lean-categories is the single semantic authority | An operation is implemented only where lean-categories declares it (six units); the other notions become lean-categories requests |
| No engine claim without a measurement | Every `TRAPS.md` row comes from a probe run in this feature |
| Expectation subtrees are not edited | No task touches `tests/constructions/*.sage` or `tests/user_simulations/` |
| Writing work is writing only; no definition or citation from memory | Writing tasks read the opened source and edit text; they run nothing |
| One line of record; no branches or PRs | All commits on `main` of each repository |
| Removal means deletion | The retain sentences are deleted; nothing tracked reports the removal |

No violation; no complexity to justify.

## Decisions (Phase 0)

- **Issue-form units are posted as grouped comments.** One comment per sub-topic on the owning issue (cas-dsl#7, #8, #9; the named lean-categories issues), each unit a named item with its mathematical statement. Rationale: the receiving planner reads items by topic; one comment per unit would bury the issue. A new lean-categories issue is opened only for a sub-group that `units.md` marks "new issue".
- **Under-specified units are completed from the source before posting.** The last section of `units.md` names the file to read for each. A unit whose source gives no value is posted as a specimen without a value (the object and the invariant asked), which the cas-dsl intake allows. A unit that is ill-posed in the source is posted as a correction, or dropped with the reason stated in the task's commit or comment.
- **Probe grouping.** Findings are probed by `TRAPS.md` section, one script per section; each finding is one small call that prints the claimed behaviour beside the observed one. A finding whose call needs an engine that the container lacks becomes an untested vault card.
- **The six operations.** Each gets its acceptance assertion at its owner in sage-extensions' test tree, written first and seen failing, then the method. The assertion states mathematics of the operation on a small specimen with a hand-checked value.
- **Prose parts use the writing workflow** (spec FR-006a): one writing run for the mathematical prose in research `writing/`, one for the sage-extensions `CONTRIBUTING.md` rules, one for research policy text and the retain-sentence deletions. Each has its independent reader.
- **Network.** SSH to `github.com:22` times out on this host since its restart on 2026-12-09; pushes use `ssh://git@ssh.github.com:443/<owner>/<repo>.git` until port 22 answers.
- **lean-categories revision.** The audits read a lean-categories checkout that was 231 commits behind `origin/main` (fetched 2026-12-09). Before a unit of sections (c) or (d) is placed, its notion is searched in `origin/main` with `git grep <term> origin/main -- LeanCategories` (read-only; the checkout has another worker's uncommitted toolchain files and is not merged by this feature). A section (d) notion that `origin/main` declares moves to section (c) form, or is marked already stated when sage-extensions has it.
- **Order.** All of Story 1 first. The provenance copy is the source of the upstream table files and of the under-specified units, so the lattice-database import and all unit placement precede its deletion. Retirement is last, after the independent contribution review.

## Validation (in place of a separate quickstart)

| Check | Command or reading |
| --- | --- |
| SC-001 | Each task's commit body or issue comment lists the unit ids it placed; a reader samples by search of the destination |
| SC-002 | `git ls-files` for the deleted paths; `git tag -l 'archive/lattice-research/*'`; `git ls-remote --tags origin 'archive/lattice-research/*'`; blob comparison of lattice-research `HEAD` with research `HEAD` |
| SC-003 | `rg 'provenance/lattice-research|archive/lattice-research'` over research tracked files and the vault; `gh search issues` per repository for the same strings, each hit read |
| SC-004 | `gh repo view dzackgarza/lattice-research --json isArchived,description`; `gh issue list -R dzackgarza/lattice-research --state open` |
| SC-006 | lattice-database source-intake test for the Scharlau–Kirschmer reader |

## Project Structure

```text
specs/798-absorb-lattice-research/
├── spec.md
├── units.md
├── plan.md
├── tasks.md
└── checklists/requirements.md
```

Touched outside this directory: sage-extensions (`TRAPS.md`, `CONTRIBUTING.md`, six owner modules and their tests), sage-indefinite-port (build documentation), lattice-database (`sources/scharlau_kirschmer/`, `src/latticedb/scharlau_kirschmer.py`, its test and README rows), research (`writing/` pages named in `units.md`, `writing/open-questions.md`, policy files, `references/literature/`, the deletions of spec Story 2), the vault, Zotero, and the issue trees of cas-dsl, lean-categories, sage-extensions, sage-stubs, research and lattice-research.

No data model and no interface contract: the feature exposes no interface.
