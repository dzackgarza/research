# Comparison with the handwritten sources

The manuscript at revision `0b29425aeb4af85857334714f5c7643bcdeb2ce2` does not preserve the sources' defining constructions and mathematical organization. The losses include explicit functor signatures, aligned assignments, stacked predicates, vertices and arrows inside definitions, named objects, and diagrams that relate several moduli problems at once. Several replacements also change the defining data.

This comparison reads the two handwritten PDFs against the entire current `main.md` and all seven TikZ inputs. It does not edit the manuscript or adjudicate the handwritten mathematics.

- **N** means *Notes on 12-8-26.pdf*, pages 1–7.
- **U** means *Untitled (1).pdf*, physical pages 1–13, counting the blank cover.
- Destination line numbers refer to `main.md` at the revision above.

The rule for preserving definitions and their data is `SOURCE001–002` and `SOURCE007` in the source-fidelity skill; accounting for omitted units is `SOURCE011–012`. The mathematical-writing policy's “Form is content” paragraph requires complete map declarations and treats a display as a structural unit. Each finding below identifies the relevant rule more specifically.

## Defining displays and constructions

### 1. Typed functors became formulas for their values

The sources repeatedly give a domain, codomain and aligned assignment as one definition. The destination repeatedly substitutes $F\qty{T} = \dots$ and leaves some of the categorical data in prose or implicit.

| Source | Explicit source construction | Destination |
| --- | --- | --- |
| N1 | Torsor functor from schemes over the integers to infinity-groupoids, followed by the aligned base-to-torsor-family assignment | Lines 126–132: a sheaf of groups on “the chosen site,” then a value formula |
| N2; U10 | Analytic K3 functor with signature from complex analytic spaces to infinity-groupoids, followed by the family assignment | Lines 111–119: the value at a test space; the analytic category signature is absent here |
| N4; U3 | Ordinary algebraic-family signature in N4; proper derived-family signature and core annotation in U3 | Lines 59–75: pointwise formulas, followed by a prose declaration of the derived opposite category |
| N3 | Hodge functor on lattices, weights and Hodge-number vectors, with an aligned assignment | Lines 339–370: fixed inputs and their decomposition space |
| N6 | Lattice-decoration functor, followed by an assignment containing the family and lattice diagram | Lines 562–585: an indexed integral of embedding objects |

For example, N2 explicitly places the following ingredients in a two-row functor declaration:

$$
\begin{aligned}
F_{\Kthree}^\an\colon \An_\CC
    &\too \inftyGrpd,\\
T   &\longmapsto \theset{
    \begin{matrix}
        X \\ \downarrow \\ T
    \end{matrix}
    \st
    \begin{matrix}
        \text{proper, holomorphic, smooth} \\
        X_s \text{ diffeomorphic to a K3}
    \end{matrix}
}.
\end{aligned}
$$

This displays the organization of the handwritten definition; it does not insert an opposite-category convention absent from that signature.

The current algebraic passage does state a domain in prose. The defect is therefore not that every categorical datum vanished everywhere. It is that the complete defining declarations were dismantled, and the analytic and Hodge signatures in particular were not restored. A reader's ability to reconstruct a functor does not preserve the functor as specified on the page.

**Rules:** `SOURCE002`, `SOURCE011`; mathematical-writing policy, “Form is content.”

### 2. Stacked conditions became long horizontal predicates

N2's analytic families, N4/U3's algebraic families, N5's polarized families, and U6's complex structures use separate rows for the object, its structure, and its conditions. N3 gives the four Hodge conditions together as numbered parts of the assigned object.

The corresponding destination comprehensions at lines 63–68, 114–118, 704–705 and 878–883 contain no row breaks separating those conditions. Physical newlines in the Markdown source do not supply mathematical rows. The polarized definition also replaces the family-and-Picard tuple by an integral expression with an inline condition.

The source arrangement let the reader see which condition belonged to which datum, and compare conditions vertically. The destination forces the reader to parse a sentence-length predicate or recover the arrangement from several displays. The conditions that remain have not thereby become false; their deliberate binding and presentation have been lost.

**Rules:** `SOURCE002`, `SOURCE011`; “Form is content.”

### 3. Vertical families and typed spans were flattened

In N1 the projection from the category of elements and its element assignment run vertically; the current projection runs horizontally at lines 18–24. More seriously, the vertical families inside N1, N2, N4–6 and U3, U9–11 are replaced by inline arrows or slash notation.

U10 defines the quotient-stack value by a common-apex span, with the torsor condition attached to one arm and the equivariant mapping object attached to the other. Lines 134–143 turn this into a comma-separated list of a torsor and an equivariant map. Both conditions survive, but the span and its arm-specific typing do not.

U11's definition of the universal family's objects visibly includes the section arrow. At lines 89–96 the section is encoded in a mapping-space integrand, without the source's family-with-section diagram.

These are different severities: rotating the opening projection preserves its source and target; deleting the internal section diagram or replacing a typed span loses more of the construction's explicit form.

**Rules:** `SOURCE002`, `SOURCE011`; “Form is content.”

### 4. Specific maps lost their aligned assignments

N3 displays the period map on complex structures and its assignment to the Hodge line. U6 displays the descended map on Teichmüller space, with the aligned row

$$
\bqty{J} \longmapsto H^{2,0}\qty{M,J}.
$$

The destination instead gives a family-level cohomology morphism at lines 505–510 and describes descent to Teichmüller space in prose at lines 716–725. It does not retain those two complete defining displays. N3's inclusion of the identity component of the diffeomorphism group into a period fibre is not displayed either.

U9 similarly writes the stalk pairing with its full assignment

$$
\alpha \tensor \beta \longmapsto \int_X \alpha \cupprod \beta.
$$

The destination has the integral pairing inline at line 479 and a cup–trace construction at lines 590–597. It does not retain the source's typed stalk map and aligned assignment.

The problem is not absence of all period or pairing mathematics. The specifically declared maps were replaced by related constructions.

**Rules:** `SOURCE011`; “Form is content.”

### 5. Total constructions were replaced by values at a test object

U4 and U11 assemble the universal family using relative representables indexed over the classifying object/category of elements. U12 assembles relative Cartier divisors over $\El\qty{\B F_\mcc}$, beside the universal family over the same base.

The destination uses

$$
\mce\qty{T} = \int_{x \in F\qty{T}} \Maps\slice{T}\qty{T,X_x}
$$

at lines 89–96 and

$$
\CDiv_\pi\qty{T} = \int_{u \in \mcm_\mcv\qty{T}} \CDiv\qty{X_u/T}
$$

at lines 1034–1045.

The relative section and divisor data remain. What disappears is the source's definition of the total objects through representables and the category of elements, together with their common-base vertical arrangement. The universal-family Cartesian square is still present in `figures/universal-family.tikz`; that square does not replace the missing defining displays.

**Rules:** `SOURCE002`, `SOURCE011`.

## Changed or omitted defining data

### 6. The Hodge functor's varying inputs and groupoid-valued declaration disappeared

N3 writes

$$
\Hodge\colon \Lat_\ZZ \cross \NN \cross \NN^\infty \too \inftyGrpd
$$

and specifies its assigned object through the decomposition and four numbered conditions.

Lines 339–370 instead fix a lattice, weight and vector, define a decomposition space, and add that transport by isometries makes the construction functorial. This does not retain the declared functor with all its varying inputs and codomain.

There is a distinction between the two sources that the synthesis also fails to preserve explicitly: U4 calls Hodge a Griffiths period domain and defines its arithmetic quotient. The quotient $\B \Hodge$ is therefore **not an invention**. The failure is to adopt that parameter-space presentation while dropping N3's full functor declaration and treating the result as a preservation of both formulations.

**Rules:** `SOURCE001` on synthesis, `SOURCE002`, `SOURCE007`.

### 7. The flag construction lost an equality, a named space and specified arrows

U2 writes the filtration as an actual chain of partial direct sums, with underbraces naming the successive terms. It states the orthogonal-complement equality

$$
F_p^\perp = F_{n-p-1}
$$

and presents the real orbit of a chosen reference flag inside the compact dual and then inside the flag variety:

$$
\halfpd{L} = G\qty{\RR} \cdot \descendingfiltration{F}^\circ
    \iscontainedin G\qty{\CC}/P
    \iscontainedin \Flag_{\vector{a}}\qty{L_\CC}.
$$

Lines 375–406 replace the chain by a formula for a partial sum, replace the equality of subspaces by the pairing-vanishing condition
$B\qty{F_p,F_{w-p-1}}=0$, and discuss flags and orbits in prose. The named flag variety and the displayed final inclusion are absent.

U4's period comparison also has a vertical arrow from the Hodge object to that flag space. That arrow is absent. Recoverability of the orthogonal-complement equality from other hypotheses is not retention of the equality the source stated.

**Rules:** `SOURCE007`, `SOURCE011`; “Form is content.”

### 8. The Kähler-cone definition was deleted

U7 defines $\mck_J^{\qty{X}}$ in an almost-complex setting using a stacked comprehension: closedness, $J$-invariance, and positivity on $\qty{u,Ju}$ for every nonzero $u$. It then writes its inclusion in the relevant $\qty{1,1}$ space.

At line 657 the destination merely names $\mck_X$ as the Kähler cone. The defining comprehension, its explicit dependence on $J$, and the almost-complex setting are absent.

This is a deleted definition, not a shorter rendering of the same definition.

**Rules:** `SOURCE002`, `SOURCE007`, `SOURCE011`.

### 9. The algebraic complex-structure and Teichmüller loci were defined by a different route

U7 defines the algebraic complex-structure locus by intersection of the cone with rational cohomology; N5 defines the algebraic Teichmüller locus directly by intersection with integral cohomology.

Lines 747–758 instead define $\mcj_{\Kthree}^\alg$ by “is projective” and then define its Teichmüller quotient. The cone-intersection characterization appears later at lines 770–779.

The two source definitions and their chosen integral/rational formulations are not preserved as the definitions. A later equivalence does not restore their defining role.

The nonalgebraic family functor from U10 survives with its every-fibre predicate at lines 812–820, but is renamed “everywhere-nonprojective” and its symbol is changed. The named $\fullpd{L}^\nonalg$ from U8 is replaced by a set-difference expression.

**Rules:** `SOURCE001–002`, `SOURCE007`.

### 10. The complex-structure definition changes its ambient object

U6 places $J$ in $\Endo\qty{H^0\qty{T_M}}$ and gives stacked conditions, including a displayed complex-manifold isomorphism condition. Lines 700–705 place it in $\globsec{\Endo TM}$ and replace that condition by “is a K3 surface with the chosen orientation.”

This changes the written ambient expression and the predicate, in addition to flattening the display and renaming $\mcj\qty{M}$ to $\mcj_{\Kthree}\qty{M}$. The handwriting alone does not justify deciding whether its reference K3 notation fixes one complex structure or names the K3 type. The comparison therefore records the change without assigning the source a further interpretation.

**Rule:** `SOURCE007`.

### 11. Primitive cohomology lost its kernel construction

N4 and U5 define primitive cohomology through cup product:

$$
\Prim_h H^2 \definedas \ker\qty{h \cupprod - \colon H^2 \too H^4}.
$$

Lines 844–850 begin instead with $T_{2d}=h^\perp$, under the assumption that $h$ is primitive and ample. The original kernel map is absent. The named lattice $L_{2d}$ becomes $T_{2d}$, and $\lkt$ becomes $\Lambda$.

The subsequent integral-gluing proposition addresses a separate statement. It does not recover the missing definition through the cup-product map.

**Rules:** `SOURCE002`, `SOURCE007`, `SOURCE011`.

### 12. The lattice-decoration definition lost its internal diagram

N6 puts the family and a lattice diagram inside the assigned object of $F_{\mcc,S}$. The diagram contains $S_T$, a reference-lattice vertex $L_T$, its vertical identification with the cohomology sheaf, and the Picard/$c_1$ comparison with a question attached to the proposed lift.

Lines 565–585 replace that diagram by an integral of primitive bilinear embeddings. They then introduce a separate full-marking functor. Lines 601–608 give a separate triangular Picard-lift question.

The reference-lattice vertex and its displayed relation to cohomology are no longer in the definition. The original one-piece construction has become three differently organized constructions. This finding does not assume an additional global trivialization beyond what the handwriting explicitly states.

**Rules:** `SOURCE002`, `SOURCE007`, `SOURCE011`.

### 13. Recovery by the identity of the full lattice was replaced by the zero lattice

N6 writes the recovery of $F_\mcc$ from the full-lattice construction, with the annotation “by $\id$ on $L_X$.”

Lines 575–585 instead state that $S=0$ recovers $F_\mcv$ and treat the full reference lattice through a separately named marking functor.

The source's identity specialization has no counterpart. The zero-lattice specialization answers a different question. Calling it a conventional or equivalent reconstruction does not preserve the stated construction.

**Rules:** `SOURCE002`, `SOURCE007`.

### 14. A marking as a global section of a sheaf became an unspecified Isom integrand

U9 explicitly gives

$$
\mu \in H^0\qty{
    \isomsheaf_{\Bil}
    \qty{R^2 f_* \constantsheaf{\ZZ}_X, \constantsheaf{L}_S}
}
$$

and labels it a section of the marking sheaf. It also defines the base-dependent group sheaf $\Orth\qty{L}_S = \autsheaf\qty{L_S}$.

Lines 578–585 use an $\Isom_{\Bil}$ integrand. Lines 613–629 discuss the marking sheaf and its torsor, but the defining display no longer distinguishes that sheaf from its global sections. The explicit base-dependent automorphism-sheaf definition is also absent.

The current marking-torsor square is present. The missing unit is the sheaf/global-section construction that precedes it.

**Rules:** `SOURCE002`, `SOURCE011`.

### 15. The polarized functor and its forgetful fibre were replaced and separated

N5 defines $F_{\Kthree,2d}^\alg$ using the family together with a relative Picard datum $\lambda$, then places the fibrewise ampleness, primitivity and degree conditions beside it. It displays the forgetful map from the degree coproduct and identifies its fibre with the ample primitive Picard choices.

Lines 875–905 instead introduce $F_{\Kthree,2d}^\linebundle$, an integral of actual line-bundle-stack objects, followed by scalar rigidification and a $\Gm$-gerbe. The fibre is discussed for a fixed-degree object; the coproduct later has a statement about its image on complex points. The source's named coproduct map and displayed fibre are not retained as one construction.

U3 already uses a Picard mapping stack. Thus the claim is not that line bundles or the Picard stack were invented, nor that the meaning of N5's $\Pic$ can be settled from typography alone. The definite changes are the missing source functor, replacement defining display, added rigidification, and separation of the map–fibre relationship.

**Rules:** `SOURCE001–002`, `SOURCE007`, `SOURCE011`.

### 16. The group-action functors disappeared, and $\rho$ acquired a different target

N7 names $F_{\Kthree,\chi}$ and then develops the “Better” construction $F_{\Kthree,\rho}$ with

$$
\rho\colon G \too \Aut\qty{X}.
$$

Neither functor name survives. Lines 969–1003 rename the geometric action $a$ and use $\rho$ for

$$
\rho\colon G \too \Orth\qty{\Lambda},
$$

with a full marking and a conjugacy equation.

An action on the surface and a prescribed representation on its cohomology are different displayed data. The source's progression from character data to geometric-action data has become a progression to a marked lattice representation.

**Rules:** `SOURCE002`, `SOURCE007`, `SOURCE011`.

## Diagrams and the direction of the exposition

### 17. The three-level Upshot and the period/quotient squares are absent

N5's “Upshot” puts the analytic, algebraic, and polarized problems in three vertically related rows. Its comparison column contains the Teichmüller and arithmetic descriptions; the dimensions and unresolved quotient questions are attached to those rows.

U7–8 likewise put complex structures, Teichmüller quotients, periods, arithmetic quotients and algebraic inclusions into combined diagrams. They name the quotient targets $F_L$ and $F_L^\alg$.

The destination distributes this material across lines 687–810 and 875–946. None of the seven figure files reproduces these diagrams. The quotient targets under the source names are absent. The marking-torsor square is a different square.

This removes the simultaneous comparison that organized the argument. Listing related equations in separate sections does not retain which arrows, forgetful operations, loci and questions the source put together.

**Rules:** `SOURCE011`; “Form is content.”

### 18. The fibre–moduli–Hodge–cofiber diagram and the annotated analytification sequence were dismantled

U4 displays a single general period comparison from the fibre, through $\B F_\mcc$ and its Hodge target, to the cofiber, with the vertical flag arrow. Lines 326–332 instead define a generic fibre and cofiber; the K3 period map appears later at lines 505–510. The source diagram is absent.

U10 gives a separate analytification sequence at the complex point, with the GAGA fibre, the complex-structure quotient descriptions under the middle terms, and the explicit cofiber expression involving the nonalgebraic locus. The current family-level analytification sequence at lines 759–765 remains, and the GAGA fibre appears at lines 309–321. But the assembled annotations and the expression
$*\sqcup F_{\Kthree}^\nonalg\qty{*}$ are absent.

The two source comparisons concern different maps. Their generic fibre/cofiber formulas do not replace either source display.

**Rules:** `SOURCE007`, `SOURCE011`; “Form is content.”

### 19. The geometric cone sketch was replaced by a different schematic figure

U8–9 gives a curved cone/tangent-plane picture, a rational-point annotation, and the continuation concerning a cone on $S^2 \cross S^{18}$ and saddle geometry.

Lines 523–539 develop a nonzero real-null-cone calculation. `figures/projective-locus.tikz` shows a rectangle crossed by three straight hyperplanes. The source's tangent planes, curved geometry and rational-point annotation are absent from that figure and not reconstructed in another one.

The destination's hyperplane-incidence figure illustrates one surviving formula. It does not preserve the source's geometric idea.

**Rule:** `SOURCE011`.

### 20. The general stable-pair construction was replaced by a specialized construction and a later question

U12 starts with the general $\mcm_\mcc$, defines a stable-pair quotient $\mbar_\mcc^{R_\mcc}$, draws the forgetful map and its section, and states the resulting rigid embedding. This motivates the universal divisor construction and then the K3 example on U13.

The destination instead defines a fixed-degree K3 closure at lines 1342–1353. At lines 1462–1475 the general problem appears as an existence question. The general stable-pair quotient, its forgetful section, and the rigidity construction are not retained under their definitions.

The general effective ample divisor section itself is present at lines 1086–1091 and 1462–1467. The loss is the larger construction and its role as the reason for the example.

**Rules:** `SOURCE002`, `SOURCE007`, `SOURCE011`.

### 21. The general moduli object's definition and the weighted divisor's defining order changed

U12 writes $\mcm_\mcc$ as a quotient of objects in a class of schemes. The destination's setup at lines 59–95 uses a family stack of separated, flat, finitely presented derived algebraic spaces. The original general quotient is not retained as such. Derived families come from U3, but their presence there does not silently replace U12's definition or N4's ordinary family construction.

U13 starts the K3 example with the weighted divisor
$\Sum n_C \bqty{C}$. Lines 1180–1189 first define an unweighted sum on a suitable dense open. The weighted definition returns at lines 1277–1289 as a specialization theorem, with rational image cycles as its index.

The weighted sum was not omitted. Its foundational role and indexing were changed: generic construction first, weighted extension later. Together with moving the general factorization questions to the end, this gives the source's general-to-example argument a different direction.

**Rules:** `SOURCE001–002`, `SOURCE007`.

### 22. Added theory displaced the source's chosen constructions

The destination adds substantial material not developed in either notebook: the detailed Jacobian/translation/stabilizer comparison (lines 198–256), scalar rigidification (282–296 and 897–905), formal algebraic deformation theory (801–810), the very-irrational positivity datum (949–965), the Siegel-disk example (986–992), and the long recognizability/Kulikov/semifan development (1295–1440).

An addition is not an error merely because it is new. Here it matters that these expansions occupy the explanatory structure while the source's definitions and combined diagrams above are absent or changed. The resulting organization can be followed as a reference-based K3 exposition without recovering the constructions that motivated the notes.

The general factorization and canonical-divisor questions are now the final section, after that specialized development.

**Rules:** `SOURCE001`, `SOURCE003`, `SOURCE010–011`.

## Formula and convention changes that also need to be accounted for

These are direct changes visible in the source comparison. They are separate from the missing definitions and diagrams above. Some destination passages supply mathematical arguments for their replacements; this report does not turn that into a new correctness audit of the notes, or label every such replacement a false statement.

| Source unit | What the destination changes | Location |
| --- | --- | --- |
| N3 and U2, Hodge positivity | The two source formulas are different; the destination chooses a formula with $\qty{-1}^{w\qty{w-1}/2}i^{p-q}$ and a Weil-operator formulation, without retaining both source conventions | 339–363 |
| N4, relaxed-Hodge comparison | A displayed equivalence involving $\B F_{\Kthree}^\an$ and $\Hodge'$ becomes a period morphism to $\B \Hodge'$ | 433–460, 505–510 |
| N2, mapping-class construction | The displayed cofiber construction becomes a slash quotient | 711–714 |
| U7, arithmetic quotient | The source's $\Orth^+\qty{\lkt}$ in the analytic-K3 comparison becomes $\Orth\qty{\Lambda}$ | 691–698 |
| U3, Picard mapping object | $\Maps_{\der\Stacks}\qty{X_T,\B \Gm}$ becomes a relative mapping object in $\der\Stacks/T$ with $\B \GG_{m,T}$ | 260–273 |
| U2, cubic-moduli comparison | The displayed cubic quotient/elliptic identification is replaced by a smooth-cubic locus and a distinct stabilizer comparison | 244–256 |
| U5, integral primitive splitting | The printed integral direct sum becomes a rational direct sum and an integral index formula | 856–870 |
| U6, primitive lattice | The printed rank-one $+2d$ summand becomes $-2d$; N4 already has the negative sign, so the sources themselves differ here | 847–854 |
| U8, quadric tangent expression | The source's projective orthogonal is assigned the role of embedded tangent hyperplane, while the tangent space is given a Hom-space formula | 513–521 |
| N6–7, character construction | Inverse pullback is chosen; the roots-of-unity target is replaced by the character image with a finite-image condition | 969–992 |
| U13, KSBA line-bundle map | The ordinary $q$-th dualizing tensor power becomes a reflexive $m$-th power, with a new parameter and additional family/base-change hypotheses | 1095–1136 |
| U13, curve multiplicities | The virtual class becomes a reduced virtual class, and the indexing locus is defined by connected components with a fixed image cycle | 1236–1273 |
| U13, counting series | The reciprocal product and eta powers are changed and explained; the displayed Ramanujan-$\tau$ expansion is omitted | 1203–1232 |

For all rows the applicable rule is `SOURCE007`: compare the actual data, and distinguish a correction with evidence from a substitution, restriction or deletion. A synthesis must also retain disagreements between its sources (`SOURCE001`).

## Earlier substitutions and present limits

The earlier manuscript in `monograph-before-owner-revision.md` used the iterated-pullback/pseudofunctor introduction instead of the source construction (lines 24–97). That replacement was introduced by the synthesis. The current manuscript now begins with the general Grothendieck construction, so complete absence of that construction is not a current finding.

Other source structures present in the current manuscript are the unpointed genus-one problem, family-level Teichmüller quotient, general cohomological decorations before the closed-manifold example, the marking-torsor and universal-family squares, the global divisor section, the SLC refinement, the weighted rational-curve sum, and the factorization questions. Their remaining changes are specified above.

Nor were arbitrary-$y$ Grothendieck constructions, right-fibration language, derived families, the arithmetic Hodge quotient, or the canonical-divisor problem invented wholesale: each occurs in at least one source. The defects arise from replacing or dispersing the particular definitions, maps and relationships the sources actually supplied.

The manuscript's source-fidelity claim is therefore not established by its mathematical citations or by correctness reviews of its replacement exposition. The outstanding failures are the omitted units and changed constructions enumerated here.



# Complete scope audit — 11 December 2026

This second audit examines the entire manuscript at `adbf0f44b9da541aa017efa672467bdad4fef9dd`: 1,479 lines, SHA256 `a4544b895479548255c08c31c24c454a933d90449c6429bd12bd17c972238df4`. The numbered ranges below refer to that baseline, not to the replacement manuscript. Both original notebooks were read page by page, including their diagrams, sketches, annotations, and questions. N1–N7 are the seven Notes pages; U1–U13 are physical pages of Untitled, including its cover.

The recurring fault was unauthorized expansion under `SOURCE001` and replacement of the author's defining constructions under `SOURCE007` and `DEF-51`. `SOURCE011`, `PR-75`, `PR-77`, and `DIA-7` require comparison of the complete mathematical units, including their arrangement and attached annotations. A reference for an added result does not authorize its inclusion. The following findings record the baseline defects and the required repair; they are authoring findings, not an independent review verdict.

## A. General framework, families, and elliptic example

1. **18–26 — replacement of the defining Grothendieck construction.** The manuscript defines it by $\fiberprod{\mcc}{\mcd}{\mcd\coslice{y}}$ and states a left-fibration classification theorem. N1 and U4 define it by the objects $\qty{x,p\colon y \to F\qty{x}}$ and their vertical projection. The pullback realization and left-fibration theorem are added. Restore the pair construction, vertical projection/assignment, fibre display, and N1's motivating family/map equation. An equivalent realization cannot replace the source definition.

2. **36–55 — expanded/collapsed Yoneda identification.** N2 explicitly has the $\RFib\qty{\mcc}$/presheaf mapping qualification, so that is source material. The manuscript additionally declares that $\B F$ will denote both the right fibration and its corresponding presheaf and folds the source's earlier representability condition into this convention. Keep N1's conditional $\B F \in \mcc$ statement and N2's qualification as their two linked constructions; do not use a new overloading convention to erase that distinction. The full displayed equivalence of categories can be a concise clarification, but the source's actual typed map and projection must still define the objects.

3. **59–60 — added invariance hypothesis.** Invariance of the fibre class under algebraically closed field extension is introduced to support the invented descent argument. U3 gives the class $\mcc$, the proper and separated/flat/finitely-presented family problems, and the typed derived-scheme assignment; it does not introduce or discuss this extra hypothesis. Restore those typed assignments and their stacked predicates, keeping the source's generality visible.

4. **75–87 — entire fppf descent development.** The Čech limit formula, covers, Cartesian descent, locality of geometricity, descended derived algebraic spaces, and descent of each property are all absent. U3 ends by asking/showing $F_\mcc \in \Stacks_\infty$; it gives no descent formula or proof. Keep the source's stack assertion/task with its source-scoped citation, not a new descent lesson.

5. **89–105 — new universal-family definition and proof.** The mapping-space integrand $\int_{x \in F\qty{T}} \Maps\slice{T}\qty{T,X_x}$ replaces U4/U11's total construction through representables $\int_{p \in \B F} h_{X_p}$. U11 also puts the section arrow inside the defining family object. The pointwise-Yoneda proof at 104–105 is added. Restore the representable/category-of-elements construction and internal section diagram. The Cartesian pullback identity at 100–102 is in U11 and should remain.

6. **111–122 — extra restrictions and new names.** Fixed orientation, fixed differentiable model wording, and the special proper algebraic family choice are implementation decisions added to the family definition. N2 gives a full analytic-family signature with smooth/proper/holomorphic and K3-diffeomorphic predicates; N4's general algebraic-family display has flat/fp/AlgSp and fibre conditions. Preserve these definitions at their original generalities and report any necessary change. The manuscript's $\mcf_\mcv$ naming is new and is later used to displace source $\B F_\mcc$ names.

7. **143–149 — generic descent exposition and generalization of the marking result.** U10 gives the quotient-stack objects as a span and the concrete $\Orth\qty{L}_S$ marking-torsor square. The manuscript inserts action-groupoid transition-function prose and a theorem for any moduli problem with markings. Keep the source span with its types, and the concrete square/quotient. No abstract descent interlude is needed.

8. **153–171 — new unpointed genus-one family problem and universal curve.** Neither notebook develops a separate $\mcm_1^\an$, adds a section through an indexed integral, or identifies the forgetting map as a universal genus-one curve. This is the beginning of the author's correction programme for N2/U2's genus-one identifications, not a transcription. Make the necessary distinction in the correction record and present the source's short Teichmüller/MCG/elliptic quotient comparison at the requested level.

9. **173–190 and 196 — uniformization detour.** $E_\tau = \CC/\qty{\ZZ + \tau\ZZ}$, the fractional-linear $\qty{z,\tau}$ action, lifting torus isomorphisms, and integrating relative one-forms/sections are wholly absent. Only the quotient comparison at 191–194 is source material (N2/U2). Remove the derivation.

10. **198–217 — Jacobian, relative classifying stack, translations, semidirect automorphisms.** All of this is absent: $J\colon \mcm_1 \simeq \B_{\mcm_{1,1}}\mce_{1,1} \too \mcm_{1,1}$, relative Jacobian torsors, origin-dependent splitting of automorphisms, and translations acting trivially on $H^1$. None is needed to retain the source's genus-one example.

11. **232–242 — new proofs/calculations for the genus-one comparisons.** The $H_1$ derivation of the mapping-class group, transitive real-group action/stabilizer calculation, chosen basis $e,f$, line $\CC\qty{\tau e + f}$, and $iB = 2\Im\tau$ computation are added. U2 already supplies a symplectic lattice, its displayed period-line positivity condition, the rank-two form matrix, and the comparison to the upper half-plane. Preserve that source display; do not substitute a coordinate computation.

12. **244–256 — plane-cubic stabilizer excursion.** The smooth-cubic quotient itself is in U2, but the classification by degree-three Picard class, $E\bqty{3}$ split extension, translation calculation $-3p$, nonquadratic-$\tau$ stabilizer equation, and orders $18$ versus $2$ are all added. The source's asserted equivalence between plane-cubic and elliptic quotients requires a concise explicit correction record; these extra calculations are not licensed by the synthesis.

13. **276–280 — changed polarized-family definition.** U3 gives Picard mapping-stack and ample predicates; N5 gives the family-and-Picard tuple with a stacked fibre condition. The new indexed-sum definition is a replacement construction. Restore the tuple, complete signature/assignment, and vertical family; do not retain the integral merely because it can encode related data.

14. **282–291 — scalar rigidification and Picard gerbe.** Universal $f_* \OO = \OO$, Picard sheafification, band, scalar automorphisms, and ampleness-detection discussion are absent. Retain U3's mapping-stack/ample formulas and $\tau_0$ convention, which are present in the source.

15. **304–307 and 321–324 — GAGA proof and counterexample.** U10 says the comparison fibre is $*$ or empty “by GAGA.” The graph-ideal argument, finite-algebra proof, unique-arrow explanation, and $e^t$ relative automorphism example are additions. Retain the actual source comparison diagram and its annotation. The pointwise-versus-family scope discrepancy may require a short reported correction, not this excursion.

16. **326–335 — generic topos fibre/cofibre replacement.** U4 has a single diagram $\fib\qty{f} \too \B F_\mcc \too \B \Hodge \too \cof\qty{f}$ with a downward flag-space arrow; U10 has a different algebraization diagram. The manuscript instead chooses an infinity-topos, defines generic pullback/pushout objects, and delays the actual comparisons. Restore both source diagrams and their roles; generic formulas do not substitute for them.

## B. Hodge data, quadric geometry, and decorations

17. **339–371 — new Hodge convention and lost defining functor.** N3 defines the full functor

    $$
    \begin{aligned}
    \Hodge\colon \Lat_\ZZ \cross \NN \cross \NN^\infty
        &\too \inftyGrpd,\\
    \qty{L,w,a}
        &\longmapsto \theset{\text{decomposition} \st \text{four numbered rows}}.
    \end{aligned}
    $$

    The manuscript fixes the parameters and adds a normalized finite Hodge-number convention. The standard sign $\qty{-1}^{w\qty{w-1}/2} i^{p-q}$ and Weil-operator reformulation at 363 are not in either source. U2 uses $i^{2p-n}$, while N3 leaves $\qty{-1}^{\eps\qty{p,n}}$ undeveloped. Preserve the typed functor and source convention distinction; any sign correction must be recorded. The arithmetic $\B \Hodge$ quotient itself at 368–371 is **not invented**: U4 explicitly defines it.

18. **385–394 — opposed-filtration reconstruction proof.** The intersection formula and its projection/dimension proof are added. U2 gives the filtration, dimensions, opposedness, orthogonal-complement equality and positivity as one definition. Restore those equations, including the explicit $F_p^\perp = F_{n-p-1}$ condition, without this new converse proof.

19. **396–406 — changed group and compact-dual elaboration.** U2 uses $G\qty{\CC} = \Orth\qty{L_\CC}^\circ$, a stabilizer of a chosen reference flag, and $\halfpd{L} = G\qty{\RR} \cdot F^\circ \subset G\qty{\CC}/P \subset \Flag_a\qty{L_\CC}$. The manuscript replaces the group by $\Aut\qty{L_\QQ,B}$, then adds basis-extension transitivity, component formula, compact stabilizer, and positive-Hermitian-form proof. Retain the source's orbit/inclusion chain and reference flag. The change of connected group needs explicit justification/reporting if made.

20. **408–431 — generalized matrix derivation.** U2 does display symmetric positive-imaginary-part matrices, and U5 mentions the symplectic group, so neither the matrix domain nor $\Sp$ is wholly new. The quotient $\Sp_{2g}\qty{\RR}/\U\qty{g}$, graph-of-a-matrix proof, explicit $v\qty{a}$ pairing equations, and stabilizer calculation are new developments. Preserve the source's displayed domain and comparison instead.

21. **435–460 — added conventions and reconstruction.** Relaxing middle positivity is explicitly N4. The odd-weight convention and a separate quotient definition are added, and the $\omega = u + iv$ calculation plus reconstruction of all three Hodge pieces at 447–457 is not developed in the notebooks. Keep N4's relaxation of condition (4) **only** on the middle part, and connect it directly to U8's source-defined period domain. The signature contrast is in N3–4/U5 and may remain concisely.

22. **466–479 — textbook K3 introduction.** The chosen analytic definition, “every such surface is Kähler,” full $U^3 \directsum E_8\qty{-1}^2$ model, notation explanation for $U$ and $E_8$, and a differentiable-type review are not introduced this way in the source. The notebooks use $\lkt$/$\II_{3,19}$, signature and Hodge numbers, and later explicitly define the pairing on sheaves/stalks. Keep those existing objects and needed identifications; do not interpose a separate textbook introduction or flatten U9's typed stalk pairing into the inline formula at 479.

23. **498–503 — new proof of the full-period proposition.** The source has the quadric, dimension comparison, and positivity/signature obstruction. The proof by positive two-plane, projective smoothness, and dimension count is added. Source conclusions can be cited and organized without a new theorem/proof block.

24. **505–511 — substituted period-map input/output.** The manuscript's $F_{\Kthree}^\an \too \B \Hodge'$, $X \longmapsto H^2\qty{X,\ZZ}$ does not retain N3/U6's typed period map from $\mcj\qty{\Kthree}$ or Teich to the period domain, with $X$/$\bqty{J} \longmapsto \bqty{H^{2,0}\qty{X,J}}$. U4 also has the general period diagram. Restore all their source roles instead of making one cohomology assignment stand in for them.

25. **513–521 — tangent-space correction expanded into new formalism.** U8 writes $T_{\bqty{v}}Q = \PP\qty{v^\perp}$. The manuscript silently assigns that expression the role of embedded projective tangent hyperplane and adds the Hom-space tangent construction and differentiation argument. Record the correction to the original expression if needed; the requested exposition does not need the Hom-space detour.

26. **523–539 — real-null-cone calculation.** U9 has the short annotation “cone on $S^2 \cross S^{18}$, every point a saddle”; U8 has the corresponding curved/tangent-plane sketch. The $r,a,b$ parametrization, antipodal projectivization, null-vector complement, Hessian signature, radical, second fundamental form, and singular-origin analysis are additional derivations. Restore the sketch and its annotations, preserving the source's geometric purpose. If “every point” needs excluding the vertex, record that bounded correction instead of developing differential geometry.

27. **541–550 — rational-conic proof and twistor-family identification.** N3 explicitly notes “Not HSD”; the $C_W \simeq \PP^1$ construction, bounded-domain argument and twistor interpretation are new. Keep the source claim/problem in its comparison diagram, with an appropriate citation if asserted, without this proof.

28. **554–611 — replacement/generalization of the decoration construction.** The new $F_{\mcv,S}^{\coh}$ plus arbitrary sheaf data, finite-free/local-constant hypotheses, torsion quotient, integral of primitive embeddings, zero-lattice recovery, inverse full marking, and separate monoidal Picard lift are not N6's defining construction. N6 starts with common oriented homeomorphism type, middle lattice, primitive $S \injects L_X$, and a full typed functor whose objects contain the family and internal square. It recovers $F_\mcc$ **by the identity on $L_X$**. Restore that unit and its question annotations. U9 separately supplies the sheaf pairing and typed stalk assignment; preserve it as a complete construction rather than using it to justify the replacement. Poincaré-duality/Ehresmann discussion at 598–599 and the Lefschetz statement at 611 are added theory.

29. **627–629 — marking-torsor proof and monodromy criterion.** The concrete torsor square and quotient are explicitly U9–10 and should remain. Local-marking descent prose and especially “a global marking exists exactly when monodromy is trivial” are added. Retain the source square, definition of the marking sheaf, and its group sheaf.

30. **639–641 — answers inserted into source specialization questions.** N6 asks to understand the two cases $S = c_1\qty{L}^\perp = L_{2d}$ and $S = \lkt^\iota$. The manuscript adds a signature obstruction to a Picard lift and promises a later invariant-lattice proof. Restore the source's two cases/questions; a synthesis is not permission to solve selected questions via newly introduced constructions.

31. **643–653 — symplectic-basis induction.** U5 says to choose a symplectic basis and records the resulting symplectic group. The primitive-vector/unimodularity/orthogonal-splitting induction and all its pairing equations are new.

## C. Torelli, projectivity, lattice polarization, actions

32. **657–689 — Torelli and Weyl-chamber chapter.** U7 labels a comparison “Torelli” and shows Hausdorff reduction. It does not develop the strong Torelli criterion, uniqueness, faithful action on $H^2$, elimination of stabilizers, representability/universal marked-space theorem, algebraic roots, reflection formula, Weyl groups/chambers, the $-1$ counterexample, quartic-with-line counterexample, $\pm 1 \cross W_x$ fibre torsor, or two-component marked-space description. Restore the actual U6–8 diagrams/claims, with source-scoped citations. The entire `kaehler-chambers.tikz` illustration serves this invented excursion, not an original diagram.

33. **698 — sign/Weyl adjustment proof.** The quotient comparison itself has source counterparts. The proof adjusting by a sign and Weyl element is new. U7 uses $\Orth^+\qty{\lkt}$, N3/N5 use $\Orth\qty{\lkt}$ in related comparisons; the manuscript's single choice needs a correction/source-distinction record rather than silent unification.

34. **700–705 and 710–714 — changed complex-structure and MCG definitions.** U6 gives

    $$
    \mcj\qty{M} = \theset{
        J \in \Endo\qty{H^0\qty{TM}} \st
        \begin{gathered}
            J^2 = -\id \\
            N_J = 0 \\
            \qty{M,J} \cong \qty{\Kthree,J_{\Kthree}}
        \end{gathered}
    }
    $$

    with vertically stacked conditions. The manuscript substitutes $\globsec{\Endo TM}$, “is a K3 surface with the chosen orientation,” and the name $\mcj_{\Kthree}\qty{M}$. N2 defines $\MCG$ through $\cof\qty{\Diff^0 \too \Diff}$; the manuscript changes it to $\Diff^+/\Diff_0$. These may involve interpretation/correction, but must not be silent. Preserve the source's declared objects and report any actual correction.

35. **716–718 and 727–731 — differentiable-marking elaboration.** The source has “marked” diffeomorphism notation, Teich/MCG quotients and a Hausdorff reduction. The isotopy/cohomology argument, uniqueness via Torelli, almost-universal representability theorem, and marking-torsor descent proof are added. Keep the source definitions/diagrams. Do not turn each source arrow into a textbook proof obligation.

36. **747–766 — changed projective-locus definition and shifted comparison.** The source defines the locus by the Kähler cone intersecting integral cohomology, not first by “is projective.” It displays analytic/algebraic comparison diagrams with their original names and pointwise scope. The manuscript replaces the defining predicate, renames it, then supplies a more general $\fib_Y\qty{A_T}$ family sequence. Restore the actual defining predicate and both U7–8/U10 comparisons; handle any family-versus-pointwise correction explicitly.

37. **799–810 — Baire and algebraic deformation theory.** The countable-union/Baire assertion and the entire Artinian deformation functor, formal power-series ring, tangent/obstruction groups, and polarized hypersurface deformation argument are absent. The source's dimensions $20,20,19$ occur in N5's combined comparison; they must not be “explained” by inserting an unrelated deformation-theory section.

38. **822–842 — Picard-rank strata.** Definitions of $\rho$, the rank-zero locus, exact rank-one hyperplane locus, additional-class hyperplane proof, very-general conclusions and rank-one projectivity are all added. The source has the algebraic and nonalgebraic period loci; preserve those loci and their geometric sketch, not a new stratification theory.

39. **844–871 — new primitive-lattice derivations and gluing theorem.** The source defines primitive cohomology by the cup-product kernel and gives its orthogonal/lattice model. The manuscript instead defines it by the orthogonal, adds the explicit $e \pm df$ model and isometry-orbit theorem, then proves the integral gluing index $2d$. The gluing theorem is absent and serves an unreported correction of U5's displayed integral direct sum. Restore the defining cup-product map and report the source split/sign issues concisely. Do not make the corrective gluing lemma the new exposition.

40. **875–905 — line-stack/rigidification replacement.** N5's polarized family is a tuple with a Picard datum and a named coproduct map whose fibre is displayed immediately. The manuscript replaces it by $F^\linebundle$, indexed sums, fixed-degree fibres, a proof of primitive ample existence, image-on-points language, a new smooth rigidified moduli object and a gerbe. Restore the source tuple/map/fibre as one unit. U3 uses a Picard mapping stack, so line bundles themselves are not invented; the redefinition and scalar-rigidification programme are.

41. **907–946 — arithmetic polarized-period refinements.** Component choice, root-hyperplane complement, $\Gamma_h$, discriminant-kernel extension criterion, polarized-stack equivalence proof, Riemann–Roch root argument, ADE contractions and stabilizer quotient are all undeveloped in the notebooks. N5 leaves arithmetic quotient identifications/unknown quotients in the simultaneous diagram. U6 gives the polarized period map. Preserve these questions and maps rather than resolving them through an imported arithmetic-moduli chapter.

42. **948–967 — a new standard lattice-polarization problem.** A fixed hyperbolic lattice of signature $\qty{1,r-1}$, a reference embedding $J$, Picard embedding $j$, domain dimension $20-r$, very-irrational positive vector, quasipolarized positivity and étale/nonseparated moduli theorem are absent. They also narrow N6's general decoration problem, whose first named example has signature $\qty{2,19}$. Restore N6's problem instead of treating this standard alternative as the author's construction.

43. **971–976 and 991–992 — new action convention.** The inverse-pullback left representation is an author-introduced convention; the resulting character inversion and the “purely nonsymplectic” definition are extra. N6–7 starts from $\sigma\colon G \too \Aut\qty{X}$, its character on $H^{2,0}$, the symplectic kernel, and the two displayed action alternatives. Preserve those maps and names. Any correction to kernel notation or composition convention must be bounded and reported.

44. **986–990 — finite-image justification and Siegel-disk counterexample.** The notes write a sequence with $\mu_n$ without stating all needed hypotheses. The manuscript adds an explicit infinite-image example via multiplicatively independent eigenvalues and McMullen. This is not source content. A necessary finite-image hypothesis belongs in the correction record and a concise corrected sentence, not a Siegel-disk excursion.

45. **994–1003 — source action replaced by lattice representation.** N7 has $F_{\Kthree,\chi}$ and “Better: $F_{\Kthree,\rho}$” with $\rho\colon G \too \Aut\qty{X}$. The manuscript first supplies its own detailed action-based interpretation of the character functor, then changes $\rho$ to $G \too \Orth\qty{\Lambda}$, adds a marking, equivariance equation, eigenspace period condition and centralizer. The last four items are entirely new; they replace the source's stronger geometric datum. Restore the actual two source constructions and their progression.

46. **1005–1028 — nonsymplectic-involution theorem/proof.** Primitivity, the Néron–Severi containment, signature, projectivity, invariant Kähler averaging, rational-positive-density argument and period conclusion are not proved or asserted as this theorem in the source. N6 identifies the invariant lattice as a case to understand. Remove the new theorem/proof from a source-only synthesis.

## D. Divisors and compactifications

47. **1034–1050 — changed total divisor construction plus added foundational details.** U12 defines the relative divisor object by an integral over elements/generalized points, arranged over the same moduli base as the universal family. The manuscript redefines it as a pointwise integral over $\mcm_\mcv\qty{T}$ and inserts the group/sheaf generated by differences, flat-relative-Cartier condition and base-change theorem. Restore U12's complete construction and common-base vertical diagram. Do not add a Cartier-divisor foundations interlude.

48. **1054–1091 — fibre-product redesign.** U13 gives the effective-divisor/Picard square and a section $R_\mcc$ of effective ample divisors. The manuscript introduces another total Picard object, an $\OO\qty{D}$ pullback/addition proof and a new fibre-product definition of $\CDiv^{+,\amp}$. Preserve the actual source square and section; its displayed labels and chosen construction matter. A brief name for $\OO\qty{D}$ is sufficient if needed, but a different defining fibre product is not the source definition.

49. **1095–1136 — KSBA moduli foundations inserted.** Demi-normality, generic points of the nonnormal locus, rank-one reflexive dualizing sheaves, Kollár base-change condition with all multiples $r$, an auxiliary $m$, normalization/conductor definition of slc, and tensor-power invariance are absent. U13 has $\eps = p/q$, the map $R \longmapsto \omega^{\tensor q} \tensor \OO\qty{pR}$, a square, and the note “need slc substack.” Preserve that source unit and annotation at its level. The manuscript's new admissible-family category and Cartesian-square claim do not merely fill prose gaps.

50. **1140–1145 — new ADE/quasipolarized moduli taxonomy.** Distinguishing smooth ample, ample ADE and smooth quasipolarized stacks, roman coarse spaces, nonseparatedness and ADE contraction is not in the notebooks. It sets up the later imported compactification theory. Remove it from this synthesis.

51. **1149–1160 — new linear-system calculation.** The parameter $N$, square $2dN^2$, $h^0 = dN^2 + 2$, projective-space dimension, locally free pushforward and gerbe descent argument are all added. U12–13 asks for a canonical divisor section, then gives the rational-curve weighted sum. It does not divert to relative linear-system dimensions.

52. **1162–1176 — changed section requirement and additional stable-pair framework.** U12 wants a section of the stable-pair forgetful map so that the original moduli embeds into the compactification. The manuscript defines a “canonical choice” as a **rational section on a dense open**, changes the relevant moduli objects and introduces a degree-dependent epsilon bound, Gorenstein K-trivial surfaces and fixed-square stable pairs. This both adds theory and weakens/changes the source's stated construction. Restore the source's general section/compactification question and the specific divisor candidate without silently substituting a generic section.

53. **1180–1197 — unweighted generic divisor replaces weighted definition.** U13 begins with

    $$
    R^{\rcop} =
    \Sum_{\substack{
        C \in \linearsystem{L} \\
        p_g\qty{C} = 0
    }} n_C \bqty{C}
    $$

    and defines the weights by stable maps. The manuscript begins instead with a generic unweighted sum, irreducibility/nodality/finiteness, automorphism-permutation proof, then adjunction and node count. These are added, and the source's defining role/order changes. Define the weighted divisor first, with exactly its source indexing and virtual multiplicity formula; do not make it an extension of a new generic definition.

54. **1214–1232 — coefficient examples and genus-index reconciliation.** The coefficient of $\inverseof{\Delta}$ is in U13. The numerical expansion, $n_1 = 324$, $n_2 = 3200$, the extra $F_g\qty{q}$ convention, and explanations of square $-2$ and $0$ terms are added. U13's inconsistent product/eta reciprocals need a narrow correction record (see below), not a new curve-counting-conventions subsection.

55. **1236–1248 — stable-map/obstruction-theory tutorial.** The notes label Kontsevich stable maps and a virtual multiplicity integral. They do not develop proper DM stacks of nodal trees, nonreduced image cycles, expected dimension $-1$, or reduced-obstruction removal. If the virtual-class notation needs “reduced” for correctness, record that correction and use the right cited class in the source formula. It does not license an obstruction-theory lesson.

56. **1250–1265 — image-cycle rigidity lemma and ruled-surface proof.** Entirely absent. It is imported to justify the author's subsequent extension, not to transcribe U13.

57. **1267–1294 — new support, specialization theorem and proof.** Replacing the source's curve index $C$ by unions of connected components indexed by general rational image cycles $G$ changes the sum's stated support. Nonnegative integral weights, zero-weight cycles, generic nodal weights-one, extension to every smooth quasipolarized surface, and relative virtual specialization explanation are all new. Keep the actual weighted definition and coefficient identity; report any support/virtual-class correction separately.

58. **1296–1338 — entire recognizability/Kulikov development.** Neither notebook mentions Kulikov models, Type I/II/III, recognizability, $\Aut^0\qty{X_0}$-orbits of limits, extending rational sections by normality, predeformable maps, equal contact orders, fixed combinatorial type or the recognizability theorem. Remove the section in full.

59. **1340–1359 — imported stable-pair closure theorem.** The closures $\oP_{N,2d}$, $\oF_{2d}^R$, ADE domain choices, recognizability hypothesis and projectivity theorem are absent. U12 has a general requested moduli/stable-pair section construction, not this resolved theorem. Restore the general problem in its original position, before the K3 divisor example.

60. **1361–1440 — entire semitoroidal theory and figure.** Isotropic cusp ranks, Baily–Borel, $K_\delta$/cones, fans/semifans, horospheres/tilings/$H_J$, toroidal refinements, torus charts, Mumford degenerations, boundary strata, contractions, normal compactifications and the unique-semifan normalization theorem are all absent. `compactification.tikz` displays this invented conclusion. Remove all of it.

61. **1444–1479 — source questions displaced and answered using new theory.** U12 places the general factorization and canonical-divisor questions **before** the specific weighted K3 example. The manuscript moves them to the end, changes the candidate targets to its invented $F^\linebundle$/$F^{\coh}$, adds a separate Picard-lift question at 1460, then supplies the unrequested recognizability/semifan answer at 1477–1479. Restore the original target functors, position, questions, and following candidate construction. The final normalization assertion is not licensed.


## Revision: source discrepancies and changes

The replacement manuscript removes the additional developments identified above and restores the source constructions. The following are changes to, or unresolved discrepancies within, the notebooks themselves. They are recorded separately so that a repaired manuscript cannot conceal another mathematical substitution.

| Source | Disposition in the replacement | Evidence or remaining question |
|---|---|---|
| N1 bound variable; U3 family/base variables | Use one bound variable in each display; distinguish the family from its base. | No change to the object $\qty{x,p\colon y \to F\qty{x}}$ or the vertical family. |
| N1 covariant construction; N2 presheaf qualification; later family signatures | Preserve the first construction and the right-fibration formula separately; write the later family signatures on opposite categories. | Pullback gives the presheaf variance. No iterated-pullback or pseudofunctor development is introduced. |
| N2 genus-one comparison; U2 cubic quotient | Keep the Teichmüller/MCG/elliptic quotient and the cubic/Hodge example, with the smooth locus made explicit. Do not identify the two quotient stacks. | A singular cubic does not have the stated pure Hodge decomposition. For the smooth quotient, [@Ber16, arXiv:1409.5404v2, Propositions 6.1 and 6.4] identifies the degree-three polarized genus-one stack with $\B_{\mcm_{1,1}}\mce\bqty{3}$. Maps from this gerbe to algebraic spaces descend to its base, giving the same coarse space. Its generic inertia has order $9\cdot2=18$, whereas that of $\mcm_{1,1}$ has order $2$ [@Ber16, §7 opening and proof of Proposition 7.3]; the stacks therefore differ. This supplies the brief corrective assertion's evidence without reinstating the removed elliptic exposition. |
| N3 $\qty{-1}^{\eps\qty{p,n}}$; U2 $i^{2p-n}$ | Preserve both sign expressions and all four numbered Hodge conditions, including N3’s question mark after (4). Mark the flag sign as unresolved too; normalize the repeated weight variable to $w$. | The notebooks do not define $\eps$ or reconcile these conventions. For $w=2$ and $p=2$, the U2 factor is $i^2=-1$, while N4/U5 require a positive sign on $H^{2,0}$. No third convention is silently substituted. |
| U2 flag underbraces versus its dimension formula | Index the first nonzero term by $F_0$ and the next by $F_1$, through $F_w$. | This agrees with the written formula $\dim F_p = \Sum_{j=0}^p a_j$ and its opposedness index. |
| U2 positivity quantified over the flag term $F_p$ | Restrict the quantified vector to the Hodge summand $L_\CC^{p,w-p}$. | In the weight-one rank-two example, $F_1=L_\CC$ contains a nonzero real vector $v$. Alternation gives $\beta\qty{v,\conjugate{v}}=\beta\qty{v,v}=0$, contradicting strict positivity over all of $F_1$. This is a correction of the quantified domain; the independent disagreement between the two sign conventions remains explicitly unresolved. |
| U2 connected orthogonal group | Restore $G\qty{\CC} = \Orth\qty{L_\CC}^\circ$ and the reference-flag orbit/inclusion chain. | The previous replacement by a full general automorphism group is removed. |
| U5 “$H^2$ does not carry a ZHS” | State that the full intersection form does not polarize the indicated Hodge decomposition. | The displayed signature obstruction is $\qty{2,20} \ne \qty{3,19}$; it does not say that $H^2$ has no integral Hodge structure. |
| N3 orbit inclusion and period surjectivity | Restore $\Diff^0\qty{\Kthree} \injects \fib_{\Per\qty{J}}\qty{\Per}$ and the two-headed Teichmüller period arrow. | An isotopy acts trivially on cohomology; a K3 automorphism acting trivially on $H^2$ is the identity [@Huy16, Chapter 15, Proposition 2.1]. The marked period surjectivity and diffeomorphism image are [@Huy16, Chapter 7, Theorems 4.1 and 5.7]. No orbit, chamber, or twistor exposition is added. |
| U6–7 Hausdorff reduction and coarse Torelli identifications | Preserve the equivalence from the Hausdorff reduction of a connected Teichmüller component to the period domain, and the coarse Torelli bijections in the combined diagram. | These are source claims, not unresolved additions: [@Loo20, Theorem 3.1] gives the first; [@Huy16, Chapter 7, Theorems 5.3 and 5.7] gives the coarse comparison. The author's provisional dashed arrows weakened these valid source identifications and have been corrected. No Torelli or chamber exposition is added. |
| N3/N4 analytic-moduli/Hodge stack equivalences | Keep the proposed comparisons with the analytic family stack separate from the coarse Torelli bijections. Do not assert an unqualified stack equivalence with the period quotient. | A period stabilizer need not preserve the Kähler cone, whereas an isomorphism of K3 surfaces does [@Huy16, Chapter 7, Theorem 5.3]. Thus the coarse bijection does not identify the full isomorphism data of these moduli problems. The notes' marking and quotient questions remain; the long chamber replacement is removed. |
| U6 $\Endo\qty{H^0\qty{T_M}}$ and $\qty{M,J} \cong \qty{\Kthree,J_{\Kthree}}$ | Preserve the construction and explicitly quantify over complex K3 surfaces $\qty{\Kthree,J_{\Kthree}}$. | N2 varies the complex structure, and U6 asserts a period map onto the full domain. A fixed complex surface would give only the countable $\Orth\qty{\lkt}$-orbit of its period, not that positive-dimensional complex domain. The explicit existential quantifier reconciles the defining occurrence with those source claims and [@Loo20, Theorem 3.1]. The endomorphism construction is retained. |
| U7 projectivity coefficient glyph | Use the integral cone-intersection predicate, as explicitly written in N4–5 and U10. | The U7 coefficient glyph is ambiguous on magnification; it is not reliable evidence for a different projectivity criterion. |
| U7 Kähler cone written in cohomology but tested on forms | Write a class $\bqty{\omega}$ with the conditions imposed on a representative. | This preserves the source's defining closedness, $J$-invariance, and strict positivity conditions. |
| U8 $T_{\bqty{v}}Q = \PP\qty{v^\perp}$ | Call $\PP\qty{v^\perp}$ the embedded projective tangent hyperplane. | Differentiating $\beta\qty{v,v} = 0$ gives $\beta\qty{v,\delta v} = 0$. The added Hom-space tangent formula is removed. |
| U8–9 curved quadric sketch and “every point saddle” | Restore the curved sketch and its tangent plane, rational points, hatching, and question annotation; exclude the cone vertex from the saddle statement. | For real signature $\qty{3,19}$, the null equation is $\norm{x}^2 = \norm{y}^2$; away from zero its sections are $S^2 \cross S^{18}$. No Hessian or twistor development remains. |
| N4 primitive cup-product kernel | Keep the cup-product kernel as the definition and then identify $h^\perp$. | With $h$ fixed, the typed map is $h \cupprod - \colon H^2 \too H^4$. |
| U5 integral direct sum | Use the rational splitting. | Projection onto $\QQ h$ is $x \longmapsto \beta\qty{x,h}h/\qty{2d}$, which need not be integral. The prior integral-gluing theorem is removed. |
| U6 $+2d$ versus N4 $-2d$ | Use the negative rank-one factor and spell the $E_8$ sign as $E_8\qty{-1}$. | In a hyperbolic plane, $\qty{e+df}^2 = 2d$ and its orthogonal vector $e-df$ has square $-2d$; see also [@Huy16, Chapter 6, §1, Example 1.3(iii)]. |
| U5 coproduct included in unpolarized moduli | Keep the coproduct and its forgetful map together with N5's fibre $\Pic^{\amp,\prim}\qty{X}$. | Different polarizations can have the same underlying K3, so the coproduct map is not an inclusion. The fixed-polarization period hyperplanes and the union over all degrees remain in the comparison. |
| N6 Picard/middle-cohomology square | Restore the original internal square with both vertical question marks. | The degree-$n$ Chern-class target remains part of the proposed general construction; the ordinary line-bundle first Chern class has degree two. The revision does not invent a resolved embedding functor in its place. |
| N6 recovery by the full lattice | Retain the identity-specialization equation as the required recovery problem alongside the original square; remove its presentation as an established equality. | If the right vertical comparison is the identity, the Picard lift would split $c_1\colon \Pic\qty{X} \to H^2\qty{X;\ZZ}$. For a complex K3 surface this is impossible: its image has rank at most $20$, while $H^2$ has rank $22$ [@Huy16, Chapter 1, §§3.2–3.3, (3.1)–(3.3)]. This exhibits the obstruction to that interpretation; it does not substitute a zero-lattice, orthogonal-complement, or standard lattice-polarization functor for the source's proposed construction. |
| N6–7 character kernel and $\mu_n$ | Take the kernel of the induced character and state the finite-image condition. | A finite subgroup of $\CCstar$ is cyclic. No finiteness assertion is imposed on arbitrary geometric actions, and no Siegel-disk example is added. |
| N7 geometric action | Restore $\rho\colon G \too \Aut\qty{X}$. | The prior $G \too \Orth\qty{L}$ representation, marking-equivariance equation, eigenspace domain, and centralizer are different data and are removed. |
| U10 GAGA fibre/cofibre | Keep the annotated sequence at the complex point and the vertical family analytification assignment. | The pointwise proper-object statement is supported by [@Huy16, Chapter 1, §3.1]; the prior family counterexample and graph-ideal proof are removed. |
| U12–13 section and stable-pair construction | Restore the general section, forgetful map, factorization questions, common-base divisor diagram, and log-line assignment before the K3 example. | These remain the requested constructions/questions, including the SLC refinement. A rational section on an unspecified dense open does not replace the source's section problem. |
| U13 weighted rational curves | Define the weighted sum first, with its original stacked index. Interpret $p_g\qty{C} = 0$ componentwise on the normalization. | The cited rational-curve convention allows reducible divisors whose components normalize to $\PP^1$ [@AE23b, §10A, Definition 10.1]. No generic unweighted definition replaces it. |
| U13 abbreviated virtual class | Use the reduced virtual class in the same multiplicity formula. | [@AE23b, §10A, Definition 10.6 and Proposition 10.7]. No obstruction-theory or specialization exposition is added. |
| U13 reciprocal/product/eta inconsistency | Retain $\bqty{q^d}\inverseof{\Delta\qty{q}}$, correct the product and eta exponents to reciprocals, and retain $\Delta = \Sum \tau\qty{m}q^m$. | [@AE23b, §10A, Theorem 10.2]. The prior numerical coefficient examples and extra genus-index convention are removed. |

The local justfile continues to invoke the shared article recipe, template, bibliography, macros, and TikZ vocabulary. The two figures devoted only to added chamber and semifan theory are removed. The handwritten quadric sketch is reconstructed with its original annotations. Additional `.tikz` inputs hold complete defining displays when their internal diagrams must stay inside a comprehension; they do not redefine the underlying functors.

Citation check: the elliptic quotient now cites [@Hai14a, arXiv:0812.1803v3 (25 March 2014), Definition 3.12, Theorem 3.18, and Appendix B]. Those passages were read in that version. The earlier citation [@Sil09, Chapter VI, §5] did not support the asserted moduli-stack identification and has been removed from this occurrence. The new item was added through Zotero’s deduplicating identifier import and is exported as `Hai14a`; the generated bibliography was not hand edited.

The first article build exposed a case-insensitive bibliography-key collision between the newly imported elliptic source and the existing `HAI14` entry. The new item’s native Zotero `citationKey` is now `Hai14a`; its original arXiv metadata is retained. The generated export and manuscript citation use that key. The existing entry was not renamed.

### Restorations identified by the independent source comparison

The first independent reading found five source units that the replacement still lost. These have been restored at their defining or comparison occurrences:

| Source | Restored unit |
|---|---|
| N4 | The named $\mcm_{\Kthree}^\alg$ locus, with its three displayed characterizations by algebraicity, an integral Kähler class, and a positive integral $\qty{1,1}$-class. |
| U8 | The definition $F_L^\alg \definedas \leftquotient{\Orth\qty{L}}{\fullpd{L}^\alg}$, used in the algebraic period square. |
| U10 | The nonalgebraic-family comprehension's fibrewise condition $\mck_{X_t} \intersect H^2\qty{X_t;\ZZ} = \varnothing$. The adjective “nonalgebraic” had replaced the defining occurrence. |
| U2 | The diagram connecting the rank-two period domain both to $\mfH^1$ and to $\B \Hodge\qty{T,1,\qty{1,1}}$. |
| U6 | The proposed fixed-degree comparison $F_{\Kthree,2d}^\alg \rationalmap \halfpd{L_{2d}}$, with its marking issue. After analytification, a primitive marking of the family's local system gives the displayed period map on the base. A change of marking changes each period by an element of $\Orth\qty{L_{2d}}$, so the unmarked period determines its orbit. The original comparison is retained as the marking problem, rather than silently replaced by the later coproduct of arithmetic quotients. |

The same reading exposed the two inconsistent assertions addressed in the U6 and N6 rows above, and the previously unreported change of positivity domain in U2. The correction record now distinguishes these from omissions introduced by the author.
