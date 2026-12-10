# K3 Moduli: Families, Periods, and Canonical Divisors

A continuous mathematical writeup synthesized from *Notes on 12-8-26.pdf* (seven pages) and *Untitled (1).pdf* (thirteen pages, including its cover).
The complete exposition is in `main.md`; seven editable TikZ diagrams are in `figures/`.

## Structure

1. **Families, classifying objects, and Hodge data:** classical and derived family functors, descent, the general Grothendieck construction, Yoneda and universal families, quotient stacks, elliptic uniformization, Picard data, analytification, and arbitrary-weight Hodge flags.

2. **K3 surfaces, periods, and decorations:** the full and primitive lattices, relaxed middle positivity, quadric geometry, general cohomological decorations, marking torsors, Torelli and Kähler chambers, Teichmüller spaces, projectivity, polarization, lattice embeddings, and group actions.

3. **Canonical divisors and compactifications:** the general relative Cartier-divisor and KSBA problems, canonical K3 divisors, reduced rational-curve counts, specialization, recognizability, stable-pair closure, semitoroidal normalization, and the original geometric factorization questions.

Definitions, arguments, and source references appear in the body of the writeup. The classifying-functor organization and the deliberately relaxed `Hodge′` condition of the handwritten sources are retained. Repeated constructions are combined; the original source files are unchanged.

## Compilation

From this directory:

```bash
just compile
```

The recipe writes `k3-moduli-DD-MM-YY.pdf` using the existing `pandoc::compile-pandoc-project` recipe from `~/.pandoc/justfile`. It selects the LaTeX writer and `research_paper.tex` article template, which loads the shared `dzg-unified` package, mathematical macros, theorem environments, bibliography styling, and TikZ vocabulary. The live bibliography is `~/.pandoc/bib/references.bib`.

The recipe also reuses the research book's `stacks-tags` filter directly, so `[@stacks-TAG]` citations resolve to the global Stacks bibliography entry and a linked tag. No template, bibliography, macro package, filter, or compiler implementation is copied into this directory. The shared LaTeX stage includes the calling directory in `TEXINPUTS` so that the diagram inputs resolve from `.build_pandoc/`.

## References and conventions

Theorem numbering for `AE23b` follows arXiv:2101.12186v3; numbering for `AE25` follows arXiv:2505.22557v4. `Huy16` is the K3 textbook, `Sil09` supplies elliptic uniformization, and `Lur18c` supplies the category-of-elements and higher Yoneda references. `BL00` is the published JAMS article; the generating-series convention is taken from its printed pages 371–372.

The writeup distinguishes moduli stacks from coarse period quotients, cohomology markings from Picard lattice embeddings, and the full cup-product form from its primitive polarization. The hyperplane and chamber figures are schematic slices. Deep period, curve-counting, and compactification results are cited as established results; the final broader divisor and factorization questions remain questions.
