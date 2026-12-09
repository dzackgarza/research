# Tasks: Absorb lattice-research into the active repositories and retire it

**Input**: [spec.md](spec.md), [units.md](units.md), [plan.md](plan.md)

Unit ids are those of `units.md`, with its "Destination corrections" table applied. The section headings of `units.md` give the sub-groups named below.

**Acceptance of every placement task**: each unit in the task's range is at its destination in the form of spec FR-002. The commit body, or the issue comment, lists the unit ids placed and the ids found already stated at the owner. A unit listed under "Under-specified in the audits" is completed from the source file named there before it is placed.

## Phase 1: Setup

- [ ] T001 Fast-forward each receiving checkout to its `origin/main` and read the files its rules require before a first edit: sage-extensions `AGENTS.md`, `CONTRIBUTING.md`, `TRAPS.md` header; sage-indefinite-port `AGENTS.md`; lean-categories `AGENTS.md`; cas-dsl `AGENTS.md`, `PLAN.md`; lattice-database `AGENTS.md` and the source-intake sections of `README.md`; research `docs/edit-reading-index.md` routes for writing, docs and policy edits.

## Phase 2: User Story 1 — every unit at its active owner (P1)

### Issue-form destinations

- [ ] T010 [P] [US1] cas-dsl#7: post U-e units of the sub-group "cas-dsl#7: sets, modules, rings, categories" as named items, one comment per sub-topic; each item has its value and, where in hand, its ground, or the correction with its replacement.
- [ ] T011 [P] [US1] cas-dsl#8: post U-e units of the sub-group "cas-dsl#8: lattices, forms, groups" U-f-1 to U-f-9, U-h-13 to U-h-15, U-h-16 (specimen half), U-e-276 and U-e-277, same form.
- [ ] T012 [P] [US1] cas-dsl#9: post U-e units of the sub-group "cas-dsl#9: geometry" and U-h-12, same form.
- [ ] T013 [P] [US1] lean-categories: check each of U-d-1 to U-d-77 and U-b-2 against `origin/main` (plan, "lean-categories revision"), then post those it lacks as requests, on the existing issue named by each sub-group heading; open one new issue for each sub-group headed "New issue" and one for U-d-15; the general case of U-c-5 goes under "New issue: categories".
- [ ] T014 [P] [US1] sage-extensions issue tree: U-b-14, U-b-15, U-b-16, U-b-18, U-b-19, U-b-22 the defect parts of U-a-7 and U-a-10, and the defect that `scale()` at `form_modules.py:679` returns a similarity factor against U-b-6, as issue items.
- [ ] T015 [P] [US1] sage-stubs: U-k-1 to U-k-6 as issue items.
- [ ] T016 [P] [US1] Defects in active files: U-n-1 to U-n-10 and the generator gap of U-j-2 and U-j-3 (one item under research#46), each filed at its owner's issue tree (research defects under research#46 by `DEV-59`).

### sage-extensions

- [ ] T020 [US1] Probes and `TRAPS.md` rows for U-a-1 to U-a-112, U-f-11, U-f-12, in a sage-extensions run, in `/home/dzack/gitclones/sage-extensions/TRAPS.md`: one probe script per `TRAPS.md` section, run once in the container under `timeout`; a row per measured finding; an untested vault card per finding that cannot be probed.
- [ ] T021 [US1] Writing run: `CONTRIBUTING.md` rules for U-b-1 to U-b-28 except U-b-2, -14, -15, -16, -18, -19, -22, in `/home/dzack/gitclones/sage-extensions/CONTRIBUTING.md`; a rule is added only where no existing rule covers the case (read API-03 first for U-b-20, -21, -23, -24, -25, -26).
- [ ] T022 [US1] U-c-1, in its own sage-extensions run (spec FR-018; mathematics in `plan.md`, "The six operations"): acceptance assertion at the owner (seen failing), then the method, citing the lean-categories declaration in the commit.
- [ ] T023 [US1] U-c-2: same form.
- [ ] T024 [US1] U-c-3: same form.
- [ ] T025 [US1] U-c-4: same form.
- [ ] T026 [US1] U-c-5: same form.
- [ ] T027 [US1] U-c-6: same form.

### sage-indefinite-port

- [ ] T030 [P] [US1] U-f-10, in a sage-indefinite-port run: check the build dependency, then one entry in the port's build documentation; if the build cannot be checked, an untested vault card.

### lattice-database

- [ ] T040 [US1] U-g-1, U-g-2, in a lattice-database run (card fields per spec FR-010): Zotero record of the source; copy the 18 upstream `ListN`/`GramN` pairs from the provenance copy to `sources/scharlau_kirschmer/`; reader `src/latticedb/scharlau_kirschmer.py`; cards for the 675 records; source-intake test of symmetry and of det = −(listed value) per record; README rows with the record counts per signature as parsed.

### research

- [ ] T050 [US1] Writing run (mathematical prose), after T060: U-h-1 to U-h-38 except U-h-5 and U-h-12 to U-h-15, each into the one page that `units.md` names (bullet, or the "Destination corrections" table where it names one); the statements of `references/literature/lattice-research/dawes2022orbits_source_notes.md` that `writing/` lacks; U-h-20 and U-i-1 into `writing/open-questions.md`; the rekeying rule U-l-57. Each statement is transcribed from the opened source, or stated with its proof where the corrections table says so. The independent reader checks the mathematics written. U-h-5 is a comment on research#915.
- [ ] T051 [US1] Writing run (policy and docs): U-j-1 and U-j-5 in the policy files named; U-j-4 as a reference page under `references/lattice-engines/method-inventories/crystallographic_stack/`.

### Zotero and vault

- [ ] T060 [P] [US1] Zotero: U-l-1 to U-l-56, and each source of a section (h) statement that Zotero lacks, by DOI or arXiv identifier, or by full bibliographic data where the work has neither; Popa's notes with the PDF.
- [ ] T061 [P] [US1] Vault, through the `agent-memory` CLI: U-m-1 to U-m-26 except U-m-2, U-m-11 and U-m-12 (dead links re-pointed, wrong statements corrected, lessons added); the vault committed.
- [ ] T062 [P] [US1] U-m-27: a writing run in `/home/dzack/ai` for the skill text.

**Checkpoint**: SC-001 and SC-006 hold.

## Phase 3: User Story 2 — no copy in research (P2)

- [ ] T070 [US2] Re-point citations U-o-1 to U-o-28 (spec FR-012, FR-012a): tracked research files, vault files, issue bodies, and correction comments for issue comments; a search at execution time finds further links.
- [ ] T071 [US2] Move the 15 third-party texts and `popa_kodaira.pdf` from `references/literature/lattice-research/` to `references/literature/`; rename `vinberg1975arithmetical.md` to `vinberg1967discrete.md` (U-n-11); update the nine readers and the README; delete `dawes2022orbits_source_notes.md` (after T050).
- [ ] T072 [US2] Delete (after every Phase 2 task): `archives/provenance/lattice-research/`; `formalization/coble-enriques/NodeCriteria.lean`, `IsotropicPlanes.lean`, `references.bib`; `references/databases/scharlau-kirschmer-reflective-lorentzian/`; the four `archive/lattice-research/*` tags locally and on the remote; in the vault (U-m-2, U-m-11, U-m-12), the `legacy-lattice-research/` directory, its four sibling `references/legacy-lattice-research-*` files, the eleven archived `SPEC-MAPPING-*` cards and the lattice-research project registration.
- [ ] T075 [US2] Writing run (policy), with T072: the deletion of the sentences of spec Story 2 scenario 3, with its independent reader (spec FR-006a, FR-013a).
- [ ] T073 [US2] Check SC-002, SC-003 and SC-005 by the commands of `plan.md`, and repair what they find.
- [ ] T074 [US2] Terminology audit (spec FR-019) of the research text of this feature that no writing run delivered: a fresh subagent primed with `.agents/references/mathematical-auditor-priming.md` reads it complete; its findings are corrected. Each writing run and each receiving-repository run has its own single audit of its complete deliverable before its push.

**Checkpoint**: Stories 1 and 2 hold; the independent contribution review runs here.

## Phase 4: User Story 3 — retirement (P3)

- [ ] T080 [US3] After the contribution review passes: `gh repo unarchive dzackgarza/lattice-research`; close #6–#11 with the comments of spec Story 3 scenario 2; set the description; `gh repo archive dzackgarza/lattice-research`; comment on research#924; remove the local checkout and the `~/gitclones/lattice-research` link; check SC-004.

## Dependencies

- T001 before all.
- Phase 2 tasks are independent of each other, except T060 before T050.
- T013, T020 and T021 read the vault legacy cards; T072 deletes those cards.
- T040 and T050 read the provenance copy; both precede T071 and T072.
- T070 → T071 → T072 and T075 → T073 → T074 → contribution review → T080.
