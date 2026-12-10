# Bug: DEV-18 / AGENTS.md citation rule — `Ste91` cited 20+ times but defined nowhere

## Violated statement

AGENTS.md (docs prose policy): "Do not write a definition or insert a citation from memory. Before writing or editing any definition, open and read an actual source — the theory docs, the book's existing defining occurrence, the cited reference, or the upstream text... Verify the source exists and the citation key resolves before committing. An unverified definition or citation is worse than a TODO placeholder."

CONTRIBUTING.md `DEV-18`: "A nontrivial hand-coded criterion or local algorithm cites the `lean-categories` definition or theorem, with its hypotheses, that it implements; a test's expected value cites an independent source or proof."

## Evidence (independently verified against the repository)

**`Ste91` appears in no `.bib` file** — grep across all `.bib` files under `writing/` returns zero matches.

**Citations to `Ste91` in `writing/dissertation/sections/1-part-combinatorial/3-chapter-enriques-k3/475-our-cusps.md`:**
- Line 261: `due to @Ste91`
- Line 268: `[@Ste91, Cor. 3.3, p. 11]`
- Line 281: `Sterk [@Ste91, Cor. 3.3, p. 11]`
- Line 290: `title="[@Ste91, Lem. 4.2.1]"`
- Line 305: `[@Ste91, Prop. 2.7, p. 6]`, `[@Ste91, Lem. 4.2.1, p. 16]`
- Line 316: `[@Ste91, Proposition 2.7]`
- Line 317: `[@Ste91, §4.2]`

**Citations to `Ste91` in `writing/dissertation/cusp-correspondence/cusps-over-sterk-cusps.md`:**
- Line 388: `[@Ste91, Prop. 4.5]`

**Citations to `Ste91` in `writing/research-statement/sections/current-work.md`:**
- Line 78: `[@Ste91]`

**Total `Ste91` citations across `writing/`:** 20+ (verified by grep)

The entire cusp-orbit classification argument in `475-our-cusps.md` rests on `Ste91`:
- `@thm:orbit-classification-sterk` cites `[@Ste91, Cor. 3.3, p. 11]`
- `@prop:ste91-lem-4-2-1` cites `[@Ste91, Lem. 4.2.1]`
- The proof claims `$\gent$ contains the discriminant kernel` via `[@Ste91, Prop. 2.7, p. 6]`
- The divisibility-2 analysis cites `[@Ste91, §4.2.2]`, `[@Ste91, Proposition 2.7]`, `[@Ste91, §4.2]`

Without `Ste91` in the bibliography, none of these claims can be traced to a source. The theorem, the proposition, and the entire orbit classification are unsourced.

## Policy search

Rules searched: DEV-18, AGENTS.md citation rule.

Why none applies in favor of the current code: DEV-18 requires expected values to cite an independent source or proof. AGENTS.md requires citation keys to resolve before committing. `Ste91` resolves to nothing — it is not in any `.bib` file and not defined as a `## Ste91` section header in any `annotated-bibliography.md`. The mathematical claims it supports have no traceable source.

## Required fix

Add `Ste91` to a `.bib` file or as a `## Ste91` section header in an `annotated-bibliography.md` with full bibliographic details (Sterk's 1991 paper on cusps of K3 surfaces), or replace all `Ste91` citations with resolvable keys, or withdraw the unsourced claims.

Priority: high — `Ste91` is the foundational citation for the entire cusp classification in `475-our-cusps.md` and is cited throughout the cusp-correspondence subtree.

## Related

- `.issues/DEV-18-232-undefined-citation-keys.md` — the broader scan that found `Ste91` among 232 undefined keys
- `.issues/DEV-18-vacuous-hypothesis-475-our-cusps.md` — the vacuous-hypothesis proof in the same file
