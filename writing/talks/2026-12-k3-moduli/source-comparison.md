# Comparison with the handwritten sources

The manuscript at revision `0b29425aeb4af85857334714f5c7643bcdeb2ce2` does not preserve the sources' defining constructions and mathematical organization. The losses include explicit functor signatures, aligned assignments, stacked predicates, vertices and arrows inside definitions, named objects, and diagrams that relate several moduli problems at once. Several replacements also change the defining data.

This comparison reads the two handwritten PDFs against the entire current `main.md` and all seven TikZ inputs. It does not edit the manuscript or adjudicate the handwritten mathematics.

- **N** means *Notes on 12-8-26.pdf*, pages 1–7.
- **U** means *Untitled (1).pdf*, physical pages 1–13, counting the blank cover.
- Destination line numbers refer to `main.md` at the revision above.

The rule for preserving definitions and their data is `SOURCE001–002` and `SOURCE007` in the source-fidelity skill; accounting for omitted units is `SOURCE011–012`. The mathematical-writing policy's “Form is content” paragraph requires complete map declarations and treats a display as a structural unit. Each finding below identifies the relevant rule more specifically.

## Defining displays and constructions

### 1. Typed functors became formulas for their values

The sources repeatedly give a domain, codomain and aligned assignment as one definition. The destination repeatedly substitutes `F(T)=...` and leaves some of the categorical data in prose or implicit.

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
F_{K3}^{\mathrm{an}}:\operatorname{An}_{\mathbb C}
&\longrightarrow \operatorname{Grpd}_{\infty},\\
T&\longmapsto
\left\{
\left.
\begin{matrix}
X\\ \downarrow\\ T
\end{matrix}
\ \right|\
\begin{matrix}
\text{proper, holomorphic, smooth}\\
X_s\text{ diffeomorphic to a K3}
\end{matrix}
\right\}.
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
[J]\longmapsto H^{2,0}(M,J).
$$

The destination instead gives a family-level cohomology morphism at lines 505–510 and describes descent to Teichmüller space in prose at lines 716–725. It does not retain those two complete defining displays. N3's inclusion of the identity component of the diffeomorphism group into a period fibre is not displayed either.

U9 similarly writes the stalk pairing with its full assignment

$$
\alpha\otimes\beta\longmapsto\int_X\alpha\smile\beta.
$$

The destination has the integral pairing inline at line 479 and a cup–trace construction at lines 590–597. It does not retain the source's typed stalk map and aligned assignment.

The problem is not absence of all period or pairing mathematics. The specifically declared maps were replaced by related constructions.

**Rules:** `SOURCE011`; “Form is content.”

### 5. Total constructions were replaced by values at a test object

U4 and U11 assemble the universal family using relative representables indexed over the classifying object/category of elements. U12 assembles relative Cartier divisors over `El(BF_C)`, beside the universal family over the same base.

The destination uses

$$
\mathcal E(T)
=\int_{x\in F(T)}
\operatorname{Map}_{/T}(T,X_x)
$$

at lines 89–96 and

$$
\operatorname{CDiv}_{\pi}(T)
=\int_{u\in\mathcal M_{\mathcal V}(T)}
\operatorname{CDiv}(X_u/T)
$$

at lines 1034–1045.

The relative section and divisor data remain. What disappears is the source's definition of the total objects through representables and the category of elements, together with their common-base vertical arrangement. The universal-family Cartesian square is still present in `figures/universal-family.tikz`; that square does not replace the missing defining displays.

**Rules:** `SOURCE002`, `SOURCE011`.

## Changed or omitted defining data

### 6. The Hodge functor's varying inputs and groupoid-valued declaration disappeared

N3 writes

$$
\operatorname{Hodge}:
\operatorname{Lat}_{\mathbb Z}
\times\mathbb N\times\mathbb N^\infty
\longrightarrow\operatorname{Grpd}_\infty
$$

and specifies its assigned object through the decomposition and four numbered conditions.

Lines 339–370 instead fix a lattice, weight and vector, define a decomposition space, and add that transport by isometries makes the construction functorial. This does not retain the declared functor with all its varying inputs and codomain.

There is a distinction between the two sources that the synthesis also fails to preserve explicitly: U4 calls Hodge a Griffiths period domain and defines its arithmetic quotient. The quotient `B Hodge` is therefore **not an invention**. The failure is to adopt that parameter-space presentation while dropping N3's full functor declaration and treating the result as a preservation of both formulations.

**Rules:** `SOURCE001` on synthesis, `SOURCE002`, `SOURCE007`.

### 7. The flag construction lost an equality, a named space and specified arrows

U2 writes the filtration as an actual chain of partial direct sums, with underbraces naming the successive terms. It states the orthogonal-complement equality

$$
F_p^\perp=F_{n-p-1}
$$

and presents the real orbit of a chosen reference flag inside the compact dual and then inside the flag variety:

$$
D_L
=G(\mathbb R)\cdot F_\bullet^\circ
\subseteq G(\mathbb C)/P
\subseteq \operatorname{Flag}_{\mathbf a}(L_{\mathbb C}).
$$

Lines 375–406 replace the chain by a formula for a partial sum, replace the equality of subspaces by the pairing-vanishing condition
$B(F_p,F_{w-p-1})=0$, and discuss flags and orbits in prose. The named flag variety and the displayed final inclusion are absent.

U4's period comparison also has a vertical arrow from the Hodge object to that flag space. That arrow is absent. Recoverability of the orthogonal-complement equality from other hypotheses is not retention of the equality the source stated.

**Rules:** `SOURCE007`, `SOURCE011`; “Form is content.”

### 8. The Kähler-cone definition was deleted

U7 defines $\mathcal K_J^{(X)}$ in an almost-complex setting using a stacked comprehension: closedness, $J$-invariance, and positivity on $(u,Ju)$ for every nonzero $u$. It then writes its inclusion in the relevant $(1,1)$ space.

At line 657 the destination merely names $\mathcal K_X$ as the Kähler cone. The defining comprehension, its explicit dependence on $J$, and the almost-complex setting are absent.

This is a deleted definition, not a shorter rendering of the same definition.

**Rules:** `SOURCE002`, `SOURCE007`, `SOURCE011`.

### 9. The algebraic complex-structure and Teichmüller loci were defined by a different route

U7 defines the algebraic complex-structure locus by intersection of the cone with rational cohomology; N5 defines the algebraic Teichmüller locus directly by intersection with integral cohomology.

Lines 747–758 instead define $\mathcal J_{K3}^{\mathrm{alg}}$ by “is projective” and then define its Teichmüller quotient. The cone-intersection characterization appears later at lines 770–779.

The two source definitions and their chosen integral/rational formulations are not preserved as the definitions. A later equivalence does not restore their defining role.

The nonalgebraic family functor from U10 survives with its every-fibre predicate at lines 812–820, but is renamed “everywhere-nonprojective” and its symbol is changed. The named $\mathbb D_L^{\mathrm{nonalg}}$ from U8 is replaced by a set-difference expression.

**Rules:** `SOURCE001–002`, `SOURCE007`.

### 10. The complex-structure definition changes its ambient object

U6 places $J$ in $\operatorname{End}(H^0(T_M))$ and gives stacked conditions, including a displayed complex-manifold isomorphism condition. Lines 700–705 place it in $\Gamma(\operatorname{End}TM)$ and replace that condition by “is a K3 surface with the chosen orientation.”

This changes the written ambient expression and the predicate, in addition to flattening the display and renaming $\mathcal J(M)$ to $\mathcal J_{K3}(M)$. The handwriting alone does not justify deciding whether its reference K3 notation fixes one complex structure or names the K3 type. The comparison therefore records the change without assigning the source a further interpretation.

**Rule:** `SOURCE007`.

### 11. Primitive cohomology lost its kernel construction

N4 and U5 define primitive cohomology through cup product:

$$
\operatorname{Prim}_hH^2
:=
\ker\!\left(
h\smile-:H^2\longrightarrow H^4
\right).
$$

Lines 844–850 begin instead with $T_{2d}=h^\perp$, under the assumption that $h$ is primitive and ample. The original kernel map is absent. The named lattice $L_{2d}$ becomes $T_{2d}$, and $L_{K3}$ becomes $\Lambda$.

The subsequent integral-gluing proposition addresses a separate statement. It does not recover the missing definition through the cup-product map.

**Rules:** `SOURCE002`, `SOURCE007`, `SOURCE011`.

### 12. The lattice-decoration definition lost its internal diagram

N6 puts the family and a lattice diagram inside the assigned object of $F_{\mathcal C,S}$. The diagram contains $S_T$, a reference-lattice vertex $L_T$, its vertical identification with the cohomology sheaf, and the Picard/$c_1$ comparison with a question attached to the proposed lift.

Lines 565–585 replace that diagram by an integral of primitive bilinear embeddings. They then introduce a separate full-marking functor. Lines 601–608 give a separate triangular Picard-lift question.

The reference-lattice vertex and its displayed relation to cohomology are no longer in the definition. The original one-piece construction has become three differently organized constructions. This finding does not assume an additional global trivialization beyond what the handwriting explicitly states.

**Rules:** `SOURCE002`, `SOURCE007`, `SOURCE011`.

### 13. Recovery by the identity of the full lattice was replaced by the zero lattice

N6 writes the recovery of $F_{\mathcal C}$ from the full-lattice construction, with the annotation “by id on $L_X$.”

Lines 575–585 instead state that $S=0$ recovers $F_{\mathcal V}$ and treat the full reference lattice through a separately named marking functor.

The source's identity specialization has no counterpart. The zero-lattice specialization answers a different question. Calling it a conventional or equivalent reconstruction does not preserve the stated construction.

**Rules:** `SOURCE002`, `SOURCE007`.

### 14. A marking as a global section of a sheaf became an unspecified Isom integrand

U9 explicitly gives

$$
\mu\in H^0\!\left(
\underline{\operatorname{Isom}}_{\mathrm{Bil}}
(R^2f_*\underline{\mathbb Z}_X,\underline L_S)
\right)
$$

and labels it a section of the marking sheaf. It also defines the base-dependent group sheaf $O(L)_S=\underline{\operatorname{Aut}}(L_S)$.

Lines 578–585 use an $\operatorname{Isom}_{\mathrm{Bil}}$ integrand. Lines 613–629 discuss the marking sheaf and its torsor, but the defining display no longer distinguishes that sheaf from its global sections. The explicit base-dependent automorphism-sheaf definition is also absent.

The current marking-torsor square is present. The missing unit is the sheaf/global-section construction that precedes it.

**Rules:** `SOURCE002`, `SOURCE011`.

### 15. The polarized functor and its forgetful fibre were replaced and separated

N5 defines $F_{K3,2d}^{\mathrm{alg}}$ using the family together with a relative Picard datum $\lambda$, then places the fibrewise ampleness, primitivity and degree conditions beside it. It displays the forgetful map from the degree coproduct and identifies its fibre with the ample primitive Picard choices.

Lines 875–905 instead introduce $F_{K3,2d}^{\mathrm{line}}$, an integral of actual line-bundle-stack objects, followed by scalar rigidification and a $\mathbb G_m$-gerbe. The fibre is discussed for a fixed-degree object; the coproduct later has a statement about its image on complex points. The source's named coproduct map and displayed fibre are not retained as one construction.

U3 already uses a Picard mapping stack. Thus the claim is not that line bundles or the Picard stack were invented, nor that the meaning of N5's $\operatorname{Pic}$ can be settled from typography alone. The definite changes are the missing source functor, replacement defining display, added rigidification, and separation of the map–fibre relationship.

**Rules:** `SOURCE001–002`, `SOURCE007`, `SOURCE011`.

### 16. The group-action functors disappeared, and rho acquired a different target

N7 names $F_{K3,\chi}$ and then develops the “Better” construction $F_{K3,\rho}$ with

$$
\rho:G\longrightarrow\operatorname{Aut}(X).
$$

Neither functor name survives. Lines 969–1003 rename the geometric action $a$ and use $\rho$ for

$$
\rho:G\longrightarrow O(\Lambda),
$$

with a full marking and a conjugacy equation.

An action on the surface and a prescribed representation on its cohomology are different displayed data. The source's progression from character data to geometric-action data has become a progression to a marked lattice representation.

**Rules:** `SOURCE002`, `SOURCE007`, `SOURCE011`.

## Diagrams and the direction of the exposition

### 17. The three-level Upshot and the period/quotient squares are absent

N5's “Upshot” puts the analytic, algebraic, and polarized problems in three vertically related rows. Its comparison column contains the Teichmüller and arithmetic descriptions; the dimensions and unresolved quotient questions are attached to those rows.

U7–8 likewise put complex structures, Teichmüller quotients, periods, arithmetic quotients and algebraic inclusions into combined diagrams. They name the quotient targets $F_L$ and $F_L^{\mathrm{alg}}$.

The destination distributes this material across lines 687–810 and 875–946. None of the seven figure files reproduces these diagrams. The quotient targets under the source names are absent. The marking-torsor square is a different square.

This removes the simultaneous comparison that organized the argument. Listing related equations in separate sections does not retain which arrows, forgetful operations, loci and questions the source put together.

**Rules:** `SOURCE011`; “Form is content.”

### 18. The fibre–moduli–Hodge–cofiber diagram and the annotated analytification sequence were dismantled

U4 displays a single general period comparison from the fibre, through $BF_{\mathcal C}$ and its Hodge target, to the cofiber, with the vertical flag arrow. Lines 326–332 instead define a generic fibre and cofiber; the K3 period map appears later at lines 505–510. The source diagram is absent.

U10 gives a separate analytification sequence at the complex point, with the GAGA fibre, the complex-structure quotient descriptions under the middle terms, and the explicit cofiber expression involving the nonalgebraic locus. The current family-level analytification sequence at lines 759–765 remains, and the GAGA fibre appears at lines 309–321. But the assembled annotations and the expression
$*\sqcup F_{K3}^{\mathrm{nonalg}}(*)$ are absent.

The two source comparisons concern different maps. Their generic fibre/cofiber formulas do not replace either source display.

**Rules:** `SOURCE007`, `SOURCE011`; “Form is content.”

### 19. The geometric cone sketch was replaced by a different schematic figure

U8–9 gives a curved cone/tangent-plane picture, a rational-point annotation, and the continuation concerning a cone on $S^2\times S^{18}$ and saddle geometry.

Lines 523–539 develop a nonzero real-null-cone calculation. `figures/projective-locus.tikz` shows a rectangle crossed by three straight hyperplanes. The source's tangent planes, curved geometry and rational-point annotation are absent from that figure and not reconstructed in another one.

The destination's hyperplane-incidence figure illustrates one surviving formula. It does not preserve the source's geometric idea.

**Rule:** `SOURCE011`.

### 20. The general stable-pair construction was replaced by a specialized construction and a later question

U12 starts with the general $\mathcal M_{\mathcal C}$, defines a stable-pair quotient $\overline{\mathcal M}_{\mathcal C}^{R_{\mathcal C}}$, draws the forgetful map and its section, and states the resulting rigid embedding. This motivates the universal divisor construction and then the K3 example on U13.

The destination instead defines a fixed-degree K3 closure at lines 1342–1353. At lines 1462–1475 the general problem appears as an existence question. The general stable-pair quotient, its forgetful section, and the rigidity construction are not retained under their definitions.

The general effective ample divisor section itself is present at lines 1086–1091 and 1462–1467. The loss is the larger construction and its role as the reason for the example.

**Rules:** `SOURCE002`, `SOURCE007`, `SOURCE011`.

### 21. The general moduli object's definition and the weighted divisor's defining order changed

U12 writes $\mathcal M_{\mathcal C}$ as a quotient of objects in a class of schemes. The destination's setup at lines 59–95 uses a family stack of separated, flat, finitely presented derived algebraic spaces. The original general quotient is not retained as such. Derived families come from U3, but their presence there does not silently replace U12's definition or N4's ordinary family construction.

U13 starts the K3 example with the weighted divisor
$\sum n_C[C]$. Lines 1180–1189 first define an unweighted sum on a suitable dense open. The weighted definition returns at lines 1277–1289 as a specialization theorem, with rational image cycles as its index.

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
| N3 and U2, Hodge positivity | The two source formulas are different; the destination chooses a formula with $(-1)^{w(w-1)/2}i^{p-q}$ and a Weil-operator formulation, without retaining both source conventions | 339–363 |
| N4, relaxed-Hodge comparison | A displayed equivalence involving $BF_{K3}^{\mathrm{an}}$ and $\operatorname{Hodge}'$ becomes a period morphism to $B\operatorname{Hodge}'$ | 433–460, 505–510 |
| N2, mapping-class construction | The displayed cofiber construction becomes a slash quotient | 711–714 |
| U7, arithmetic quotient | The source's $O^+(L_{K3})$ in the analytic-K3 comparison becomes $O(\Lambda)$ | 691–698 |
| U3, Picard mapping object | $\operatorname{Map}_{\mathrm{dSt}}(X_T,B\mathbb G_m)$ becomes a relative mapping object in $\mathrm{dSt}/T$ with $B\mathbb G_{m,T}$ | 260–273 |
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
