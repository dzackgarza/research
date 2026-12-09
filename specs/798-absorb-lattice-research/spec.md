# Feature Specification: Absorb lattice-research into the active repositories and retire it

**Feature Branch**: `main` (no branch; this repository commits on `main`)

**Created**: 2026-12-09

**Status**: Draft

**Input**: Owner assignment, summarized: every unit of content in the retired repository `dzackgarza/lattice-research` is absorbed at its proper active owner in that owner's own form (code in the mature Sage projects, ideas in `writing/` or as open issues, lessons in memory, policy or documentation); history, provenance and byte-identical ports are not absorption; the copies of lattice-research held in research are deleted after the absorption; then lattice-research is archived.

**Tracking issue**: [research#924](https://github.com/dzackgarza/research/issues/924) tracks the retirement of three former repositories. This feature delivers its lattice-research part.

**Unit list**: [`units.md`](units.md) is part of this specification. It lists every unit that no active owner states (687 units), with a stable id `U-<section>-<number>`, grouped by destination, and ends with the units that the audits left under-specified and the source file to read for each.

## Definitions

- **Retired tree**: `dzackgarza/lattice-research` at `cc87614` (556 tracked files).
- **Provenance copy**: `archives/provenance/lattice-research/` in research (2,510 tracked files), which also holds content that is not on the retired tree's `main`: `deleted-history/`, `early-records/`, `historical-branches/`, `agents/`.
- **Unit**: one definition, operation, statement, specimen with its expected value, finding about an engine, lesson, work, or data table. A file is not a unit.
- **cas-dsl**: the repository `dzackgarza/cas-dsl`, the successor of the archived `dzackgarza/lean-cas-dsl` that `AGENTS.md` and `INTENT.md` name as the acceptance authority.
- **Feature number**: 798 is the Spec Kit feature number. It is not research#798. The tracking issue is research#924.
- **Active owner**: research, sage-extensions, sage-indefinite-port, lean-categories, cas-dsl, lattice-database, sage-stubs, sagemath-mypy-plugin, the shared agent configuration at `/home/dzack/ai`, the agent-memory vault at `/home/dzack/.agent-memory-vault`, or the Zotero library.
- **Absorbed**: the active owner states the unit in its own form. A file that mirrors the retired tree's bytes or layout is not absorption.
- **History**: an earlier version of a unit that a later version on the retired tree replaced, and records of process (plans, logs, review reports, agent configuration, backups). History is not migrated. A mathematical requirement, expected value, proof, Sage finding or durable rule inside such a file is a unit.

## User Scenarios & Testing

### User Story 1 - Every unit is at its active owner (Priority: P1)

The owner works only in the active repositories. For any definition, operation, statement, specimen, engine finding or lesson that lattice-research held and that is correct, the owner finds it at the active owner that has authority over that kind of fact, by a search for its mathematical or technical name. Nothing sends the owner back to the retired tree.

**Why this priority**: This is the assignment. The other stories depend on it.

**Independent Test**: For each id in `units.md`, the destination named there holds the unit in the form of FR-002. A reader checks a sample by a search of the destination for the unit's name.

**Acceptance Scenarios**:

1. **Given** an operation in `units.md` section (c) that lean-categories declares, **When** the owner searches sage-extensions (or sage-indefinite-port for an indefinite-lattice algorithm), **Then** the operation is a method at its mathematical owner, written to that repository's rules, with no class or file layout copied from the retired tree's `src/`; names follow sage-extensions' naming rules.
2. **Given** an operation or notion that lean-categories does not declare, **When** the owner reads the lean-categories issue named for it in `units.md` section (d), **Then** the issue states the notion as a request in standard mathematical terms, and no Sage repository carries an implementation of it from this feature.
3. **Given** a specimen in `units.md` section (e), one of U-f-1 to U-f-9, or one of U-h-12 to U-h-15 and the specimen half of U-h-16, **When** the owner reads the named cas-dsl issue (#7, #8 or #9), **Then** the issue lists the specimen as a named item with its expected value (or, where the source gives none, the statement that it gives none) and, where one is in hand, its independent ground; where the retired value is false, the item is the correction: the false statement, the true statement and the reason.
4. **Given** an engine finding in section (a) or U-f-11 or U-f-12, **When** the owner reads sage-extensions `TRAPS.md`, **Then** a row gives the command, the specimen, the engine version and the measured result of a probe run in the shared math container during this feature. A finding that could not be probed has no row and is a vault card whose text says "untested".
5. **Given** a statement in section (h) other than U-h-5 and U-h-12 to U-h-15, **When** the owner opens the named `writing/` page, **Then** the statement is there in the page's conventions with a citation that was opened and read during this feature, or, for U-h-34 to U-h-38, with its complete proof. U-h-5 is a comment on research#915 with its source locators. U-h-20 and the statement in section (i) are entries in `writing/open-questions.md`.
6. **Given** a lesson, convention or policy unit (sections (b), (j), (m)), **When** the owner reads the named policy file, vault card, research#46 issue item (U-j-2, U-j-3) or engine reference page, **Then** it states the unit in that owner's form, with a policy id where the file uses ids.
7. **Given** a work in section (l), **When** the owner searches Zotero, **Then** the item exists with its DOI or arXiv identifier, or, for a work that has neither, its full bibliographic data (and ISBN for a book), and Popa's notes on Kodaira dimension have the PDF attached.
8. **Given** the Scharlau–Kirschmer table of reflective Lorentzian lattices, **When** the owner reads lattice-database, **Then** `sources/scharlau_kirschmer/` holds the 18 upstream `ListN`/`GramN` pairs, a reader module seeds one card for each of the 675 records, and each card's Gram determinant equals the negative of the listed value.
9. **Given** a typing defect in section (k), a port build dependency (U-f-10) or the count table of the Lorentz README (U-g-2), **When** the owner reads sage-stubs' issue tree, sage-indefinite-port's build documentation or lattice-database's README for the source, **Then** the item is there: one issue item per defect; the checked build dependency; the record counts per signature as parsed from the upstream files.

---

### User Story 2 - research holds no copy of lattice-research (Priority: P2)

After Story 1, research no longer holds lattice-research as a record. Nothing in the owner's repositories, issues or vault points at a deleted path.

**Why this priority**: The owner decided the deletion; it is safe only after Story 1.

**Independent Test**: The checks of SC-002 and SC-003.

**Acceptance Scenarios**:

1. **Given** Story 1 holds, **When** the owner lists research, **Then** these are absent: `archives/provenance/lattice-research/`; `formalization/coble-enriques/NodeCriteria.lean` and `IsotropicPlanes.lean`; `formalization/coble-enriques/references.bib`; the directory `references/databases/scharlau-kirschmer-reflective-lorentzian/` (the JSON copy and the README that describes it); `references/literature/lattice-research/dawes2022orbits_source_notes.md`; the directory name `references/literature/lattice-research/`.
2. **Given** the same, **When** the owner runs `git tag -l 'archive/lattice-research/*'` and `git ls-remote --tags origin 'archive/lattice-research/*'`, **Then** both are empty.
3. **Given** the same, **When** the owner reads `AGENTS.md`, `README.md`, `computations/AGENTS.md`, `docs/agents/repository-layout.md`, `formalization/coble-enriques/README.md` and `references/databases/alexeev-engel-two-elementary/README.md`, **Then** the sentences about the copy, the tags and the retired submodule are deleted. No tracked research file outside `specs/798-absorb-lattice-research/` and no vault file says that the copy, the tags or lattice-research was removed or retired or must not be revived.
4. **Given** the same, **When** the owner opens any issue in research, sage-extensions, lean-categories or cas-dsl whose body or comments linked the copy through `main`, **Then** the body states the cited requirement itself or links the active owner, and each comment with such a link is followed in its thread by a correction comment that names the link and states the requirement or the active owner; the two sentences that required retention (research#102, research#725) are gone.
5. **Given** the same, **When** the owner searches the whole vault (every project and the root `index.md`), **Then** no file links into `projects/github.com__dzackgarza__lattice-research/` or into a `legacy-lattice-research` path; the `legacy-lattice-research/` directory, its four sibling `references/legacy-lattice-research-*` files and the eleven archived `SPEC-MAPPING-*` cards are absent; the lattice-research project registration is absent; and the wrong statements listed in section (m) in active cards (listed in `units.md` section (m)) are corrected or deleted.

---

### User Story 3 - lattice-research is retired on GitHub (Priority: P3)

The GitHub repository is read-only, tells a visitor where the work went, and has no open issue that could be dispatched.

**Why this priority**: It is the last step and must follow the independent contribution review.

**Independent Test**: The checks of SC-004.

**Acceptance Scenarios**:

1. **Given** Stories 1 and 2 hold and the independent contribution review has passed, **When** the owner views the repository, **Then** `isArchived` is `true`, the description is one line that names the successor repositories, and no issue is open.
2. **Given** the same, **When** the owner reads issues #6 to #11, **Then** each is closed with one comment that names the active owner of its remaining content: #6 → sage-stubs#5, lean-categories#102, sagemath-mypy-plugin#14, cas-dsl#7; #7 → sage-extensions#109; #8 → cas-dsl#8; #9 → research#727; #10 → cas-dsl#8, sage-extensions#251, lean-categories#35; #11 → research#727.
3. **Given** the same, **When** the owner lists `~/gitclones/`, **Then** the `lattice-research` link and the checkout it points at are absent.
4. **Given** the same, **When** the owner reads research#924, **Then** a comment states what this feature delivered for lattice-research.

### Edge Cases

- **A retired value is false.** It is not migrated as a specimen. The cas-dsl item, or the writing, states the correction (FR-002, specimen row).
- **Two audits disagree about a unit** (one found it absorbed, one did not). The executor reads the named owner locator; if the owner states the unit, the unit is done; otherwise it is placed.
- **A unit in `units.md` is under-specified.** The executor reads the source file that `units.md` names for it in the provenance copy and states the unit; the provenance copy is deleted only after this.
- **A receiving repository's rule forbids the form.** The unit takes the form that repository's intake rule gives (for example, cas-dsl takes issue items from workers, not assertion files).
- **A defect is seen in an active file that did not come from lattice-research.** It is filed at its owner's issue tree (`DEV-59`) and not repaired by this feature (`units.md` section (n)).
- **The repository is already archived** (it was archived on 2026-12-09 at 09:31:55Z following the owner's direction recorded in research#924). It stays archived during Stories 1 and 2 and is unarchived only for the time needed to close its issues and set its description.
- **An issue link is pinned to a commit SHA.** It still resolves after the deletion and is left as it is.

## Requirements

### Functional Requirements

- **FR-001 (scope)**: The feature MUST place every unit listed in `units.md`. The list is the union of the gap results of the ten audits recorded in the run (`work.md`, audits 1–10), which cover the retired tree and the provenance copy's content outside `main`.
- **FR-002 (form by kind)**: Each unit MUST take the form of its kind:

  | Kind of unit | Destination | Form |
  | --- | --- | --- |
  | Operation that lean-categories declares | sage-extensions; sage-indefinite-port for indefinite-lattice algorithms (code only; it receives no expected values) | A method at its mathematical owner, by that repository's rules |
  | Operation or notion that lean-categories does not declare | lean-categories issue tree | A request that states the notion, in the existing issue for that foundation or a new one |
  | Specimen with expected value | cas-dsl issue #7 (sets, modules, rings, categories), #8 (lattices, forms, groups), #9 (geometry) | A named item stated in mathematical terms with no engine spelling, with its value and, where one is in hand, its independent ground; where the source gives no value, the item says so and asks the invariant; a false retired value becomes the correction with its replacement |
  | Finding about Sage or another engine | sage-extensions `TRAPS.md` | A row with command, specimen, version, measured result; without a probe, a vault card that says "untested" |
  | Rejection of a Sage surface, or a naming or convention rule | sage-extensions `CONTRIBUTING.md` | A rule in that file's form, only where no existing rule covers it |
  | Open question about an API | the owning repository's issue tree | One issue item |
  | Build dependency of sage-indefinite-port | sage-indefinite-port's build documentation | One entry, after the build is checked; if the build cannot be checked, a vault card that says "untested" |
  | Elementary statement with no citable work in hand (U-h-34 to U-h-38) | research `writing/`, the page named in `units.md` | The statement with its complete proof |
  | Fact about a method surface of Sage | research issue tree, under research#46 | One issue item that names the gap of the `docs/sage-inventory` generator and lists the facts |
  | Reference text about an engine's command-line interface | research `references/lattice-engines/method-inventories/` | One reference page in that directory's form |
  | Statement with a source in hand | a named page of research `writing/` | The page's conventions, transcribed from the opened source |
  | Idea without a source in hand | `writing/open-questions.md` or a research issue | One entry |
  | Lesson about how to work | vault card, or the policy file that governs the area | A card or a rule with an id |
  | Typing defect of Sage | sage-stubs issue | One issue item |
  | Work that Zotero lacks | Zotero | An item by DOI or arXiv identifier, or by full bibliographic data (ISBN for a book) where the work has neither; attachment where one is in hand |
  | Data table | lattice-database | Source files under `sources/<table>/`, a reader module, cards |
  | Wrong statement in an active vault card | the vault | Corrected through the `agent-memory` CLI, or the card deleted |
  | Defect in an active file not from lattice-research | that owner's issue tree | Filed, not repaired |
  | History | none | Not migrated |

- **FR-003 (lean-categories first)**: An operation MUST be implemented in a Sage repository only when lean-categories declares its notion; the executor cites the `.lean` declaration in the commit. Otherwise the unit is a lean-categories request. (Source: sage-extensions `AGENTS.md:984-993` and `CONTRIBUTING.md` `STY-126` at `16f95a64`: an earlier version is absorbed by semantic reconciliation; a notion that lean-categories lacks is requested there and not carried over; neither a wholesale copy nor a minimal trim is reconciliation.)
- **FR-004 (cas-dsl intake)**: The feature MUST NOT add or change an assertion file in cas-dsl. Specimens are issue items. (Source: cas-dsl `AGENTS.md:33` at `4399555`: acceptance input belongs to the separately authorized planner; cas-dsl#8: assertions are admitted after the upstream definitions exist, and each historical assertion is represented by an existing valid assertion, a newly admitted one, or an explicit correction with its replacement.)
- **FR-005 (measured findings)**: A `TRAPS.md` row MUST come from a probe run during this feature in `ghcr.io/dzackgarza/sage:develop`. One probe script covers a group of findings; it runs once, in the foreground, under `timeout`, on the smallest specimen.
- **FR-006 (sources)**: A definition, statement or citation written into `writing/` MUST be transcribed from a source opened during this feature, and its citation key MUST resolve in the page's bibliography. An elementary statement for which no citable work is in hand (U-h-34 to U-h-38) is written with its complete proof instead, and the independent reader checks the proof.
- **FR-007 (protected tests)**: The feature MUST NOT modify, delete or rename a file under research `tests/constructions/` or `tests/user_simulations/`. An edit to `tests/constructions/CONTRIBUTING.md` is allowed.
- **FR-006a (prose route)**: The prose parts of this feature are delivered under the writing workflow (`speckit-flow start --workflow writing`), with its compare stage and independent reader: the mathematical prose (section (h), the Dawes-note absorption of FR-011, section (i)), where the reader also checks the mathematics written; and the policy text (section (b) rules, the section (j) policy units, the deletions of Story 2 scenario 3). The reader's result is part of the acceptance of Story 1 scenarios 5 and 6.
- **FR-008 (writing only)**: For edits to `writing/`, the feature MUST NOT render, build, test or run a checker.
- **FR-009 (bibliography)**: Of the retired `references.bib` the entries after line 944 are a copy of `oscar-system/Oscar.jl/docs/oscar_references.bib` and MUST NOT be migrated. Of the curated entries before it, those that Zotero lacks (listed in `units.md` section (l)) MUST be added to Zotero. The six works that the theory notes cite and Zotero lacks MUST be added the same way. A source that a section (h) statement cites and Zotero lacks is added to Zotero before the statement is written.
- **FR-010 (table import)**: The Scharlau–Kirschmer import MUST read the upstream files held at `archives/provenance/lattice-research/deleted-history/theory/computations/fixtures/lorentz/` and MUST NOT read the JSON copy. It follows lattice-database's intake form: printed files under `sources/<source>/`, a reader module under `src/latticedb/`, cards seeded from it; a field the card schema cannot hold becomes a named lattice-database issue. Each card holds what lattice-database's one-way intake rule requires of a source: the Gram tensor, the source reference (file and ordinal), and every claim the record states (determinant, symbol, facet count, cusp count), in the fields of the existing card model. Card identifiers come from lattice-database's existing seeding. The source work is recorded in Zotero first, as that repository's intake asks.
- **FR-011 (other identical files)**: The 15 extracted texts of published works and Popa's PDF under `references/literature/lattice-research/` MUST move to `references/literature/`, with the nine files that read them updated and the README's sentences about the retired repository removed. `dawes2022orbits_source_notes.md` MUST be absorbed into `writing/` (statements that `writing/` lacks, checked against arXiv:2205.10601) and then deleted. `computations/scripts/coble-discriminant/coble_standard_target_discriminant_orbits.sage` and `computations/scripts/components/hodge-periods/foliation.lib` stay.
- **FR-012 (re-pointing before deletion)**: Before the deletion, every tracked file and vault file that links the provenance copy or the tags through a path that the deletion breaks MUST state the cited requirement itself or link the active owner. Every issue body with such a link is corrected the same way. A dead link in an existing issue comment is handled when a later comment in the same thread names that link and states the requirement or the active owner. The starting list is `units.md` section (o); a search at execution time is the scope.
- **FR-013a (order of the sentence deletions)**: The sentences of Story 2 scenario 3 are deleted after every unit is placed, in the same step as the deletion of the copy.
- **FR-013 (deletion)**: After every unit is placed, the feature MUST delete the paths and tags of Story 2 scenarios 1 and 2 (tags locally and on the remote), and delete the sentences of scenario 3. Among repository files, vault files and issues, the retirement is reported only in the correction comments of FR-012a, the research#924 comment and in the lattice-research closing comments and description. `units.md` stays as part of this specification.
- **FR-014 (retirement)**: After the independent contribution review passes, the feature MUST: unarchive `dzackgarza/lattice-research`; close issues #6–#11 with the comments of Story 3 scenario 2; set the description; archive the repository; remove the local checkout and the `~/gitclones/lattice-research` link; comment on research#924. The final report to the owner states that the repository was archived before the work and was unarchived only for the time needed to close its issues.
- **FR-012a (issue edits)**: Each issue correction is a new comment that names what was wrong (the dead link or the sentence that required the copy) and states the requirement or the active owner. Where the issue body is edited as well, the correction sits beside the old text in strikethrough; only text that would mislead after the deletion is pruned. Existing comments are not edited.
- **FR-015 (no mapping document)**: The feature MUST NOT deliver a maintained index from retired paths to new owners. `units.md` is the feature's work input; its source locators point into the deleted copy after delivery, and it is not maintained.
- **FR-016 (privacy)**: No commit, issue or file leaving this machine quotes the owner's messages.
- **FR-017 (delivery)**: Each touched repository's work is committed and pushed on `main`; the vault is committed. research has one line of record, so the `writing/` additions of this feature are pushed with the rest: the deletion and the retirement need `main` pushed, and the owner's assignment covers the whole feature.
- **FR-018 (receiving repositories' workflows)**: The part of this feature in a repository whose rules require its own Spec Kit run (sage-extensions, lattice-database, sage-indefinite-port, `/home/dzack/ai`) is done under a run started in that repository. For the six operations of section (c), that run's design fixes the method name, owner class and return type by sage-extensions' rules; this specification fixes the mathematics (`plan.md`, "The six operations"). U-c-1 adds the scale ideal and the norm ideal as operations. What the existing name `scale()` means is the separate unit U-b-6, which this feature places in its own form and does not decide by code.
- **FR-019 (terminology audit)**: The pre-push terminology audit of `AGENTS.md` is run once on each coherent deliverable, complete, before that deliverable's push: the deliverable of each writing run, the deliverable of each receiving-repository run, and (task T074) the remaining research text of this feature. A fresh subagent primed with `.agents/references/mathematical-auditor-priming.md` reads the deliverable, and its findings are corrected. No deliverable is audited in parts.

### Key Entities

- **Unit**: id, kind, statement, source locator in the retired tree or provenance copy, destination, form.
- **Destination**: an active owner and the intake form its rules give.
- **Copy**: a path or tag in research that holds lattice-research as a record.
- **Citation of a copy**: a tracked file, vault file, issue or comment that links a copy.

## Success Criteria

### Measurable Outcomes

- **SC-001**: For each id in `units.md` sections (a)–(m), the named destination holds the unit in the form of FR-002. Section (n) defects are filed. A unit is not counted as placed by a pointer to the retired tree or to a deleted path.
- **SC-002**: The paths and tags of Story 2 scenarios 1 and 2 are absent. A blob comparison of the retired tree's `HEAD` with research's tracked files returns, apart from the empty blob, only the 15 third-party literature texts, `popa_kodaira.pdf`, `foliation.lib` and `coble_standard_target_discriminant_orbits.sage`. Apart from this feature's directory `specs/798-absorb-lattice-research/`, no directory in research is named for the retired repository.
- **SC-003**: A search of the owner's repositories' tracked files, the vault and issue bodies (open and closed) finds no link that the deletion broke and no sentence that requires the copy to be kept. Each such link in an issue comment has a later correction comment in its thread.
- **SC-004**: `gh repo view dzackgarza/lattice-research --json isArchived,description` reports `true` and a non-empty description; `gh issue list -R dzackgarza/lattice-research --state open` is empty; the closing comments are dated after SC-001 to SC-003 hold and after the contribution review; the local checkout and link are absent.
- **SC-005**: No active repository gained a file whose bytes equal a retired file's (other than the upstream table files of FR-010 and the third-party texts and PDF that FR-011 moves within research) or a directory that mirrors the retired tree's layout.
- **SC-006**: The 675 Scharlau–Kirschmer records are cards in lattice-database, each with a symmetric Gram matrix whose determinant is the negative of the listed value.

## Design rationale and prior art

- **Why by unit and by kind.** The copy in research preserved bytes and absorbed nothing: its files sit under an archive path where no owner states their content in its own form. The receiving repositories each have an intake rule (FR-003, FR-004, FR-010), so the kind of fact decides the destination and the form.
- **Alternatives rejected.** (A) Keep the provenance copy and archive: the owner rejected provenance as absorption. (B) Copy files into the active repositories: byte-identical ports are rejected, and sage-extensions' reconciliation rule forbids a wholesale copy. (C) Port the retired `src/` classes: superseded by the lean-categories ontology; sage-extensions#60 comment 7239055418 gives a per-operation disposition instead of a class copy.
- **Archive procedure.** GitHub's guidance (`github/docs`, `data/reusables/repositories/archiving-repositories-recommendation.md`): close all issues and pull requests and update the README and description before archiving; issues of an archived repository are read-only until it is unarchived. Hence the unarchive, close, describe, archive sequence.
- **Tags.** Each `archive/lattice-research/*` tag commit is a branch head on the lattice-research remote or an ancestor of its `main`, so deleting the tags in research loses no history.
- **Lean copies.** `hessian_rank_le_two_of_singular` is at lean-categories `LeanCategories/AlgebraicGeometry/HessianSingular.lean`; `IsotropicPlanes.lean` holds statements proved only by `sorry`, and the writing states them.
- **Table source.** The JSON copy fails its own arithmetic (212 of 674 records without a Gram matrix; 237 with a determinant that differs from the stated one). The upstream files pass an exact check on all 675 records (2026-12-09). The upstream site is offline.

## Assumptions

- The owner's decision to delete the copies in research covers the provenance directory, the two Lean copies, the JSON copy, the four tags and the rule text that says to retain them. The further identical files found later (FR-011) are decided here by kind: third-party sources in use stay; a retired note is absorbed and deleted; an unread bibliography copy is deleted.
- The archived GitHub repository is the only copy of the history; removing the local checkout follows from that. The checkout has no unpushed commit, stash, or untracked file.
- research#924's sentence that says to reuse the provenance copy was written before this feature's deletion is carried out; the owner's direct decision to delete governs, and #924 is re-pointed.
- Zotero is reachable at `http://127.0.0.1:23119`. If it is not, the Zotero units are the one external dependency that blocks Story 1.
- Counts in `units.md` are those of the audits; an executor that finds a unit already stated at its owner marks it done without a change.
