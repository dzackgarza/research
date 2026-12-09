# Tasks: Absorb lattice-research into the active repositories and retire it

**Input**: [spec.md](spec.md), [units.md](units.md), [plan.md](plan.md)

Unit ids are those of `units.md`, with its "Destination corrections" table applied. The section headings of `units.md` give the sub-groups named below.

**Acceptance of every placement task**: each unit in the task's range is at its destination in the form of spec FR-002. The commit body, or the issue comment, lists the unit ids placed and the ids found already stated at the owner. A unit listed under "Under-specified in the audits" is completed from the source file named there before it is placed.

## Phase 1: Setup

- [ ] T001 Fast-forward each receiving checkout to its `origin/main` and read the files its rules require before a first edit: sage-extensions `AGENTS.md`, `CONTRIBUTING.md`, `TRAPS.md` header; sage-indefinite-port `AGENTS.md`; lean-categories `AGENTS.md`; cas-dsl `AGENTS.md`, `PLAN.md`; lattice-database `AGENTS.md` and the source-intake sections of `README.md`; research `docs/edit-reading-index.md` routes for writing, docs and policy edits.

## Phase 2: User Story 1 — every unit at its active owner (P1)

### Issue-form destinations

- [ ] T010 [P] [US1] cas-dsl#7: post U-e units of the sub-group "cas-dsl#7: sets, modules, rings, categories" as named items, one comment per sub-topic; each item has its value and, where in hand, its ground, or the correction with its replacement.
- [ ] T011 [P] [US1] cas-dsl#8: post U-e units of the sub-group "cas-dsl#8: lattices, forms, groups" and U-f-1 to U-f-9, same form.
- [ ] T012 [P] [US1] cas-dsl#9: post U-e units of the sub-group "cas-dsl#9: geometry", same form.
- [ ] T013 [P] [US1] lean-categories: check each of U-d-1 to U-d-77 and U-b-2 against `origin/main` (plan, "lean-categories revision"), then post those it lacks as requests, on the existing issue named by each sub-group heading; open one new issue for each sub-group headed "New issue".
- [ ] T014 [P] [US1] sage-extensions issue tree: U-b-14, U-b-15, U-b-16, U-b-18, U-b-19, U-b-22 as issue items.
- [ ] T015 [P] [US1] sage-stubs: U-k-1 to U-k-6 as issue items.
- [ ] T016 [P] [US1] Defects in active files: U-n-1 to U-n-10, each filed at its owner's issue tree (research defects under research#46 by `DEV-59`).

### sage-extensions

- [ ] T020 [US1] Probes and `TRAPS.md` rows for U-a-1 to U-a-110, U-f-11, U-f-12 in `/home/dzack/gitclones/sage-extensions/TRAPS.md`: one probe script per `TRAPS.md` section, run once in the container under `timeout`; a row per measured finding; an untested vault card per finding that cannot be probed.
- [ ] T021 [US1] Writing run: `CONTRIBUTING.md` rules for U-b-1 to U-b-28 except U-b-2, -14, -15, -16, -18, -19, -22, in `/home/dzack/gitclones/sage-extensions/CONTRIBUTING.md`; a rule is added only where no existing rule covers the case (read API-03 first for U-b-20, -21, -23, -24, -25, -26).
- [ ] T022 [US1] U-c-1: acceptance assertion at the owner (seen failing), then the method, citing the lean-categories declaration in the commit.
- [ ] T023 [US1] U-c-2: same form.
- [ ] T024 [US1] U-c-3: same form.
- [ ] T025 [US1] U-c-4: same form.
- [ ] T026 [US1] U-c-5: same form.
- [ ] T027 [US1] U-c-6: same form.

### sage-indefinite-port

- [ ] T030 [P] [US1] U-f-10: check the build dependency, then one entry in the port's build documentation; if the build cannot be checked, an untested vault card.

### lattice-database

- [ ] T040 [US1] U-g-1, U-g-2: Zotero record of the source; copy the 18 upstream `ListN`/`GramN` pairs from the provenance copy to `sources/scharlau_kirschmer/`; reader `src/latticedb/scharlau_kirschmer.py`; cards for the 675 records; source-intake test of symmetry and of det = −(listed value) per record; README rows with the record counts per signature as parsed.

### research

- [ ] T050 [US1] Writing run (mathematical prose): U-h-1 to U-h-38 and the statements of `references/literature/lattice-research/dawes2022orbits_source_notes.md` that `writing/` lacks, each transcribed from the opened source into the page that `units.md` names; U-i-1 into `writing/open-questions.md`. The independent reader checks the mathematics written.
- [ ] T051 [US1] Writing run (policy and docs): U-j-1 and U-j-5 in the policy files named; U-j-2, U-j-3 through the `docs/sage-inventory` generator input; U-j-4 as a reference page under `references/lattice-engines/method-inventories/crystallographic_stack/`.

### Zotero and vault

- [ ] T060 [P] [US1] Zotero: U-l-1 to U-l-57, by DOI or arXiv identifier, or by full bibliographic data where the work has neither; Popa's notes with the PDF.
- [ ] T061 [P] [US1] Vault, through the `agent-memory` CLI: U-m-1 to U-m-27 (dead links re-pointed, wrong statements corrected, lessons added; U-m-27 in `/home/dzack/ai`); the vault committed.

**Checkpoint**: SC-001 and SC-006 hold.

## Phase 3: User Story 2 — no copy in research (P2)

- [ ] T070 [US2] Re-point citations U-o-1 to U-o-28 (spec FR-012, FR-012a): tracked research files, vault files, issue bodies, and correction comments for issue comments; a search at execution time finds further links.
- [ ] T071 [US2] Move the 15 third-party texts and `popa_kodaira.pdf` from `references/literature/lattice-research/` to `references/literature/`; rename `vinberg1975arithmetical.md` to `vinberg1967discrete.md` (U-n-11); update the nine readers and the README; delete `dawes2022orbits_source_notes.md` (after T050).
- [ ] T072 [US2] Delete (after every Phase 2 task): `archives/provenance/lattice-research/`; `formalization/coble-enriques/NodeCriteria.lean`, `IsotropicPlanes.lean`, `references.bib`; `references/databases/scharlau-kirschmer-reflective-lorentzian/`; the sentences of spec Story 2 scenario 3; the four `archive/lattice-research/*` tags locally and on the remote; in the vault, the `legacy-lattice-research/` directory, its four sibling `references/legacy-lattice-research-*` files, the eleven archived `SPEC-MAPPING-*` cards and the lattice-research project registration.
- [ ] T073 [US2] Check SC-002, SC-003 and SC-005 by the commands of `plan.md`, and repair what they find.

**Checkpoint**: Stories 1 and 2 hold; the independent contribution review runs here.

## Phase 4: User Story 3 — retirement (P3)

- [ ] T080 [US3] After the contribution review passes: `gh repo unarchive dzackgarza/lattice-research`; close #6–#11 with the comments of spec Story 3 scenario 2; set the description; `gh repo archive dzackgarza/lattice-research`; comment on research#924; remove the local checkout and the `~/gitclones/lattice-research` link; check SC-004.

## Dependencies

- T001 before all.
- Phase 2 tasks are independent of each other.
- T040 and T050 read the provenance copy; both precede T071 and T072.
- T070 → T071 → T072 → T073 → contribution review → T080.
