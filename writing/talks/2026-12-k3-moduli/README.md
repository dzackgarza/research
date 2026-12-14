# K3 moduli: families, periods, and canonical divisors

A mathematical writeup synthesized from *Notes on 12-8-26.pdf* (seven pages) and *Untitled (1).pdf* (thirteen physical pages, including the cover).
The manuscript is `main.md`; its diagrams and defining displays use TikZ inputs in `figures/`.

## Structure

1. The chosen classifying construction, family functors, Picard data, and universal family.
2. Hodge decompositions and flags, followed by the brief elliptic example.
3. K3 periods, algebraic loci, algebraization, and primitive polarization.
4. The general lattice-decoration problem, marking sheaf, and geometric actions.
5. The canonical-section and factorization questions, followed by the weighted rational-curve divisor.

The questions and unresolved diagram annotations remain in the manuscript. `source-comparison.md` records the manuscript's earlier departures from the notebooks and the source discrepancies addressed in this revision.

## Compilation

From this directory:

```bash
just compile
```

The recipe writes `k3-moduli-DD-MM-YY.pdf` through `pandoc::compile-pandoc-project` in `~/.pandoc/justfile`.
It uses the LaTeX writer and `research_paper.tex` article template, with the shared `dzg-unified` macros, theorem environments, bibliography, and TikZ vocabulary.
The bibliography is the existing Zotero export at `~/.pandoc/bib/references.bib`.
The Stacks tag filter is reused from the research book.
The shared LaTeX stage includes this directory in `TEXINPUTS` so that diagram inputs resolve from `.build_pandoc/`.
