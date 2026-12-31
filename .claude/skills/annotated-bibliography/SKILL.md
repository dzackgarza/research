---
name: annotated-bibliography
description: Use when writing or revising an annotated bibliography for the author's mathematical research.
---

# Annotated bibliography

## Purpose, checked first

The bibliography is an index. A researcher reading the research statement uses it to find what a cited work proves and where to reopen the work. Judge each entry by that job before you apply any rule below:

- A reader who scans the entry finds each result of the work, in a sentence or two, with its locator.
- The entry covers what the research statement cites the work for.
- A reader does not have to read through transcribed definitions to reach a result. Give a definition only as far as the result needs it. When the full definition would bury the result, state the result in standard terms and leave the definition at its locator.

The line rules below serve this job. A line that obeys every line rule and does not do this job fails. Check usefulness on a draft before you correct its lines: correcting the lines of an entry that does not do its job is wasted work.

## Policy index

This page applies the existing shared writing policies; it introduces no new policy IDs.

| Policy IDs | Owner | Application here |
| --- | --- | --- |
| `CITE-1`, `CITE-4`, `CITE-7`, `CITE-10` | [Citations](https://github.com/dzackgarza/ai/blob/main/opencode/skills/mathematics/writing/policy/references/citations.md) | Bibliographic identity, exact locators, content in place of pointers, attribution |
| Structured citations | [`CONTRIBUTING.md`, "Structured citations"](../../../CONTRIBUTING.md#structured-citations) | Every bibliographic detail inside `[@key, locator]`; the removal test |
| `SOURCE005`, `SOURCE011` | [Source fidelity](https://github.com/dzackgarza/ai/blob/main/opencode/skills/writing/source-fidelity/source-fidelity.md) | Expert readership and coverage of the source's distinct contributions |

## Applying the policies to bibliography entries

**`CITE-1`, structured citations.** Start each entry with `[@key]`; the bibliography renders the author, title and year from Zotero. Write no author, title, year, edition or library key in prose. Put every locator, relative locator ("paragraph following Prop. 5.4.6") and edition note in the postnote: `[@key, locator]`. A reference to another work goes in its own citation, `[@otherkey, locator]`.

**`CITE-4`, `CITE-7`, the removal test.** Read each line with its citations deleted. It must still name the object and state what the source does with it: the definition, the construction, the theorem with its hypotheses. A line that says a notion "is defined", "is given", "is treated" or "is supplied" at a locator states nothing; replace it with the definition. The same holds for a condition, hypothesis or construction that the line's claim depends on and that the line only names ("a compatible collection of fans", "the folding conditions"): state it. A line must also read on its own. Every symbol it uses and every term the paper coined ("end symbol", "outer \(Y_2\)", "\(f_1\)") is defined in standard terms on that line or on an earlier line of the same entry, or the line does not use it. Knowing the paper does not let a reader resolve a symbol that a one-line summary lifted out of it.

**`SOURCE005`.** Write for a researcher in the field who wants to reopen the paper at the right place. That reader knows the standard mathematics and does not hold the paper's private notation in mind. Apply the same treatment to the researcher's own papers.

**`SOURCE011`.** Read across the source, including constructions in proofs, computations, figures, tables, and appendices. Give distinct contributions separate lines under the same citation, even when the research statement cites the paper for just one of them. Use the paper's order when it makes a long entry easier to navigate. A line about a second work goes under that work's own entry.

**`CITE-10`.** On each line, use notation when it distinguishes the object or the range of a result. Preserve verbs of attribution: constructing a model, conjecturing its existence, reproducing a table, and independently checking its entries are different acts. Verify each line at its locator.

## Worked replacements

### Replace a relevance summary with entries for the work itself

**Bad:** “[ABE22] supplies background on stable-pair compactifications of elliptic K3 surfaces.”

**Good — `## ABE22`, then `[@ABE22]`:**

- The normalization of the stable-pair compactification of \(F_{\mathrm{ell}}\), polarized by the ramification divisor \(R\) of its embedding in \(F_2\), is a toroidal compactification. Its fan has as maximal cones the \(\Gamma\)-translates of a union of four Coxeter chambers [@ABE22, Thm. 1.1, Def. 4.4 and Thm. 6.1].
  - \(F_{\mathrm{ell}}\) is the moduli space of K3 surfaces polarized by \(U=\mathrm{II}_{1,1}\), with vectors \(s,f\) such that \(s^2=-2\), \(f^2=0\), \(s\cdot f=1\). For a suitable marking these are elliptic surfaces \(X\to\mathbf P^1\) with section \(s\) and fiber \(f\) [@ABE22, §1].
  - \(F_{\mathrm{ell}}\) embeds in the moduli space \(F_2\) of degree-two K3 surfaces as the unigonal divisor. There the double cover \(X\to\mathbf P(1,1,4)\) is the elliptic involution. Its ramification divisor \(R\) is the trisection of the nontrivial \(2\)-torsion points of the fibers, with \(R\in\lvert3(s+2f)\rvert\) [@ABE22, §1].
  - The Baily–Borel compactification of \(F_{\mathrm{ell}}\) has a unique \(0\)-cusp \(\delta\). Here \(\delta^\perp/\delta\cong\mathrm{II}_{1,17}=U\oplus E_8(-1)^2\), and \(\Gamma=O^+(\mathrm{II}_{1,17})\) acts on its positive cone [@ABE22, §2C].
  - Let \(P\) be a chamber of the reflection group \(W\subset\Gamma\) of the \((-2)\)-vectors, with simple roots \(\alpha_1,\dots,\alpha_{19}\). In the Coxeter diagram, \(\alpha_2,\dots,\alpha_{18}\) form a chain, and \(\alpha_1\) and \(\alpha_{19}\) are attached to its nodes \(\alpha_4\) and \(\alpha_{16}\), the third from each end [@ABE22, §4A, Fig. 1 and eq. (4.1)].
  - The four chambers are \(\bigcup_{g\in W_J}g(P)\), where \(W_J\cong(\mathbf Z/2)^2\) is generated by the reflections in \(\alpha_1\) and \(\alpha_{19}\) [@ABE22, Def. 4.4].

The bullet leads with the theorem the paper is cited for, so a reader finds it at once. The sub-bullets define only what the theorem uses. The earlier form, “For an outer \(Y_2\) the entry is \(2f_1+2f_2\)”, could not be read even by a reader who knows the paper, and it gave no result a reader would reopen the paper for. [ABE22 source](../../../writing/coble/papers/ABE22/el-arxiv-final.tex)

### Replace a contents list with the results inside its sections

**Bad:** “[AEGS25] §3. Cusps and Coxeter diagrams. §4. Dlt models via integral-affine structures.”

**Good — `## AEGS25`, then `[@AEGS25]`:**

- Proves that the Coxeter diagram at each of the five zero-cusps of \(F_{\mathrm{En},2}=\mathbb D(T_{\mathrm{En}})/(O(T_{\mathrm{En}})\cap O(T_{\mathrm{dP}}))\), \(\mathbb D\) the type IV domain, is a folding of the Coxeter diagram of \(e^\perp/e\) in \(T_{\mathrm{dP}}\) along an involution \(J\): it consists of the folded simple roots that are roots of the fixed lattice of \(J\) [@AEGS25, Defs. 3.6–3.7, Lem. 3.8 and Cor. 3.12].
  - \(T_{\mathrm{En}}=U\oplus U(2)\oplus E_8(2)\subset T_{\mathrm{dP}}=U\oplus U(2)\oplus E_8^2\) are the anti-invariant lattices, in the K3 lattice, of an Enriques involution and of a nonsymplectic involution with invariant lattice \(U(2)\).
  - At a primitive isotropic \(e\in T_{\mathrm{En}}\), \(J\) is the involution induced by minus the Enriques involution on \(e^\perp/e\) in \(T_{\mathrm{dP}}\). A root \(\alpha\) folds to \(\alpha\) if \(J\alpha=\alpha\) and to \(\alpha+J\alpha\) otherwise [@AEGS25, Defs. 3.3 and 3.5].
  - The proof: a chamber of the reflection group of \(e^\perp/e\subset T_{\mathrm{dP}}\) that meets the fixed space of \(J\) in maximal dimension meets it in a fundamental chamber for the reflections in the roots of \(T_{\mathrm{En}}\) orthogonal to \(e\) [@AEGS25, Lem. 3.8].

The bullet leads with the result: how the diagram at each cusp arises. The sub-bullets define the lattices and the folding, then give the step of the proof that a reader may want to reopen. [AEGS25 source](../../../writing/coble/papers/AEGS23.pdf)

### Replace a topic lookup with a source entry

**Bad:** “Recognizable divisors and semifans — [AE22, Prop. 8.1].”

**Good — `## AE22`, then `[@AE22]`:**

- Confirms by recomputation the Coxeter diagrams [@AN06, Table 1] of the \(50\) even hyperbolic \(2\)-elementary lattices \(S=(r,a,\delta)\) in the K3 lattice with \(g\ge2\) other than \((10,8,0)\) [@AE22, subsection “Coxeter diagrams for lattices with \(g\ge2\), excluding \((10,8,0)\)”].
  - \(r\) is the rank, \(S^*/S\cong(\mathbf Z/2)^a\), and \(\delta=0\) exactly when the discriminant form takes values in \(\mathbf Z\). A nonsymplectic involution with invariant lattice \(S\) has fixed curves of total genus \(g=11-\tfrac12(r+a)\) [@AE22, §2].
- For \(g\ge2\) and \(S\ne(10,8,0)\), the normalization of the KSBA compactification of K3 surfaces \(X\) with such an involution, polarized by \(\epsilon\) times the genus-\(g\) fixed curve, is semitoroidal: the combinatorial type of the stable limit is a function of the monodromy invariant \(\lambda\), constant on the cones of a semifan [@AE22, §2D and Prop. 8.1].
  - At a primitive isotropic \(e\in S^\perp\), a Type III degeneration has logarithm of monodromy \(x\mapsto(x\cdot\lambda)e-(x\cdot e)\lambda\), with \(\lambda\) in the positive cone of \(e^\perp/e\) [@AE22, §6A].

Looking only at the citation to Prop. 8.1 would miss the independent check of the Coxeter diagrams. Reading across the paper recovers both contributions under AE22. [AE22 source](../../../writing/coble/papers/AE22/2el.tex)

### Replace a pointer with the definition it points to

**Bad**, under the Loo03 entry: “Def. 6.1 gives the compatibility of cusp decompositions at isotropic planes. Def. 4.5 supplies the support spaces used in that condition.” Moving the locators into citations does not repair it: “the compatibility of cusp decompositions at isotropic planes is defined in the type-IV setting [@Loo02, Def. 6.1], with the support spaces that the condition uses [@Loo02, Def. 4.5].” With the citations deleted, neither version says what the condition is or what a support space is. The line also sits under the wrong work.

**Good — `## Loo02`, then `[@Loo02]`:**

- Constructs, for each \(\Gamma\)-invariant admissible decomposition \(\Sigma\) of the conical locus of a type IV domain \(\mathbb D\), a normal analytic space \(X^\Sigma\) that contains \(X=\Gamma\backslash\mathbb D\) and maps to the Baily–Borel compactification \(X^{bb}\) [@Loo02, §6, Lem. 6.6 and Thm. 6.7]. The decomposition of the conical locus into its faces gives \(X^{bb}\) [@Loo02, Ex. 6.2 and paragraph following Notation 6.5]. At a \(\mathbf Q\)-isotropic line, a decomposition into rational cones gives Mumford's toroidal extension [@Loo02, 4.9]. So the class has the Baily–Borel and the toroidal compactifications as its extreme cases [@Loo02, Introduction].
  Here \(V\) is a complex vector space with a symmetric bilinear form, both defined over \(\mathbf Q\), of signature \((2,n)\). \(\mathbb D\) is a component of its type IV domain, and \(\Gamma\) is an arithmetic group acting on \(\mathbb D\). For a \(\mathbf Q\)-isotropic line \(I\), the form on \((I\otimes I^\perp/I)(\mathbf R)\) has signature \((1,n-1)\), and \(\mathbb D\) singles out one of its two cones of positive vectors, \(C_I\). For a \(\mathbf Q\)-isotropic plane \(J\), \(C_J\) is an open half-line in \(\wedge^2J(\mathbf R)\) that lies in the boundary of \(C_I\) for each line \(I\subset J\). The union of these cones is the conical locus [@Loo02, §1B, §2 and Def. 2.1].
  \(\Sigma\) is admissible under two conditions. First, for each \(I\), its members in \(C_{I,+}\), the convex hull of the rational points of \(\overline{C_I}\), form a locally rational decomposition of \(C_{I,+}\): convex cones with union \(C_{I,+}\), closed under faces, any two meeting in a common face, whose restriction to every rational subcone is a finite set of rational cones [@Loo02, Def. 4.2]. Second, for each \(J\), the support space of \(C_J\) is the same for every \(\mathbf Q\)-isotropic line \(I\subset J\). This support space is the intersection of the orthogonal complement of \(C_J\) with the complex spans of the cones of \(\Sigma|C_{I,+}\) that have \(C_J\) as a proper face, read as a subspace of \(J^\perp\) that contains \(J\) [@Loo02, Lemma-Def. 4.5 and Def. 6.1].

The bullet states what the definitions are for: the compactification they produce, with the Baily–Borel and toroidal compactifications as its extreme cases. The definitions follow, stated in full, so a reader can check a decomposition against them without opening the paper. [Loo02 source](zotero://open-pdf/library/items/BC55UPDX)
