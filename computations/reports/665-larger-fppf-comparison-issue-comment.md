# Intended comment for research#665 (the issue connector is read-only; the orchestrator posts it)

## `research-665-larger-fppf-comparison`: accepted on main `9bce6ee018`

The larger arbitrary-base comparison is now proved on the actual one-node invariant $(4,4)$ locus.

- `thm:larger-fppf-comparison` constructs the canonical presentation over every locally Noetherian complex base, including nonreduced bases and arbitrary parameter base changes, and proves compatibility with every underlying arrow.
- The complete framed enhancement scheme is finite unramified. Its normalized equalizers classify all enhancements and descent gives every centralizer and arrow-lift condition; framed fibres remain distinct from enhanced automorphism groups.
- The essential image is exactly the actual one-node locus. The canonical presenting enhancement is a clopen component, not an atlas of all tuples. Nonpresented enhancements remain and the full enhancement scheme need not be flat or connected. The literal definition allows $j=\iota$, so the $\tau$-summand is included.

Two independent reviews first rejected the converse's citation scope for arbitrary nonpresented $j$ and for the literal $j=\iota$ case; the initial MET report was also rejected for missing that defect. The direct `lem:literal-tuple-underlying-presentation` repair uses the allowed $E$-only contraction to force base-point freeness and a smooth quadric, then its standard $(4,4)$ double cover. The corrected non-author review accepts the repair; original items (1), (2) and (4) also remain MET independently. The claims ledger accepts #27.

Full acceptance record: `computations/reports/665-larger-fppf-comparison-acceptance-item-by-item.txt`. Exact atlas and deformation computations exited 0. `docs_check --source` has zero new findings against baseline, and all four touched pages render successfully. Research#665 remains open for excluded-wall models, off-locus enhancement theory and further forgetful comparisons, which are outside this delivered unit.
