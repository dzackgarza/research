---
name: annotated-bibliography
description: Use when writing or revising an annotated bibliography for the author's mathematical research.
---

# Annotated bibliography

## Policy index

This page applies the existing shared writing policies; it introduces no new policy IDs.

| Policy IDs | Owner | Application here |
| --- | --- | --- |
| `CITE-1`, `CITE-4`, `CITE-7`, `CITE-10` | [Citations](https://github.com/dzackgarza/ai/blob/main/opencode/skills/mathematics/writing/policy/references/citations.md) | Bibliographic identity, exact locators, content in place of pointers, attribution |
| Structured citations | [`CONTRIBUTING.md`, "Structured citations"](../../../CONTRIBUTING.md#structured-citations) | Every bibliographic detail inside `[@key, locator]`; the removal test |
| `SOURCE005`, `SOURCE011` | [Source fidelity](https://github.com/dzackgarza/ai/blob/main/opencode/skills/writing/source-fidelity/source-fidelity.md) | Expert readership and coverage of the source's distinct contributions |

## Applying the policies to bibliography entries

**`CITE-1`, structured citations.** Start each entry with `[@key]`; the bibliography renders the author, title and year from Zotero. Write no author, title, year, edition or library key in prose. Put every locator, relative locator ("paragraph following Prop. 5.4.6") and edition note in the postnote: `[@key, locator]`. A reference to another work goes in its own citation, `[@otherkey, locator]`.

**`CITE-4`, `CITE-7`, the removal test.** Read each line with its citations deleted. It must still name the object and state what the source does with it: the definition, the construction, the theorem with its hypotheses. A line that says a notion "is defined", "is given", "is treated" or "is supplied" at a locator states nothing; replace it with the definition. The same holds for a condition, hypothesis or construction that the line's claim depends on and that the line only names ("a compatible collection of fans", "the folding conditions"): state it. A line must also read on its own. Every symbol it uses and every term the paper coined ("end symbol", "outer \(Y_2\)", "\(f_1\)") is defined on that line in standard terms, or the line does not use it. Knowing the paper does not let a reader resolve a symbol that a one-line summary lifted out of it.

**`SOURCE005`.** Write for a researcher in the field who wants to reopen the paper at the right place. That reader knows the standard mathematics and does not hold the paper's private notation in mind. Apply the same treatment to the researcher's own papers.

**`SOURCE011`.** Read across the source, including constructions in proofs, computations, figures, tables, and appendices. Give distinct contributions separate lines under the same citation, even when the research statement cites the paper for just one of them. Use the paper's order when it makes a long entry easier to navigate. A line about a second work goes under that work's own entry.

**`CITE-10`.** On each line, use notation when it distinguishes the object or the range of a result. Preserve verbs of attribution: constructing a model, conjecturing its existence, reproducing a table, and independently checking its entries are different acts. Verify each line at its locator.

## Worked replacements

### Replace a relevance summary with entries for the work itself

**Bad:** “[ABE22] supplies background on stable-pair compactifications of elliptic K3 surfaces.”

**Good — `## ABE22`, then `[@ABE22]`:**

- Constructs the rational-curve fan by cutting the Coxeter chamber \(P\) along \(\beta_L^\perp,\gamma_L^\perp,\beta_R^\perp,\gamma_R^\perp\). The independent subdivisions at the two ends give nine maximal subcones \(\sigma_{LR}\), six up to \(\Gamma\) [@ABE22, §4C, “The rational curve fan”].
- Tabulates the divisor \(R_i\subset V_i\) on each anticanonical component of a divisor model, indexed by the integral-affine singularity. For an outer \(Y_2\) the entry is \(2f_1+2f_2\) [@ABE22, “Nef and divisor models of degenerations,” table “Divisors on each anticanonical pair”].

The two locators answer different questions about the same paper: where to find the chamber subdivision and where to look up a component divisor. [ABE22 source](../../../writing/coble/papers/ABE22/el-arxiv-final.tex)

### Replace a contents list with the results inside its sections

**Bad:** “[AEGS25] §3. Cusps and Coxeter diagrams. §4. Dlt models via integral-affine structures.”

**Good — `## AEGS25`, then `[@AEGS25]`:**

- Defines the folded diagram by retaining folded vectors that are roots of the invariant lattice. Proves that a maximal-dimensional chamber intersection \(C^J\) is fundamental for the Enriques cusp reflection group [@AEGS25, Def. 3.7 and Lem. 3.8]. Identifies the five folded diagrams as the complete list at the zero-cusps [@AEGS25, Cor. 3.12].
- Gives the length coordinates \(\ell_i=\lambda\cdot\alpha_i\) for the two zero-cusps of \(F_{(2,2,0)}\), with the roots \(\alpha_i\) indexed by the diagrams [@AEGS25, Def. 4.1 and Fig. 5].

The first line locates both the folding rule and its completeness result. The second recovers the formula needed to pass from a monodromy vector to lengths. [AEGS25 source](../../../writing/coble/papers/AEGS23.pdf)

### Replace a topic lookup with a source entry

**Bad:** “Recognizable divisors and semifans — [AE22, Prop. 8.1].”

**Good — `## AE22`, then `[@AE22]`:**

- Recomputes and confirms the Coxeter diagrams of the 2-elementary lattices with \(g\ge 2\), excluding \((10,8,0)\), that were computed earlier [@AN06] [@AE22, subsection “Coxeter diagrams for lattices with \(g\ge2\), excluding \((10,8,0)\)”].
- At a zero-cusp \(e\), identifies the cones of the semifan by constancy of the stable combinatorial type as \(\lambda\in(e^\perp/e)\cap\mathcal C\) varies, for \(g\ge2\) and \(S\ne(10,8,0)\). The same proposition gives an adapted Kulikov model of fixed combinatorial type without the genus restriction [@AE22, Prop. 8.1, “The main construction”].

Looking only at the citation to Prop. 8.1 would miss the independent check of the Coxeter diagrams. Reading across the paper recovers both contributions under AE22. [AE22 source](../../../writing/coble/papers/AE22/2el.tex)

### Replace a pointer with the definition it points to

**Bad**, under the Loo03 entry: “Def. 6.1 gives the compatibility of cusp decompositions at isotropic planes. Def. 4.5 supplies the support spaces used in that condition.” Moving the locators into citations does not repair it: “the compatibility of cusp decompositions at isotropic planes is defined in the type-IV setting [@Loo02, Def. 6.1], with the support spaces that the condition uses [@Loo02, Def. 4.5].” With the citations deleted, neither version says what the condition is or what a support space is. The line also sits under the wrong work.

**Good — `## Loo02`, then `[@Loo02]`:**

- Let \(C\) be a connected component of \(\{x\in L(\mathbf R):x\cdot x>0\}\) for a \(\mathbf Q\)-form on \(L\) of signature \((1,\dim L-1)\), and \(\Sigma\) a \(\Gamma\)-invariant locally rational decomposition of the convex hull \(C_+\) of \(L(\mathbf Q)\cap\overline C\) [@Loo02, Def. 4.2 and the setting 4.4]. For a cone \(\sigma\) of \(\Sigma\), the common zero set of the real linear forms that are nonnegative on a cone \(\tau\ge\sigma\) of \(\Sigma\) meeting \(C\) and zero on \(\sigma\) does not depend on \(\tau\). This is the \(\Sigma\)-support space of \(\sigma\) [@Loo02, Lemma-Def. 4.5].
- Defines an admissible decomposition of the conical locus: a \(\Gamma\)-invariant collection \(\Sigma\) of cones that decomposes each \(C_{I,+}\), for \(I\) a \(\mathbf Q\)-isotropic line, into locally rational cones, such that for each \(\mathbf Q\)-isotropic plane \(J\) the support space of \(C_{J,+}\) relative to \(\Sigma|C_{I,+}\), as a subspace of \(J^\perp\) containing \(J\), is the same for every \(\mathbf Q\)-isotropic line \(I\subset J\) [@Loo02, Def. 6.1].

Each line states the definition, so a reader can check a decomposition against it without opening the paper. The locator then takes the reader to the proofs. [Loo02 source](zotero://open-pdf/library/items/BC55UPDX)
