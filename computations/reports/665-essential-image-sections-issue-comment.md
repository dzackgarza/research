Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-arbitrary-base-essential-image`: the section criterion, and the two bases it decides

Native run `200c3024`. New `prop:enriched-essential-image-sections`, on the moduli-functors page.

**The criterion.** For $Y\in\mathcal K_2(B)$ over a locally Noetherian complex base let
$\mathcal J_Y$ be the stack in groupoids of pairs $(j,c)$ with the four properties of
`def:resolved-coble-cover-tuple` on the fibres of $Y$, natural in the base — the fibre category of
$F$ over $Y$. Then $Y$ lies in the essential image of $F$ exactly when $\mathcal J_Y$ has a section,
and the objects of $\mathfrak R_2$ over $Y$ are those sections.

**Necessary condition.** A section restricts to a section at every geometric point, so every geometric
fibre must have period in $O$; outside that locus every fibre category is empty, by
`prop:enriched-forgetful-two-fibres(1)` with `thm:direct-projective-essential-image(1)`. Nothing is
transferred from periods outside $O$.

**Local existence plus descent.** Over an fppf cover $B'\to B$ an object descends exactly when it
carries a descent datum, an isomorphism $\mathrm{pr}_1^*\xi'\to\mathrm{pr}_2^*\xi'$ over
$B'\times_BB'$ with the cocycle on the triple product. Such a datum is a section of the Isom sheaf of
those two object-sections — a *morphism* between object-sections, not a further object-section — and
$\mathfrak R_2$ is an fppf stack by its definition, so the datum is effective. This is the correct
Isom-sheaf formulation of descent of *isomorphisms*.

**Two bases decided.** (a) $B=\operatorname{Spec}\mathbb C$: exactly the objects of period in $O$.
(b) Constant families $Y=Y_0\times B$: a section exists iff one exists at the point, by restriction
and by pullback, so the essential image there is exactly the period locus and $\mathcal J_Y$ is
nonempty exactly when the period of $Y_0$ lies in $O$. It is not claimed that $\mathcal J_Y$ is then
equivalent to the complex-point fibre: a section over $B$ need not be constant.

**What is missing.** No object is produced even fppf-locally over a non-constant family: what is
missing is a natural assignment of $(j,c)$ to families with period in $O$, i.e. a supply of local
objects. The essential image on a general base is therefore asserted neither to be the whole period
locus nor to be smaller, and the induced 2-fibres there are open. No gerbe-hood, atlas, full
Isom-class comparison, quotient descent, larger fppf comparison or excluded-wall statement is
inferred.

`prob:B21`, `rmk:direct-coverage-scope`, the report status row and `open-questions.md` point at the
new proposition and say which part is decided.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting; both touched pages render with `Output created` and no Pandoc diagnostic.
