# Implementation Plan: Absorb lattice-research into the active repositories and retire it

**Branch**: `main` | **Date**: 2026-12-09 | **Spec**: [spec.md](spec.md)

**Input**: Feature specification from `specs/798-absorb-lattice-research/spec.md`; unit list [units.md](units.md).

## Summary

Each of the 687 units of `units.md` is placed at its destination in the form that spec FR-002 gives for its kind. Then the copies of lattice-research in research are deleted, and the GitHub repository is retired. The work is mostly text and issue edits in seven places; the code part is six operations in sage-extensions and one source importer in lattice-database.

## Technical Context

**Language/Version**: Python 3 with SageMath in `ghcr.io/dzackgarza/sage:develop` (sage-extensions, lattice-database probes and tests); Markdown (writing, policy, issues).

**Primary Dependencies**: `gh` (issues, archive), `agent-memory` CLI (vault), Zotero local API at `http://127.0.0.1:23119` (the `zotero` skill), `git`.

**Storage**: Git repositories; GitHub issues; the Zotero library; the vault.

**Testing**: sage-extensions: one focused test file per operation through its focused recipe. lattice-database: the source-intake selector for the new reader. Probes for `TRAPS.md`: one script per finding group, run once under `timeout` in the container. Prose: no render, test or checker (spec FR-008).

**Target Platform**: this host and its math container.

**Project Type**: migration across existing repositories.

**Performance Goals**: Not stated by the request.

**Constraints**: Not stated by the request.

**Scale/Scope**: 687 units; counts per destination are in `units.md`.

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
| Pre-push terminology audit (`AGENTS.md`) | Once per coherent deliverable, before its push (spec FR-019); task T074 for the remaining research text |
| Removal means deletion | The retain sentences are deleted; nothing tracked reports the removal |

No violation; no complexity to justify.

## Decisions (Phase 0)

- **Issue-form units are posted as grouped comments.** One comment per sub-topic on the owning issue (cas-dsl#7, #8, #9; the named lean-categories issues), each unit a named item with its mathematical statement. Rationale: the receiving planner reads items by topic; one comment per unit would bury the issue. A new lean-categories issue is opened only for a sub-group that `units.md` marks "new issue".
- **Under-specified units are completed from the source before posting.** The last section of `units.md` names the file to read for each. A unit whose source gives no value is posted as an item that says so and asks the invariant (spec FR-002, specimen row). A unit that is ill-posed or false in the source is posted as a correction. No unit is dropped.
- **Probe grouping.** Findings are probed by `TRAPS.md` section, one script per section; each finding is one small call that prints the claimed behaviour beside the observed one. A finding whose call needs an engine that the container lacks becomes an untested vault card.
- **The six operations.** Each is done in a sage-extensions run (spec FR-018), with its acceptance assertion at its owner written first and seen failing. The mathematics each run implements:

  | Unit | Input | Output |
  | --- | --- | --- |
  | U-c-1 | a lattice (L, b) over R | the scale ideal ⟨b(x,y)⟩ ⊆ R and, as a second operation, the norm ideal ⟨b(x,x)⟩ ⊆ R; the name `scale()` is the separate unit U-b-6 |
  | U-c-2 | a lattice L over R and a ring R′ ⊇ R | the module Hom_R(L, R′) with its evaluation pairing; the name states which duality (never bare `dual`) |
  | U-c-3 | a finite abelian group | the multiset of prime powers of its primary decomposition |
  | U-c-4 | a subgroup G ≤ O(q_L) and a finite family F of subsets of the discriminant module that G maps to itself under the induced action on the power set | the set of G-orbits on F (orbits of subsets, not of elements) |
  | U-c-5 | a subgroup H of an orthogonal group G | the centralizer of H in G, as a subgroup |
  | U-c-6 | a finitely generated subgroup M ⊆ L ⊗ ℚ | the least positive integer n with nM ⊆ L, and nM as a subgroup of L |
- **Runs in receiving repositories.** sage-extensions: one run per operation, one for the `TRAPS.md` rows, one writing run for `CONTRIBUTING.md`. lattice-database: one run for the import. sage-indefinite-port: one run for the build entry. `/home/dzack/ai`: one writing run for U-m-27. Issue comments, Zotero items and vault cards are not repository edits; each is made by the task that `tasks.md` assigns it to, whichever run that task is in.
- **Acceptance at boundaries.** Each run's own boundary hooks carry its acceptance; this feature adds no recipe to research.
- **Prose parts use the writing workflow** (spec FR-006a): one writing run for the mathematical prose in research `writing/`, one for the sage-extensions `CONTRIBUTING.md` rules, one for research policy text, and one for the retain-sentence deletions at the deletion step. Each has its independent reader.
- **Network.** SSH to `github.com:22` times out on this host since its restart on 2026-12-09; pushes use `ssh://git@ssh.github.com:443/<owner>/<repo>.git` until port 22 answers.
- **lean-categories revision.** The audits read a lean-categories checkout that was 231 commits behind `origin/main` (fetched 2026-12-09). Before a unit of sections (c) or (d) is placed, its notion is searched in `origin/main` with `git grep <term> origin/main -- LeanCategories` (read-only; the checkout has another worker's uncommitted toolchain files and is not merged by this feature). A section (d) notion that `origin/main` declares moves to section (c) form, or is marked already stated when sage-extensions has it.
- **Order.** All of Story 1 first. The provenance copy is the source of the upstream table files and of the under-specified units, so the lattice-database import and all unit placement precede its deletion. Retirement is last, after the independent contribution review.

## Validation (in place of a separate quickstart)

| Check | Command or reading |
| --- | --- |
| SC-001 | Each task's commit body or issue comment lists every unit id it placed; the union of those lists is compared with the ids of `units.md`. A reader's sample checks the form only |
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
