# Bug: Dangling internal cross-references in writing/ — 3 labels, 5 references, no defining occurrence

## Violated statement

CONTRIBUTING.md (docs workflow, line 1280): "`just docs-check` — the full build CI runs: render, then fail on any citation, cross-ref, or link defect."

AGENTS.md (docs prose policy): requirements the docs must satisfy — definition-before-use, resolvable references — "are audited against the artifact, never self-certified in prose."

## Evidence (verified by grep over all of writing/)

Labels with references but no `#label` defining occurrence anywhere in `writing/`:

| Label | References | Defining occurrence |
|---|---|---|
| `@prob:projective-coverage` | `writing/coble/heegner-report/coble-heegner-research-report/direct-coble-geometry.md:604`, `writing/open-questions.md:51` | none |
| `@prop:enriques-restriction-full-versus-positive` | `writing/coble/heegner-report/coble-heegner-research-report/proof-strategies-and-research-programs.md:241`, `writing/coble/heegner-report/coble-heegner-research-report/the-aegs-framework.md:78` | none |
| `@prop:one-node-saturation` | `writing/coble/heegner-report/coble-heegner-research-report/proof-strategies-and-research-programs.md:127` | none |

All three files are in the book build (`writing/.book/_quarto.yml:213-217` lists the heegner-report pages; `open-questions.md` is listed at line 233). Method: extracted every `#(def|lem|thm|prop|...):label` definition (2,620 labels) and every `@label` reference (1,744 distinct labels) from all `.md` files under `writing/`, normalised trailing `.`/`:` and `@term:def:...` spellings. Exactly these 3 labels (5 references) remain dangling. Bibliography keys were checked separately against the live bibliography in the `dzackgarza/pandoc-config` clone (`bib/references.bib`, 2,229 entries): all heavily used keys (Ste91, Har77, Kon21, …) resolve there.

## Policy search

Rules searched: CONTRIBUTING.md docs-check cross-ref defect; AGENTS.md definition-before-use / resolvable references.
Why none applies in favor of the current code: there is no defining occurrence to resolve to; the references point at statements that do not exist in the volume.

## Required fix

For each label: add the defining block (`::: {.problem #prob:projective-coverage}` etc.) at its intended location, or retarget the references to the existing label that carries the statement, or remove the references with the dependent claim restated.

## Impact

Readers following `@prob:projective-coverage` from `open-questions.md:51` — the coverage question for the projective presentation, owner research#665 — reach no statement. Same for the Enriques restriction convention (`the-aegs-framework.md:78`) and one-node saturation (`proof-strategies-and-research-programs.md:127`).

## Related

- Retracted DEV-18 reports (commit 5dbac78dfa): citation-key claims were false against the live bibliography; this report is the verified residue.
