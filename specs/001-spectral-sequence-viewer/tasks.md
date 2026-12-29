<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Tasks for the interactive spectral sequence viewer

- **Feature:** `001-spectral-sequence-viewer`
- **Workflow:** `owner-sdd`

## Milestone v1.0: Tasks for the interactive spectral sequence viewer
- **Deliverable:** Tasks for the interactive spectral sequence viewer
- **Inspect:** `see plan.md`
- **Acceptance:** `just test`
- **Budget:** 46h

### U01 (T001) — 1h [standard]
- [x] T001 Configure Bun, TypeScript, Vite library mode, Ajv, MathJax and Playwright Chromium in `package.json`, `bun.lock`, `tsconfig.json`, `vite.config.ts` and `playwright.config.ts`. Provide the build and browser-test commands in the quickstart, static file serving and a React/Vite example host.
  - Acceptance: see spec.md and plan.md

### U02 (T002) — 1h [standard]
- [x] T002 [P] Publish the author schema in `schema/sequence.schema.json`. Encode “Required `convention` (cohomological or homological), `firstPage`, `extent`, and nonempty ordered `pages`.” Encode the required and optional fields, enums, defaults and integer constraints in every row of the model table, including term labels, formulas, both rectangles and stable-from declarations.
  - Acceptance: see spec.md and plan.md

### U03 (T003) — 1h [standard]
- [x] T003 [P] Author `examples/sequence.json` for all hosts with pages 0–3, asserted count 4, initial page 2, degeneration at 3, a nonzero second differential (0,1) → (2,0), a term stable from 2 at (0,0), and an unmarked repeated label. Include the inspected (2,1) and its incoming and outgoing maps with formulas. Choose consistent statuses, a viewport clipping its incoming source, known zeros, and unknown cells.
  - Acceptance: see spec.md and plan.md

### U04 (T004) — 1h [standard]
- [x] T004 Implement schema and semantic validation in `src/sequence.ts`. Enforce “Optional `pageCount` equals the array length. Page indices increase by one from firstPage.” Derive omitted count, require a supplied initial page, and allow degeneration beyond the last page. Enforce “Inclusive nonnegative integer `pMin,pMax,qMin,qMax`, each minimum at most its maximum”, unique coordinates per record list, and unique stability coordinates. Require term and map sources within the data extent. Return page and field or coordinate on error.
  - Acceptance: see spec.md and plan.md

### U05 (T005) — 1h [standard]
- [x] T005 Implement coordinate lookup and both grading displacements in `src/differentials.ts` and use them in `src/sequence.ts` to validate nonzero assertions before accepting input. “Outside the extent a first-quadrant cell is unknown. Outside the quadrant it is zero.” Apply the unlisted policy only inside the extent. Reject nonzero maps incident to known zeros or to permanent terms from their stable page, or on or after global degeneration. A missing or undetermined map retains undetermined status unless forced zero.
  - Acceptance: see spec.md and plan.md

### U06 (T006) — 1h [standard]
- [x] T006 [P] [US1] Write `tests/publish.spec.ts` for the three hosts, property assignment before and after connection, independent page changes, and preservation of a valid figure after an invalid replacement. Exercise count mismatch, missing pages, duplicates, negative indices and contradictory maps through the public setter and check the reported location.
  - Acceptance: see spec.md and plan.md

### U07 (T007) — 1h [standard]
- [x] T007 [P] [US1] Create static and late-insertion embeds in `examples/static/index.html` and the React ref embed in `examples/react/main.tsx` with its Vite entry `examples/react/index.html`. Load the same fixture and distributed entry point in each.
  - Acceptance: see spec.md and plan.md

### U08 (T008) — 1h [standard]
- [x] T008 [US1] Register the element and its atomic sequence setter in `src/index.ts` and implement the first usable view in `src/viewer.ts`. Show the configured initial page, labelled direct selection and its actual cells. Give each instance its own state. Use the inclusive viewport with p rightwards and q upwards.
  - Acceptance: see spec.md and plan.md

### U09 (T009) — 1h [standard]
- [x] T009 [US1] Wire distribution in `vite.config.ts` to ship `dist/spectral-sequence-viewer.js`, its schema and referenced assets. Open the static example using only shipped assets and the fixture. Run T006 through all hosts.
  - Acceptance: see spec.md and plan.md

### U10 (T010) — 1h [standard]
- [x] T010 [P] [US2] Write `tests/pages.spec.ts` for previous, next and direct selection, boundary disabling, matching page labels and formulas, retained coordinate, and synchronized inspector. Test absent, displayed and out-of-range degeneration, including four selectable pages with degeneration at 2.
  - Acceptance: see spec.md and plan.md

### U11 (T011) — 1h [standard]
- [x] T011 [P] [US2] Implement scoped MathJax conversion in `src/math.ts`. Package required fonts and assets, treat author strings as text or TeX, and discard stale results after rapid navigation. Verify rendered math on initial load and after navigation without a host MathJax global.
  - Acceptance: see spec.md and plan.md

### U12 (T012) — 1h [standard]
- [x] T012 [US2] Complete keyboard page controls, axis labels, title, page formula, term labels and coordinate inspection in `src/viewer.ts`. Refresh from one selected-page state. Identify the first infinity page only when supplied, preserve the selected cell and filter, and disable navigation beyond either end. Run T010.
  - Acceptance: see spec.md and plan.md

### U13 (T013) — 1h [standard]
- [x] T013 [P] [US3] Write `tests/differentials.spec.ts` for both conventions, clipped endpoints, four filters, selection highlighting, forced zeros, and unchanged inspector information when filters change. Exercise all three zero glyphs and keyboard inspection of a blank zero beside an unknown cell.
  - Acceptance: see spec.md and plan.md

### U14 (T014) — 1h [standard]
- [x] T014 [P] [US3] Render SVG arrows and focusable cells from one coordinate layout in `src/diagram.ts`. Draw both-visible admissible arrows in All mode, exclude known zeros in Potentially nonzero, retain only asserted nonzeros in Known nonzero, and draw none in None. Highlight visible incident arrows and render unknown cells distinctly for every zero style.
  - Acceptance: see spec.md and plan.md

### U15 (T015) — 1h [standard]
- [x] T015 [US3] Connect the diagram, keyboard grid movement, labelled filter and inspector in `src/viewer.ts`. Show both incident maps with endpoints, formulas, status and offscreen indications regardless of filtering. Run T013 and confirm page changes preserve filter and coordinate.
  - Acceptance: see spec.md and plan.md

### U16 (T016) — 1h [standard]
- [x] T016 [P] [US4] Write `tests/stability.spec.ts` for the acceptance example, including stability text and color, absence of an early or inferred mark, and vanishing incident maps after the declared stable page begins.
  - Acceptance: see spec.md and plan.md

### U17 (T017) — 1h [standard]
- [x] T017 [P] [US4] Display local stability with text and color in `src/diagram.ts` and its first page in the inspector in `src/viewer.ts`. Preserve local provenance when global degeneration also applies. Run T016 after both tasks land.
  - Acceptance: see spec.md and plan.md

### U18 (T018) — 1h [standard]
- [x] T018 Document the public schema, asset-copy instructions, static, dynamic and React embeddings in `README.md`. Ship the final `dist/spectral-sequence-viewer.js` with its required assets and verify the full quickstart from the frozen lockfile against that distribution.
  - Acceptance: see spec.md and plan.md

### U19 (T019) — 1h [standard]
- [x] T019 Support signed bidegrees in the schema, records, extents, viewport, and endpoint lookup. Make first-quadrant vanishing a support declaration. Exercise the negative-column example and its unknown neighbour through the public viewer.
  - Acceptance: see spec.md and plan.md

### U20 (T020) — 1h [standard]
- [x] T020 Separate the display projection from the native grading in chart placement, axes, clipping, keyboard navigation, and selection. Check the same indexed component in the native and total-degree views under both conventions.
  - Acceptance: see spec.md and plan.md

### U21 (T021) — 1h [standard]
- [x] T021 Represent multiple generator images per component in the schema and inspector. Exercise the rank-two source in the specification through the built widget and verify both assignments remain attached to one arrow.
  - Acceptance: see spec.md and plan.md

### U22 (T022) — 1h [standard]
- [x] T022 Make a displayed differential selectable with pointer and keyboard in `src/diagram.ts` and `src/viewer.ts`. Selecting the arrow from display coordinates (1,−2) to (2,0) must identify the native component from (−2,3) to (0,2). Exercise the arrow itself in `tests/grading.spec.ts` per the regraded-sequence acceptance scenario and FR-07 (missing)
  - Acceptance: see spec.md and plan.md

### U23 (T023) — 1h [standard]
- [x] T023 Distinguish clipped endpoints in the inspector with a non-prose cue independent of mathematical status. Determine visibility in projected coordinates. Exercise the same known nonzero endpoint inside and outside the viewport while preserving its formula, status, and inspectability under all filters per FR-05 and T015 (partial)
  - Acceptance: see spec.md and plan.md

### U24 (T024) — 1h [standard]
- [x] T024 Preserve a distinct author-supplied component formula alongside its generator assignments. In the inspector, exercise a component with a named formula and two generator images; verify the name and both actions remain visible without duplicating the assignments per the differential-inspection acceptance scenario and FR-06 (partial)
  - Acceptance: see spec.md and plan.md

### U25 (T025) — 1h [standard]
- [x] T025 Typeset mathematical labels that still use plain text, including grid zero numerals, the stability page number, and the selectable page expressions. Exercise the open selector, navigation, zero-style changes, and keyboard access with the shipped MathJax renderer per FR-06, T011 and T012 (partial)
  - Acceptance: see spec.md and plan.md

### U26 (T026) — 1h [standard]
- [x] T026 Extend the public browser scenarios to reject a negative page index while retaining the previous figure, and to verify the selected page’s actual formula, cell data, and inspector indices after navigation. Retain the separate signed-bidegree acceptance case per FR-08, T006 and T010 (partial)
  - Acceptance: see spec.md and plan.md

### U27 (T027) — 1h [standard]
- [x] T027 Select individual classes sharing a bidegree; attach component assignments to named classes and represent individual permanence.
  - Acceptance: see spec.md and plan.md

### U28 (T028) — 1h [standard]
- [x] T028 Follow an authored representative to a surviving or quotient class on the next page.
  - Acceptance: see spec.md and plan.md

### U29 (T029) — 1h [standard]
- [x] T029 Draw and inspect authored multiplication relations and limiting-page extensions independently of differential filters.
  - Acceptance: see spec.md and plan.md

### U30 (T030) — 1h [standard]
- [x] T030 Clip asserted differentials crossing the viewport, including those with both endpoints outside.
  - Acceptance: see spec.md and plan.md

### U31 (T031) — 1h [standard]
- [x] T031 Filter and style a named generator's zero image correctly in a nonzero differential per FR-05 and T027 (contradicts).
  - Acceptance: see spec.md and plan.md

### U32 (T032) — 1h [standard]
- [x] T032 Identify the page and field or coordinate in class and relation validation errors per FR-08 (partial).
  - Acceptance: see spec.md and plan.md

### U33 (T033) — 1h [standard]
- [x] T033 Preserve keyboard movement between grid cells containing named classes per FR-07 and the browser interface contract (partial).
  - Acceptance: see spec.md and plan.md

### U34 (T034) — 1h [standard]
- [x] T034 Reject an explicitly zero or forced-zero component that sends a generator to the named nonzero target class itself. Exercise the contradiction through the public setter, report the page and assignment, and retain the previously displayed figure per FR-08 and T005 (contradicts).
  - Acceptance: see spec.md and plan.md

### U35 (T035) — 1h [standard]
- [x] T035 Preserve a nonzero component in the arrow filters when a named assignment has zero image and an assignment without class IDs has nonzero image. Exercise mixed named and unnamed assignments through the built widget, retaining both inspector rows per FR-05, T021 and T031 (partial).
  - Acceptance: see spec.md and plan.md

### U36 (T036) — 1h [standard]
- [x] T036 Use authored class endpoints when highlighting incident differentials. Selecting a permanent class must distinguish its own incident arrows from those of another class in the same term; selecting one named arrow must identify that edge per T022 and T027 (partial).
  - Acceptance: see spec.md and plan.md

### U37 (T037) — 1h [standard]
- [x] T037 Display the local stability mark of a term containing named classes from its declared page onward. Preserve the distinction between stability of the term and permanence declared for an individual class per FR-07 and T017 (partial).
  - Acceptance: see spec.md and plan.md

### U38 (T038) — 1h [standard]
- [x] T038 Make distinct authored relations of the same kind between the same classes individually inspectable by pointer and keyboard. Exercise two multiplication formulas with the same endpoints and verify each selection shows its own formula per T029 (partial).
  - Acceptance: see spec.md and plan.md

### U39 (T039) — 1h [standard]
- [x] T039 Reject incompatible known zero and nonzero statuses for the same stable term on supplied pages at or after its declared stability or global degeneration. Preserve unknown statuses as missing knowledge. Verify a contradictory replacement reports the page and bidegree and retains the previous figure per FR-07, FR-08 and T017 (contradicts).
  - Acceptance: see spec.md and plan.md

### U40 (T040) — 1h [standard]
- [x] T040 Handle derived coordinates outside the exact integer range before rendering. Verify that projecting a one-cell extent with p = 9007199254740991 and q = 1 terminates with an exact chart or a located validation error; check native endpoint and inverse projection arithmetic at the same boundary per FR-03, FR-04, FR-08 and T020 (partial).
  - Acceptance: see spec.md and plan.md

### U41 (T041) — 1h [standard]
- [x] T041 Preserve an authored term label when the term also has a module and named classes. Through the published widget, verify that the reader can inspect the distinct term label, module and selected class as typeset mathematics per FR-06, T012 and T027 (partial).
  - Acceptance: see spec.md and plan.md

### U42 (T042) — 1h [standard]
- [x] T042 Preserve individual permanence along explicit predecessor links. Through the public setter, reject a named nonzero generator image on a later page when its representative descends from a declared permanent class. Identify the offending page and assignment, retain the previous figure, and verify that a different class in the same term can still support a nonzero differential per FR-08, T027 and T028 (contradicts).
  - Acceptance: see spec.md and plan.md

### U43 (T043) — 1h [standard]
- [x] T043 Fit the initial view to mathematical content, preserve explicit crops, and draw equal-scale lattice boxes in a responsive square frame.
  - Acceptance: see spec.md and plan.md

### U44 (T044) — 1h [standard]
- [x] T044 Pan and zoom with mouse and touch, snap to integral bounds, and provide keyboard navigation and reset.
  - Acceptance: see spec.md and plan.md

### U45 (T045) — 1h [standard]
- [x] T045 Verify real wheel, drag, touch, responsive geometry, reset, and inspection through the distributed widget.
  - Acceptance: see spec.md and plan.md

### U46 (T046) — 1h [standard]
- [x] T046 Show the integral span and isomorphism type of each displayed nonzero term in both Serre figures. Identify the choice of generator, its transgression, the dual homology generators, and the representatives of the quotient classes.
  - Acceptance: see spec.md and plan.md
