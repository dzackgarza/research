<!-- GENERATED FROM plan.json — DO NOT EDIT -->

# Book Literature Links

- **Feature:** `929-book-literature-links`
- **Workflow:** `owner-sdd`

## Milestone v1.0: Book Literature Links
- **Deliverable:** Book Literature Links
- **Inspect:** `see plan.md`
- **Acceptance:** `just test`
- **Budget:** 1h

### U01 (T001) — 1h [standard]
Paths: specs/929-book-literature-links/**, scripts/docs_dependency_graph.py, scripts/docs_literature_links.py, scripts/docs_literature_sources.py, scripts/docs_literature_citations.py, writing/.assets/dependency-graph.sh, writing/dependency-graph.md, writing/.assets/literature-sources/**, tests/docs/**
- [ ] T001 Export the entire book registry and complete directed graph with source-resolved versions, distinguish scoped citations and retained findings; integrate exact links and upstream-validated JSONL in the normal render. Verify complete reconciliation, deterministic regeneration, existing graph output and every resolved citation occurrence against its inline destination and exported passage and version, full unlocated findings and existing correspondence inventory, and specific rendered source navigation as specified.
  - Acceptance: see spec.md and plan.md
