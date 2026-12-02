---
name: annotated-bibliography
description: Use when writing or revising an annotated bibliography for the author's mathematical research.
---

# Annotated bibliography

## Policy index

This page applies the existing shared writing policies; it introduces no new policy IDs.

| Policy IDs | Owner | Application here |
| --- | --- | --- |
| `CITE-1`, `CITE-4`, `CITE-10` | [Citations](https://github.com/dzackgarza/ai/blob/main/opencode/skills/mathematics/writing/policy/references/citations.md) | Bibliographic identity, exact locators and attribution |
| `SOURCE005`, `SOURCE011` | [Source fidelity](https://github.com/dzackgarza/ai/blob/main/opencode/skills/writing/source-fidelity/source-fidelity.md) | Expert readership and coverage of the source's distinct contributions |

## Applying the policies to bibliography entries

**`CITE-1`, `CITE-4`, `SOURCE005`.** Start each entry with the source's citation key and bibliographic citation. Under it, index the mathematical work a reader can find there. Write for the researcher who knows the paper and wants to reopen it at the right place. Apply the same treatment to the researcher's own papers.

**`SOURCE011`.** Read across the source, including constructions in proofs, computations, figures, tables, and appendices. Give distinct contributions separate lines under the same citation, even when the research statement cites the paper for just one of them. Use the paper's order when it makes a long entry easier to navigate.

**`CITE-4`, `CITE-10`.** On each line, name the object, say exactly what the authors do with it, and give the smallest locator that recovers it in the cited edition. Use notation when it distinguishes the object or the range of a result. Preserve verbs of attribution: constructing a model, conjecturing its existence, reproducing a table, and independently checking its entries are different acts. Verify each line at its locator.

## Worked replacements

### Replace a relevance summary with entries for the work itself

**Bad:** “[ABE22] supplies background on stable-pair compactifications of elliptic K3 surfaces.”

**Good — [ABE22] Valery Alexeev, Adrian Brunyate, and Philip Engel, *Compactification of moduli of elliptic K3 surfaces*.**

- Constructs the rational-curve fan by cutting the Coxeter chamber \(P\) along \(\beta_L^\perp,\gamma_L^\perp,\beta_R^\perp,\gamma_R^\perp\). The independent subdivisions at the two ends give nine maximal subcones \(\sigma_{LR}\), six up to \(\Gamma\). See §4C, “The rational curve fan.”
- Tabulates the divisor \(R_i\subset V_i\) on each anticanonical component of a divisor model, indexed by the integral-affine singularity. For an outer \(Y_2\) the entry is \(2f_1+2f_2\). See “Nef and divisor models of degenerations,” table “Divisors on each anticanonical pair.”

The two locators answer different questions about the same paper: where to find the chamber subdivision and where to look up a component divisor. [ABE22 source](../../../writing/coble/papers/ABE22/el-arxiv-final.tex)

### Replace a contents list with the results inside its sections

**Bad:** “[AEGS25] §3. Cusps and Coxeter diagrams. §4. Dlt models via integral-affine structures.”

**Good — [AEGS25] Valery Alexeev, Philip Engel, D. Zack Garza, and Luca Schaffler, *Compact moduli of Enriques surfaces with a numerical polarization of degree 2*.**

- Defines the folded diagram by retaining folded vectors that are roots of the invariant lattice. Proves that a maximal-dimensional chamber intersection \(C^J\) is fundamental for the Enriques cusp reflection group. Def. 3.7 and Lem. 3.8. Cor. 3.12 identifies the five folded diagrams as the complete list at the zero-cusps.
- Gives the length coordinates \(\ell_i=\lambda\cdot\alpha_i\) for the two zero-cusps of \(F_{(2,2,0)}\), with the roots \(\alpha_i\) indexed by the diagrams in Fig. 5. Def. 4.1.

The first line locates both the folding rule and its completeness result. The second recovers the formula needed to pass from a monodromy vector to lengths. [AEGS25 source](../../../writing/coble/papers/AEGS23.pdf)

### Replace a topic lookup with a source entry

**Bad:** “Recognizable divisors and semifans — [AE22, Prop. 8.1].”

**Good — [AE22] Valery Alexeev and Philip Engel, *Compactifications of moduli spaces of K3 surfaces with a nonsymplectic involution*.**

- Recomputes and confirms Nikulin's Coxeter diagrams for the 50 Picard lattices with \(g\ge 2\), excluding \((10,8,0)\). See the subsection “Coxeter diagrams for lattices with \(g\ge2\), excluding \((10,8,0)\).”
- At a zero-cusp \(e\), identifies the cones of the semifan by constancy of the stable combinatorial type as \(\lambda\in(e^\perp/e)\cap\mathcal C\) varies, for \(g\ge2\) and \(S\ne(10,8,0)\). The same proposition gives an adapted Kulikov model of fixed combinatorial type without the genus restriction. See Proposition 8.1 in “The main construction.”

Looking only at the citation to Prop. 8.1 would miss the independent check of the Coxeter diagrams. Reading across the paper recovers both contributions under AE22. [AE22 source](../../../writing/coble/papers/AE22/2el.tex)
