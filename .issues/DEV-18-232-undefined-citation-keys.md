# Bug: DEV-18 / AGENTS.md citation rule — 232 citation keys used but never defined

## Violated statement

AGENTS.md (docs prose policy): "Do not write a definition or insert a citation from memory. Before writing or editing any definition, open and read an actual source — the theory docs, the book's existing defining occurrence, the cited reference, or the upstream text... Verify the source exists and the citation key resolves before committing. An unverified definition or citation is worse than a TODO placeholder."

CONTRIBUTING.md `DEV-18`: "A nontrivial hand-coded criterion or local algorithm cites the `lean-categories` definition or theorem, with its hypotheses, that it implements; a test's expected value cites an independent source or proof."

## Evidence (independently verified against the repository)

Scanned all `.md` files under `writing/` for `@Key` citation usage and all `.bib` files plus `## Key` section headers in `annotated-bibliography.md` files for definitions. 232 citation keys are used but defined nowhere.

Top 30 most-used undefined keys:

| Key | Uses | Sample locations |
|-----|------|------------------|
| `Kon21` | 153 | `coble/coble-moduli/coble-surfaces-with-finite-automorphism-group.md:13,24,31` |
| `Huy16` | 75 | `.book/preliminary-notions.md:70`, `coble/coble-moduli/coble-surface-structure-and-classification.md:121` |
| `Har77` | 49 | `.book/preliminary-notions.md:8,12,20,24` |
| `Bou08` | 49 | `coble/compactifications/coxeter-systems-and-classification.md:66,142,144` |
| `Hum90` | 48 | `coble/compactifications/coxeter-systems-and-classification.md:66,155,173` |
| `Wei94` | 45 | `category-theory/algebraic-structures/Chain-Complexes.md:24,29,51` |
| `MH73` | 44 | `category-theory/forms-quadratic/Bilinear-and-Quadratic-Forms.md:411,432,443` |
| `Mac98` | 42 | `category-theory/constructions/Limits-and-Colimits.md:26,66,78` |
| `CLS11` | 41 | `.book/toric-geometry.md:17,20,24` |
| `Huy05` | 38 | `calculus-on-schemes/complex-schemes.md:110,121,141` |

`Har77` is cited 49 times including in `preliminary-notions.md` (definitions of closed, irreducible, closed immersion, scheme, projective variety, projective space, degree) but `Har77` appears in no `.bib` file and no `## Har77` section header in any `annotated-bibliography.md`. GAPS.md line 1593 independently confirms: "Har77 and Mum70 were the citations before, and neither carries the theorem in this bibliography."

`Kon21` is cited 153 times — the most-used citation in the tree — but defined nowhere. It appears to refer to Konyagin's work on lattice theory, but no source is recorded.

## Policy search

Rules searched: DEV-18, AGENTS.md citation rule.
Why none applies in favor of the current code: DEV-18 requires that expected values cite an independent source or proof. AGENTS.md requires that citation keys resolve before committing. 232 keys do not resolve — they are not in any `.bib` file and not defined as section headers in any `annotated-bibliography.md`. The claims they support have no traceable source.

## Required fix

Each undefined citation key must either:
1. Be added to a `.bib` file or as a `## Key` section header in an `annotated-bibliography.md` with full bibliographic details; or
2. Be replaced with a defined, resolvable citation key; or
3. Be removed with the unsupported claim withdrawn or restated without an external citation.

Priority should go to the most-used keys: `Kon21` (153 uses), `Huy16` (75), `Har77` (49), `Bou08` (49), `Hum90` (48), `Wei94` (45), `MH73` (44), `Mac98` (42), `CLS11` (41), `Huy05` (38).

## Impact

Every claim backed by an undefined citation key is unsourced — a reader cannot verify it, and the build's `link-citations: true` (`.quarto.yml:243`) will produce broken links. This is not a lint issue; it is a mathematical sourcing defect affecting hundreds of claims across the dissertation, coble, lattice-theory, and category-theory trees.

## Related

- GAPS.md line 1593 — records that Har77 and Mum70 do not carry the cited theorems
- All 232 undefined keys listed in the verification output above
