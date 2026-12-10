# Bug: DEV-18 / AGENTS.md citation rule — `Har77` cited 49 times but defined nowhere

## Violated statement

AGENTS.md (docs prose policy): "Do not write a definition or insert a citation from memory. Before writing or editing any definition, open and read an actual source — the theory docs, the book's existing defining occurrence, the cited reference, or the upstream text... Verify the source exists and the citation key resolves before committing. An unverified definition or citation is worse than a TODO placeholder."

CONTRIBUTING.md `DEV-18`: "A nontrivial hand-coded criterion or local algorithm cites the `lean-categories` definition or theorem, with its hypotheses, that it implements; a test's expected value cites an independent source or proof."

## Evidence (independently verified against the repository)

**`Har77` appears in no `.bib` file** — grep across all `.bib` files under `writing/` returns zero matches.

**Citations to `Har77` in `writing/dissertation/sections/3-part-main-theorem/6-chapter/700-zmt-isomorphism.md`:**
- Line 19: `The theorem in its classical form assumes quasi-finiteness of $f$ rather than finiteness and concludes only that $f$ is an isomorphism onto an open subset [@Har77, §V.5]; properness of $f$ upgrades that to an isomorphism`

**Citations to `Har77` in `writing/preliminary-notions.md`:**
- Line 8: `[ @Har77, Chapter I, Ex. 3.10]` — definition of locally closed subset
- Line 12: `[ @Har77, Chapter I, §1]` — definition of irreducible subset
- Line 20: `[ @Har77, ...]` — closed immersion definition
- And 46 more uses across the file

**Total `Har77` citations across `writing/`:** 49 (verified by grep across all `.md` files)

**Other key locations:**
- `.book/preliminary-notions.md` — lines 8, 12, 20, 24, and more (definitions of closed, irreducible, closed immersion, scheme, projective variety, projective space, degree)
- `writing/dissertation/sections/1-part-combinatorial/...` — multiple uses

`Har77` (Hartshorne, *Algebraic Geometry*) is cited for foundational definitions (locally closed subsets, irreducible subsets, closed immersions, schemes, projective varieties) and for Zariski's Main Theorem (§V.5). Without `Har77` in the bibliography, none of these definitions or theorems can be traced to a source.

## Policy search

Rules searched: DEV-18, AGENTS.md citation rule.

Why none applies in favor of the current code: DEV-18 requires expected values to cite an independent source or proof. AGENTS.md requires citation keys to resolve before committing. `Har77` resolves to nothing — it is not in any `.bib` file and not defined as a `## Har77` section header in any `annotated-bibliography.md`. The mathematical definitions and theorems it supports have no traceable source.

## Required fix

Add `Har77` to a `.bib` file or as a `## Har77` section header in an `annotated-bibliography.md` with full bibliographic details (Hartshorne, *Algebraic Geometry*, Springer GTM 52, 1977), or replace all `Har77` citations with resolvable keys, or withdraw the unsourced claims.

Priority: high — `Har77` (49 uses) is one of the most-cited sources in the tree and supports foundational algebraic geometry definitions throughout `preliminary-notions.md` and Zariski's Main Theorem in `700-zmt-isomorphism.md`.

## Related

- `.issues/DEV-18-232-undefined-citation-keys.md` — the broader scan that found `Har77` among 232 undefined keys (49 uses, ranked #3)
