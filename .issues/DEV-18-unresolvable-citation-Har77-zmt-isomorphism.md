# Bug: DEV-18 — Unresolvable citation: 700-zmt-isomorphism.md:19 cites [@Har77, §V.5] but Har77 does not carry Zariski's Main Theorem

## Violated statement

CONTRIBUTING.md `DEV-18`: "A nontrivial hand-coded criterion or local algorithm cites the `lean-categories` definition or theorem, with its hypotheses, that it implements; a test's expected value cites an independent source or proof."

AGENTS.md: "Do not write a definition or insert a citation from memory. Before writing or editing any definition, open and read an actual source... Verify the source exists and the citation key resolves before committing. An unverified definition or citation is worse than a TODO placeholder."

`700-zmt-isomorphism.md:19` cites `[@Har77, §V.5]` for Zariski's Main Theorem in its classical (quasi-finite) form. GAPS.md line 1593 records: "Har77 and Mum70 were the citations before, and neither carries the theorem in this bibliography, the Mum70 entry being Varieties defined by quadratic equations."

The citation key `Har77` does not resolve to a source containing Zariski's Main Theorem. The citation is unverified and does not provide independent evidence for the claim.

## Evidence (file:line)

- `writing/dissertation/sections/3-part-main-theorem/6-chapter/700-zmt-isomorphism.md:19` — "The theorem in its classical form assumes quasi-finiteness of f rather than finiteness and concludes only that f is an isomorphism onto an open subset [@Har77, §V.5]"
- `writing/dissertation/GAPS.md:1593` — "Har77 and Mum70 were the citations before, and neither carries the theorem in this bibliography, the Mum70 entry being Varieties defined by quadratic equations"
- `writing/dissertation/sections/3-part-main-theorem/6-chapter/700-zmt-isomorphism.md:37` — downstream consumption: "The three items verify the hypotheses of @thm:zariski-main-theorem"

## Policy search

Rules searched: DEV-18, AGENTS.md citation rule.
Why none applies in favor of the current code: DEV-18 requires that an expected value cite an independent source or proof. The citation [@Har77, §V.5] does not resolve to a source containing Zariski's Main Theorem — the bibliography entry does not carry the theorem. The citation is unverified.

## Required fix

The citation must either:
1. Be replaced with a verifiable source that actually contains Zariski's Main Theorem in the cited form (e.g., [@AET23, Lem. 3.18] which is already cited at `600-finite-coarsening.md:56` for the finite form); or
2. Be removed and the theorem stated without an external citation, with the proof given inline (as the file already does at lines 15-16 for the finite case).

The finite-form proof at lines 15-16 is self-contained and does not depend on Har77. Only the classical quasi-finite form citation is affected.

## Related

- `writing/dissertation/sections/3-part-main-theorem/6-chapter/600-finite-coarsening.md:56` — already cites [@AET23, Lem. 3.18] for the finite form of Zariski's Main Theorem
- GAPS.md line 1593 — records that Har77 and Mum70 do not carry the cited theorems
