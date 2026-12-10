# Bug: DEV-18 — Unsourced mathematical claim: Sterk's Lemma 4.2.1 group unverified (475-our-cusps.md:305, GAPS.md:1507)

## Violated statement

CONTRIBUTING.md `DEV-18`: "A nontrivial hand-coded criterion or local algorithm cites the `lean-categories` definition or theorem, with its hypotheses, that it implements; a test's expected value cites an independent source or proof."

AGENTS.md: "Do not write a definition or insert a citation from memory. Before writing or editing any definition, open and read an actual source... Verify the source exists and the citation key resolves before committing."

`475-our-cusps.md:305` states: "The kernel orbit therefore lies in a single gent-orbit, as in [@Ste91, Lem. 4.2.1, p. 16]." This cites Sterk's Lemma 4.2.1 as establishing the orbit claim for the group $\Gamma_{En,2}$ (gent), but GAPS.md line 1507 records: "The group Sterk's own statement uses is unverified here, and the manuscript keeps his group as the stated one instead of substituting another: no other group is proposed, and the citation is marked as a quotation."

GAPS.md lines 1493-1511 confirm the paper is not retained: "The primary text is not reachable from this VM: eudml.org/doc/174253 answers 403, and the Radboud repository's copy of Sterk's 1988 thesis answers 403 to a scripted fetch. Both refuse automated access and were not worked around."

The claim rests on a citation to a paper that is not available in this repository, and the group the lemma uses is not verified. The expected value (one gent-orbit) is not independently sourced.

## Evidence (file:line)

- `writing/dissertation/sections/1-part-combinatorial/3-chapter-enriques-k3/475-our-cusps.md:305` — "The kernel orbit therefore lies in a single gent-orbit, as in [@Ste91, Lem. 4.2.1, p. 16]."
- `writing/dissertation/GAPS.md:1493-1501` — Sterk's paper not reachable: eudml.org/doc/174253 answers 403, Radboud repository answers 403
- `writing/dissertation/GAPS.md:1507-1508` — "The group Sterk's own statement uses is unverified here, and the manuscript keeps his group as the stated one instead of substituting another: no other group is proposed, and the citation is marked as a quotation."
- `writing/dissertation/GAPS.md:1509-1511` — "Two things a later reader can do that this audit could not: read Lemma 4.2.1 and Cor. 3.3 in the paper, and check the item numbering -- the book cites 'Lem. 4.2.1' while the secondary source cites Propositions 4.2.3 and 4.5"

## Policy search

Rules searched: DEV-18, AGENTS.md citation rule.
Why none applies in favor of the current code: DEV-18 requires that an expected value cite an independent source or proof. The citation to Ste91's Lemma 4.2.1 cannot be verified — the paper is not retained in this repository, and no copy exists under .scratch/refs. The group the lemma uses is unverified. The citation is not independently sourced evidence.

## Required fix

The claim must either:
1. Be withdrawn pending verification against Ste91's printed Lemma 4.2.1 (naming its group); or
2. Be restated to say what is actually established (the kernel-orbit statement is derived explicitly, per GAPS.md line 1446: "the proof now derives the kernel statement explicitly and says that the stated form is quoted from the source"); or
3. Be marked as an open obligation (work unit #724 per GAPS.md line 4) pending access to the source.

This is a mathematical soundness defect: a claimed orbit result resting on an unverifiable citation to an unavailable paper.

## Related

- GAPS.md work unit #724 (Sterk premise, open)
- `.issues/DEV-18-invalid-proof-475-our-cusps-ste91-lem-4-2-1.md` — the related invalid derivation in the same proof block
