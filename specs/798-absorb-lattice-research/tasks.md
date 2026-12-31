<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Tasks: Absorb lattice-research into the active repositories and retire it

- **Feature:** `798-absorb-lattice-research`
- **Workflow:** `owner-sdd`

## Milestone v1.0: Tasks: Absorb lattice-research into the active repositories and retire it
- **Deliverable:** Tasks: Absorb lattice-research into the active repositories and retire it
- **Inspect:** `see plan.md`
- **Acceptance:** `just test`
- **Budget:** 30h

### U01 (T001) — 1h [standard]
- [ ] T001 Fast-forward each receiving checkout to its `origin/main` and read the files its rules require before a first edit: sage-extensions `AGENTS.md`, `CONTRIBUTING.md`, `TRAPS.md` header; sage-indefinite-port `AGENTS.md`; lean-categories `AGENTS.md`; cas-dsl `AGENTS.md`, `PLAN.md`; lattice-database `AGENTS.md` and the source-intake sections of `README.md`; research `docs/edit-reading-index.md` routes for writing, docs and policy edits.
  - Acceptance: see spec.md and plan.md

### U02 (T010) — 1h [standard]
- [ ] T010 [P] [US1] cas-dsl#7: post U-e units of the sub-group "cas-dsl#7: sets, modules, rings, categories" as named items, one comment per sub-topic; each item has its value and, where in hand, its ground, or the correction with its replacement.
  - Acceptance: see spec.md and plan.md

### U03 (T011) — 1h [standard]
- [ ] T011 [P] [US1] cas-dsl#8: post U-e units of the sub-group "cas-dsl#8: lattices, forms, groups" U-f-1 to U-f-9, U-h-13 to U-h-15, U-h-16 (specimen half), U-e-276 and U-e-277, same form.
  - Acceptance: see spec.md and plan.md

### U04 (T012) — 1h [standard]
- [ ] T012 [P] [US1] cas-dsl#9: post U-e units of the sub-group "cas-dsl#9: geometry" and U-h-12, same form.
  - Acceptance: see spec.md and plan.md

### U05 (T013) — 1h [standard]
- [ ] T013 [P] [US1] lean-categories: check each of U-d-1 to U-d-77 and U-b-2 against `origin/main` (plan, "lean-categories revision"), then post those it lacks as requests, on the existing issue named by each sub-group heading; open one new issue for each sub-group headed "New issue" and one for U-d-15; the general case of U-c-5 goes under "New issue: categories".
  - Acceptance: see spec.md and plan.md

### U06 (T014) — 1h [standard]
- [ ] T014 [P] [US1] sage-extensions issue tree: U-b-14, U-b-15, U-b-16, U-b-18, U-b-19, U-b-22 the defect parts of U-a-7 and U-a-10, and the defect that `scale()` at `form_modules.py:679` returns a similarity factor against U-b-6, as issue items.
  - Acceptance: see spec.md and plan.md

### U07 (T015) — 1h [standard]
- [ ] T015 [P] [US1] sage-stubs: U-k-1 to U-k-6 as issue items.
  - Acceptance: see spec.md and plan.md

### U08 (T016) — 1h [standard]
- [ ] T016 [P] [US1] Defects in active files: U-n-1 to U-n-10 and the generator gap of U-j-2 and U-j-3 (one item under research#46), each filed at its owner's issue tree (research defects under research#46 by `DEV-59`).
  - Acceptance: see spec.md and plan.md

### U09 (T020) — 1h [standard]
- [ ] T020 [US1] Probes and `TRAPS.md` rows for U-a-1 to U-a-112, U-f-11, U-f-12, in a sage-extensions run, in `/home/dzack/gitclones/sage-extensions/TRAPS.md`: one probe script per `TRAPS.md` section, run once in the container under `timeout`; a row per measured finding; an untested vault card per finding that cannot be probed.
  - Acceptance: see spec.md and plan.md

### U10 (T021) — 1h [standard]
- [ ] T021 [US1] Writing run: `CONTRIBUTING.md` rules for U-b-1 to U-b-28 except U-b-2, -14, -15, -16, -18, -19, -22, in `/home/dzack/gitclones/sage-extensions/CONTRIBUTING.md`; a rule is added only where no existing rule covers the case (read API-03 first for U-b-20, -21, -23, -24, -25, -26).
  - Acceptance: see spec.md and plan.md

### U11 (T022) — 1h [standard]
- [ ] T022 [US1] U-c-1, in its own sage-extensions run (spec FR-018; mathematics in `plan.md`, "The six operations"): acceptance assertion at the owner (seen failing), then the method, citing the lean-categories declaration in the commit.
  - Acceptance: see spec.md and plan.md

### U12 (T023) — 1h [standard]
- [ ] T023 [US1] U-c-2: same form.
  - Acceptance: see spec.md and plan.md

### U13 (T024) — 1h [standard]
- [ ] T024 [US1] U-c-3: same form.
  - Acceptance: see spec.md and plan.md

### U14 (T025) — 1h [standard]
- [ ] T025 [US1] U-c-4: same form.
  - Acceptance: see spec.md and plan.md

### U15 (T026) — 1h [standard]
- [ ] T026 [US1] U-c-5: same form.
  - Acceptance: see spec.md and plan.md

### U16 (T027) — 1h [standard]
- [ ] T027 [US1] U-c-6: same form.
  - Acceptance: see spec.md and plan.md

### U17 (T030) — 1h [standard]
- [ ] T030 [P] [US1] U-f-10, in a sage-indefinite-port run: check the build dependency, then one entry in the port's build documentation; if the build cannot be checked, an untested vault card.
  - Acceptance: see spec.md and plan.md

### U18 (T040) — 1h [standard]
- [ ] T040 [US1] U-g-1, U-g-2, in a lattice-database run (card fields per spec FR-010): Zotero record of the source; copy the 18 upstream `ListN`/`GramN` pairs from the provenance copy to `sources/scharlau_kirschmer/`; reader `src/latticedb/scharlau_kirschmer.py`; cards for the 675 records; source-intake test of symmetry and of det = −(listed value) per record; README rows with the record counts per signature as parsed.
  - Acceptance: see spec.md and plan.md

### U19 (T050) — 1h [standard]
- [ ] T050 [US1] Writing run (mathematical prose), after T060: U-h-1 to U-h-38 except U-h-5 and U-h-12 to U-h-15, each into the one page that `units.md` names (bullet, or the "Destination corrections" table where it names one); the statements of `references/literature/lattice-research/dawes2022orbits_source_notes.md` that `writing/` lacks; U-h-20 and U-i-1 into `writing/open-questions.md`; the rekeying rule U-l-57. Each statement is transcribed from the opened source, or stated with its proof where the corrections table says so. The independent reader checks the mathematics written. U-h-5 is a comment on research#915.
  - Acceptance: see spec.md and plan.md

### U20 (T051) — 1h [standard]
- [ ] T051 [US1] Writing run (policy and docs): U-j-1 and U-j-5 in the policy files named; U-j-4 as a reference page under `references/lattice-engines/method-inventories/crystallographic_stack/`.
  - Acceptance: see spec.md and plan.md

### U21 (T060) — 1h [standard]
- [ ] T060 [P] [US1] Zotero: U-l-1 to U-l-56, and each source of a section (h) statement that Zotero lacks, by DOI or arXiv identifier, or by full bibliographic data where the work has neither; Popa's notes with the PDF.
  - Acceptance: see spec.md and plan.md

### U22 (T061) — 1h [standard]
- [ ] T061 [P] [US1] Vault, through the `agent-memory` CLI: U-m-1 to U-m-26 except U-m-2, U-m-11 and U-m-12 (dead links re-pointed, wrong statements corrected, lessons added); the vault committed.
  - Acceptance: see spec.md and plan.md

### U23 (T062) — 1h [standard]
- [ ] T062 [P] [US1] U-m-27: a writing run in `/home/dzack/ai` for the skill text.
  - Acceptance: see spec.md and plan.md

### U24 (T070) — 1h [standard]
- [ ] T070 [US2] Re-point citations U-o-1 to U-o-28 (spec FR-012, FR-012a): tracked research files, vault files, issue bodies, and correction comments for issue comments; a search at execution time finds further links.
  - Acceptance: see spec.md and plan.md

### U25 (T071) — 1h [standard]
- [ ] T071 [US2] Move the 15 third-party texts and `popa_kodaira.pdf` from `references/literature/lattice-research/` to `references/literature/`; rename `vinberg1975arithmetical.md` to `vinberg1967discrete.md` (U-n-11); update the nine readers and the README; delete `dawes2022orbits_source_notes.md` (after T050).
  - Acceptance: see spec.md and plan.md

### U26 (T072) — 1h [standard]
- [ ] T072 [US2] Delete (after every Phase 2 task): `archives/provenance/lattice-research/`; `formalization/coble-enriques/NodeCriteria.lean`, `IsotropicPlanes.lean`, `references.bib`; `references/databases/scharlau-kirschmer-reflective-lorentzian/`; the four `archive/lattice-research/*` tags locally and on the remote; in the vault (U-m-2, U-m-11, U-m-12), the `legacy-lattice-research/` directory, its four sibling `references/legacy-lattice-research-*` files, the eleven archived `SPEC-MAPPING-*` cards and the lattice-research project registration.
  - Acceptance: see spec.md and plan.md

### U27 (T075) — 1h [standard]
- [ ] T075 [US2] Writing run (policy), with T072: the deletion of the sentences of spec Story 2 scenario 3, with its independent reader (spec FR-006a, FR-013a).
  - Acceptance: see spec.md and plan.md

### U28 (T073) — 1h [standard]
- [ ] T073 [US2] Check SC-002, SC-003 and SC-005 by the commands of `plan.md`, and repair what they find.
  - Acceptance: see spec.md and plan.md

### U29 (T074) — 1h [standard]
- [ ] T074 [US2] Terminology audit (spec FR-019) of the research text of this feature that no writing run delivered: a fresh subagent primed with `.agents/references/mathematical-auditor-priming.md` reads it complete; its findings are corrected. Each writing run and each receiving-repository run has its own single audit of its complete deliverable before its push.
  - Acceptance: see spec.md and plan.md

### U30 (T080) — 1h [standard]
- [ ] T080 [US3] After the contribution review passes: `gh repo unarchive dzackgarza/lattice-research`; close #6–#11 with the comments of spec Story 3 scenario 2; set the description; `gh repo archive dzackgarza/lattice-research`; comment on research#924; remove the local checkout and the `~/gitclones/lattice-research` link; check SC-004.
  - Acceptance: see spec.md and plan.md
