# Bug: DEV-18 — thm:unpolarized-cusps asserts plane transitivity citing sources that do not carry the plane half

## Violated statement

CONTRIBUTING.md `DEV-18`: "A nontrivial hand-coded criterion or local algorithm cites the `lean-categories` definition or theorem, with its hypotheses, that it implements; a test's expected value cites an independent source or proof."

`thm:unpolarized-cusps` at `baily-borel-boundary-and-integral-cusp-problems.md:26-36` asserts:

> The quotient $O^+(T_{\Co})\backslash\bD_{\Co}$ has one orbit of primitive isotropic lines and one orbit of primitive isotropic planes.

The proof (lines 38-42) cites `@lem:I29-plus-line-transitivity` for lines and `@thm:plane-transitivity-tco` for planes. But GAPS.md lines 1205-1214 records that the underlying citations for the plane transitivity claim — [@Wal62; @DK13] — were checked and neither carries the plane half:

- Dolgachev--Kondo [@DK13] (arXiv:1201.6093): "the words 'isotropic', 'transitivity' and 'orbit' do not occur anywhere in the text — zero occurrences, not few — so it contains no orbit statement at all."
- Wall [@Wal62]: "a classification of vectors by norm, divisor, index and type under r - |s| >= 4, which is the line half and says nothing about subspaces."

GAPS.md line 1224: "Neither cited theorem reaches $\latI_{1,8}(2)$: its r-|s| is 9-7 = 2, below the 4 both Wall and James require."

The expected value (one plane orbit) is cited to sources that do not establish it. The citation is not independent evidence for the claim.

## Evidence (file:line)

- `writing/coble/heegner-report/coble-heegner-research-report/baily-borel-boundary-and-integral-cusp-problems.md:26-36` — `#thm:unpolarized-cusps` and its proof block
  - Line 27: asserts one orbit of primitive isotropic planes
  - Line 40-41: proof cites `@thm:plane-transitivity-tco` for planes
- `writing/dissertation/GAPS.md:1205-1214` — records that [@Wal62; @DK13] do not carry the plane half
- `writing/dissertation/GAPS.md:1224-1225` — "Neither cited theorem reaches $\latI_{1,8}(2)$"

## Policy search

Rules searched: DEV-18, DEV-41.
Why none applies in favor of the current code: DEV-18 requires that an expected value cite an independent source or proof. The plane-transitivity claim cites [@Wal62; @DK13], but neither source establishes plane transitivity — DK13 has zero occurrences of orbit/transitivity/isotropic, and Wall classifies vectors, not subspaces. The citation is not independent evidence.

## Required fix

The theorem statement must either:
1. Be withdrawn pending a source that actually establishes plane transitivity for $O^+(T_{\Co})$; or
2. Be restated to cite only what the sources support (line transitivity, not plane transitivity); or
3. Be proved independently with a self-contained argument whose hypotheses are stated.

This is a mathematical soundness defect: a claimed orbit count with no supporting source. Downstream consumers (@thm:unpolarized-cusps is cited at 16+ sites across the coble and dissertation trees) inherit this unsupported claim.

## Related

- 16+ downstream citation sites of @thm:unpolarized-cusps across writing/coble/ and writing/dissertation/
- GAPS.md lines 1399-1411 — downstream citations of thm:unpolarized-cusps assert vector transitivity that "stays false in (1,8)"
