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

- In \(\mathrm{II}_{1,17}=U\oplus E_8(-1)^2\), let \(P\) be a chamber of the reflection group \(W\) of the \((-2)\)-vectors, with simple roots \(\alpha_1,\dots,\alpha_{19}\), where \(\alpha_1,\alpha_2,\alpha_3\) and \(\alpha_{17},\alpha_{18},\alpha_{19}\) lie at the two ends of the Coxeter diagram [@ABE22, §4A and eq. (4.1)]. Cuts \(P\) by the hyperplanes orthogonal to \(\beta_L=\alpha_3+2\alpha_2-\alpha_1\) and \(\gamma_L=\alpha_3-\alpha_1\), and to \(\beta_R=\alpha_{17}+2\alpha_{18}-\alpha_{19}\) and \(\gamma_R=\alpha_{17}-\alpha_{19}\). Each pair cuts \(P\) into three cones, numbered \(1,2,3\): \(\beta\le0\), \(\beta\ge0\ge\gamma\) and \(\gamma\ge0\). So \(P\) splits into nine maximal cones \(\sigma_{LR}\), with \(L\) the number of the cone for \((\beta_L,\gamma_L)\) and \(R\) that for \((\beta_R,\gamma_R)\); six remain up to the diagram involution, which exchanges \(L\) and \(R\). Their \(W\)-translates refine the fan of root mirrors [@ABE22, §4C, “The rational curve fan,” and eq. (4.2)].
- For \(L,R\in\{1,2,3\}\) and \(\ell\in\mathbf Z_{\ge0}^{19}\), with \(\sum_i\ell_i\vec v_i\) horizontal, takes the polygon bounded by the edges \(\ell_i\vec v_i\) put end to end and a segment of the \(x\)-axis, where \(\vec v_i=(1,\tfrac{10-i}2)\) for \(2\le i\le18\), \(\vec v_1\) is \((0,1)\) or, for \(L=1\), \((1,\tfrac92)\), and \(\vec v_{19}\) is \((0,-1)\) or, for \(R=1\), \((1,-\tfrac92)\), and glues it to its reflection in the \(x\)-axis. The result is an integral-affine sphere whose singular points have total charge \(24\); triangulated, it determines a Type III degeneration of elliptic K3 surfaces [@ABE22, §7A, Defs. 7.1, 7.4 and 7.8, Notation 7.5]. For each kind of singular point \(p\), tabulates the component \(V_p\) of the central fiber dual to \(p\) and the limit \(R_p\subset V_p\) of the polarizing divisor, the section plus the \(24\) singular fibers. For example, let \(L=2\) and \(\ell_1,\ell_2\ne0\). Then the left end of the sphere is the image of the vertical edge \(\ell_1\vec v_1\), and each of its two endpoints is a singular point of charge \(2\). At the endpoint \(p\) off the \(x\)-axis, \(V_p=\mathbf F_1\) with anticanonical cycle \(D_1+D_2\), \(D_1^2=4\), \(D_2^2=0\), and \(R_p\) is twice the sum of the two fibers in the class of \(D_2\) that are tangent to the bisection \(D_1\). For \(L=3\) the same holds with \(\mathbf F_0\) in place of \(\mathbf F_1\) [@ABE22, §7A, Table 2 and Notation 7.5] [@ABE22, §7B, Table 4].

The two locators answer different questions about the same paper: where to find the chamber subdivision and where to look up a component divisor. Each line defines its symbols; the earlier form of the second line, “For an outer \(Y_2\) the entry is \(2f_1+2f_2\)”, cannot be read even by a reader who knows the paper. [ABE22 source](../../../writing/coble/papers/ABE22/el-arxiv-final.tex)

### Replace a contents list with the results inside its sections

**Bad:** “[AEGS25] §3. Cusps and Coxeter diagrams. §4. Dlt models via integral-affine structures.”

**Good — `## AEGS25`, then `[@AEGS25]`:**

- Let \(T_{\mathrm{En}}=U\oplus U(2)\oplus E_8(2)\subset T_{\mathrm{dP}}=U\oplus U(2)\oplus E_8^2\) be the anti-invariant lattices, in the K3 lattice, of an Enriques involution and of a nonsymplectic involution with invariant lattice \(U(2)\). At a primitive isotropic \(e\in T_{\mathrm{En}}\), let \(J\) be the involution induced by minus the Enriques involution on \(e^\perp/e\) in \(T_{\mathrm{dP}}\). A root \(\alpha\) folds to \(\alpha\) if \(J\alpha=\alpha\) and to \(\alpha+J\alpha\) otherwise [@AEGS25, Defs. 3.3 and 3.5]. Proves that a chamber of the reflection group of \(e^\perp/e\subset T_{\mathrm{dP}}\) meeting the fixed space of \(J\) in maximal dimension meets it in a fundamental chamber for the reflections in the roots of \(T_{\mathrm{En}}\) orthogonal to \(e\), whose Coxeter diagram consists of the folded simple roots that are roots of the fixed lattice [@AEGS25, Defs. 3.6–3.7 and Lem. 3.8]. Five such \(J\) give the diagrams at all five zero-cusps of \(\mathbb D(T_{\mathrm{En}})/(O(T_{\mathrm{En}})\cap O(T_{\mathrm{dP}}))\), \(\mathbb D\) the type IV domain [@AEGS25, Cor. 3.12].

The line states the folding rule, the result it proves about it, and the completeness of the five diagrams, with every lattice and involution defined. [AEGS25 source](../../../writing/coble/papers/AEGS23.pdf)

### Replace a topic lookup with a source entry

**Bad:** “Recognizable divisors and semifans — [AE22, Prop. 8.1].”

**Good — `## AE22`, then `[@AE22]`:**

- For an even hyperbolic \(2\)-elementary lattice \(S=(r,a,\delta)\) embedded primitively in the K3 lattice, with rank \(r\), \(S^*/S\cong(\mathbf Z/2)^a\), and \(\delta=0\) exactly when the discriminant form takes values in \(\mathbf Z\), a nonsymplectic involution with invariant lattice \(S\) has fixed curves of total genus \(g=11-\tfrac12(r+a)\) [@AE22, §2]. Confirms by recomputation the Coxeter diagrams [@AN06, Table 1] of the \(50\) such \(S\) with \(g\ge2\) other than \((10,8,0)\) [@AE22, subsection “Coxeter diagrams for lattices with \(g\ge2\), excluding \((10,8,0)\)”].
- At a primitive isotropic \(e\in S^\perp\), a Type III degeneration has logarithm of monodromy \(x\mapsto(x\cdot\lambda)e-(x\cdot e)\lambda\), with \(\lambda\) in the positive cone of \(e^\perp/e\) [@AE22, §6A]. For \(g\ge2\) and \(S\ne(10,8,0)\), the combinatorial type of the KSBA-stable limit of the K3 surface \(X\) with \(\epsilon\) times its genus-\(g\) fixed curve is a function of \(\lambda\), constant on the cones of a semifan whose semitoroidal compactification is the normalization of the KSBA compactification [@AE22, §2D and Prop. 8.1].

Looking only at the citation to Prop. 8.1 would miss the independent check of the Coxeter diagrams. Reading across the paper recovers both contributions under AE22. [AE22 source](../../../writing/coble/papers/AE22/2el.tex)

### Replace a pointer with the definition it points to

**Bad**, under the Loo03 entry: “Def. 6.1 gives the compatibility of cusp decompositions at isotropic planes. Def. 4.5 supplies the support spaces used in that condition.” Moving the locators into citations does not repair it: “the compatibility of cusp decompositions at isotropic planes is defined in the type-IV setting [@Loo02, Def. 6.1], with the support spaces that the condition uses [@Loo02, Def. 4.5].” With the citations deleted, neither version says what the condition is or what a support space is. The line also sits under the wrong work.

**Good — `## Loo02`, then `[@Loo02]`:**

- Let \(L\) be a complex vector space with a nondegenerate symmetric bilinear form, both defined over \(\mathbf Q\), of signature \((1,\dim L-1)\). Let \(C\) be a connected component of \(\{x\in L(\mathbf R):x\cdot x>0\}\), \(C_+\) the convex hull of \(L(\mathbf Q)\cap\overline C\), \(\Gamma\) an arithmetic subgroup of \(O(L(\mathbf Q))\) preserving \(C\), and \(\Sigma\) a \(\Gamma\)-invariant locally rational decomposition of \(C_+\): convex cones with union \(C_+\), closed under faces, any two meeting in a common face, whose restriction to every rational subcone of \(C_+\) is a finite set of rational cones [@Loo02, Def. 4.2 and the setting 4.4]. For \(\sigma\in\Sigma\), the common zero set of the real linear forms that are nonnegative on a cone \(\tau\in\Sigma\) having \(\sigma\) as a face and meeting \(C\), and zero on \(\sigma\), does not depend on \(\tau\). This \(\Sigma\)-support space of \(\sigma\) is the complex span of \(\sigma\), unless \(\sigma\) spans an isotropic line \(I\); then it is the intersection of \(I^\perp\) with the complex spans of the cones of \(\Sigma\) having \(\sigma\) as a proper face [@Loo02, Lemma-Def. 4.5].
- Let \(V\) be a complex vector space with a symmetric bilinear form, both defined over \(\mathbf Q\), of signature \((2,n)\), \(\mathbb D\) a component of its type IV domain, and \(\Gamma\) an arithmetic group acting on \(\mathbb D\). For a \(\mathbf Q\)-isotropic line \(I\), the form on \((I\otimes I^\perp/I)(\mathbf R)\) has signature \((1,n-1)\), and \(\mathbb D\) singles out one of its two cones of positive vectors, \(C_I\). For a \(\mathbf Q\)-isotropic plane \(J\), \(C_J\) is an open half-line in \(\wedge^2J(\mathbf R)\), lying in the boundary of \(C_I\) for each line \(I\subset J\); the union of these cones is the conical locus [@Loo02, §1B, §2 and Def. 2.1]. Defines an admissible decomposition of the conical locus: a \(\Gamma\)-invariant collection \(\Sigma\) of cones such that for each \(\mathbf Q\)-isotropic line \(I\) the members contained in \(C_{I,+}\), the convex hull of the rational points of \(\overline{C_I}\), form a locally rational decomposition of it, and for each \(\mathbf Q\)-isotropic plane \(J\) the support space of \(C_J\) relative to \(\Sigma|C_{I,+}\), a subspace of \(J^\perp\) containing \(J\), is the same for every \(\mathbf Q\)-isotropic line \(I\subset J\) [@Loo02, Def. 6.1].

Each line states the definition, so a reader can check a decomposition against it without opening the paper. The locator then takes the reader to the proofs. [Loo02 source](zotero://open-pdf/library/items/BC55UPDX)
