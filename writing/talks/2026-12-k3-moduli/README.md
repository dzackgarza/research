# K3 moduli: families, periods, and canonical divisors

A continuous mathematical writeup synthesized from *Notes on 12-8-26.pdf* (seven pages) and *Untitled (1).pdf* (thirteen pages, including its cover).
The manuscript is `main.md`; seven TikZ inputs are in `figures/`, with additional commutative diagrams inline.

## Structure

1. Families, classifying objects, and Hodge data: the Grothendieck construction and right-fibration Yoneda formula, derived family functors, universal families, quotient stacks, elliptic uniformization, the Picard mapping stack, analytification, and arbitrary-weight Hodge flags.

2. K3 surfaces, periods, and decorations: the full and primitive lattices, relaxed middle positivity, quadric geometry, general cohomological decorations, marking torsors, Torelli and Kähler chambers, Teichmüller spaces, projectivity, polarization, lattice embeddings, and group actions.

3. Canonical divisors and compactifications: the general relative Cartier-divisor and KSBA problems, canonical K3 divisors, reduced rational-curve counts, specialization, recognizability, stable-pair closure, semitoroidal normalization, and the original geometric factorization questions.

The hyperplane and chamber figures are schematic slices.

## Compilation

From this directory:

```bash
just compile
```

The recipe writes `k3-moduli-DD-MM-YY.pdf` using the existing `pandoc::compile-pandoc-project` recipe from `~/.pandoc/justfile`.
It selects the LaTeX writer and `research_paper.tex` article template, which loads the shared `dzg-unified` package, mathematical macros, theorem environments, bibliography styling, and TikZ vocabulary.
The live bibliography is `~/.pandoc/bib/references.bib`.

The recipe also reuses the research book's `stacks-tags` filter directly, so `[@stacks-TAG]` citations resolve to the global Stacks bibliography entry and a linked tag.
No template, bibliography, macro package, filter, or compiler implementation is copied into this directory.
The shared LaTeX stage includes the calling directory in `TEXINPUTS` so that the diagram inputs resolve from `.build_pandoc/`.
