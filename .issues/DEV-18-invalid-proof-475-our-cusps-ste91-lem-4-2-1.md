# Bug: DEV-18 — Invalid proof derivation in 475-our-cusps.md: Ste91 Lemma 4.2.1 uses thm:orbit-classification-sterk (about Gamma_{En,2}) to conclude discriminant-kernel equivalence

## Violated statement

CONTRIBUTING.md `DEV-18`: "A nontrivial hand-coded criterion or local algorithm cites the `lean-categories` definition or theorem, with its hypotheses, that it implements; a test's expected value cites an independent source or proof."

The proof at `475-our-cusps.md:295-306` derives `v ~_{discriminantkernel} e` (line 304) by applying `thm:orbit-classification-sterk`, then concludes `v ~_{gent} e` (line 305) because "the kernel orbit lies in a single gent-orbit."

GAPS.md lines 1441-1446 records the defect: "That implication is invalid as it stands: a subgroup's orbits refine the ambient group's, so kernel-equivalence does not descend to the twisted group, and thm:orbit-classification-sterk, quoted from Ste91's Cor. 3.3, compares Gamma_{En,2} with nothing."

The derivation cites a theorem about $\Gamma_{En,2}$ to establish a claim about the discriminant kernel, but the theorem does not establish kernel-equivalence. The citation is being used for something it does not prove.

## Evidence (file:line)

- `writing/dissertation/sections/1-part-combinatorial/3-chapter-enriques-k3/475-our-cusps.md:295-306` — the proof block of `#prop:ste91-lem-4-2-1`
  - Line 304: `we have v ~_{discriminantkernel{ten}} e` — established by applying thm:orbit-classification-sterk
  - Line 305: `The kernel orbit therefore lies in a single gent-orbit, as in [@Ste91, Lem. 4.2.1, p. 16].`
- `writing/dissertation/GAPS.md:1441-1446` — records the invalid implication as a defect
- `writing/dissertation/GAPS.md:1448-1451` — "the paper is not retained here (no copy of Ste91 under .scratch/refs), so this is a scoped gap rather than a refutation"

## Policy search

Rules searched: DEV-18, DEV-41, DEV-47.
Why none applies in favor of the current code: DEV-18 requires that a nontrivial mathematical derivation cite the formalized theorem with its hypotheses. The proof cites `thm:orbit-classification-sterk` (about $\Gamma_{En,2}$) to conclude discriminant-kernel equivalence, but the theorem does not establish kernel-equivalence. DEV-41/DEV-47 concern test expectations and oracles; the same defect appears at the proof level: the expected value (kernel equivalence) is not independently sourced — it is derived from a citation that doesn't support it.

## Required fix

The proof must either:
1. Cite a theorem that actually establishes discriminant-kernel equivalence of primitive isotropic vectors of divisibility 1, with stated hypotheses; or
2. Restate the claim in terms of $\Gamma_{En,2}$-orbits (which is what thm:orbit-classification-sterk actually addresses), not kernel orbits; or
3. Withdraw the claim pending Ste91's Lemma 4.2.1 as printed (naming its group), which is not retained in this repository.

This is a mathematical soundness defect in a dissertation proof block, not a lint issue. The proof as written cannot be trusted until the derivation is corrected or the claim is withdrawn.

## Related

- GAPS.md work unit #724 (Sterk premise, open)
- DEV-38/DEV-40 findings in tests/constructions/ (separate bugs)
