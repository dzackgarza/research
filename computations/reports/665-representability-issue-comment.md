Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-presented-family-representability`: representability proved

Native run `2533d663`. `thm:presented-family-representability` now records the positive
conclusion. Accepted parts are kept: the fppf presentation
$V^\circ\times_{\mathcal P}V^\circ\cong\widetilde G\times V^\circ$, the descent of the universal
family, and the presented-stack Isom sheaves
$\underline{\mathrm{Isom}}_{\mathcal P}(f,f')(T')=\{(g,t)\in\widetilde G(T'):f'=t^2(g\cdot f)\}$
with $\underline{\mathrm{Aut}}_{\mathcal P}(f)=\mathrm{Stab}_{\widetilde G}(f)$.

**Target and arrows.** $\mathfrak F$ is the stack of the tuple families of items 1–4 of
`thm:presented-universal-family`, with the covering-$g$ arrows of its item 6; $\Phi:\mathcal P\to\mathfrak F$
is that item's morphism, and $\mathfrak X,\widehat{\mathfrak X}\to\mathcal P$ are the descended total
families. $\mathfrak F$ is an algebraic stack: its objects are smooth projective families with a
finite degree-two map to $Y\times T$ and fixed discrete data, a bounded moduli problem, so Artin
applies.

**Faithfulness over an arbitrary base.** If the induced automorphism of the tuple is the identity,
then the induced automorphism of $Y\times T$ is the identity because $q_T$ is finite surjective, so
$g=\mathrm{id}$; and on the odd invertible summand the automorphism is multiplication by $t^{-1}$, so
$t=1$. Hence two arrows with the same image coincide: $\Phi$ is faithful on fibre categories. No
geometric-fibre restriction is used.

**Representability.** By `stacks-04Y5` and `stacks-04YY` a morphism of algebraic stacks faithful on
fibre categories is representable by algebraic spaces; so $\Phi$ is representable. Full
faithfulness is stronger than the criterion needs and is not claimed.

**The fibre products, corrected.** The computed group is the automorphism group of $(f,\mathrm{id})$
in $\Spec\mathbb C\times_{\Phi(f),\mathfrak F,\Phi}\mathcal P$, not in $\mathcal P\times_\mathfrak F\mathcal P$,
where an automorphism is a pair of arrows with equal images.

**Descended total families.** For $Z\to\mathcal P$ descended from a scheme family $\mathcal Z\to V^\circ$,
the pullback along the atlas is $\mathcal Z$ itself, a scheme, and representability is fppf-local on
the target; so $\mathfrak X\to\mathcal P$ and $\widehat{\mathfrak X}\to\mathcal P$ are representable by
schemes.

**Still open here.** The Isom comparison with all isomorphisms of tuples, i.e. the automorphism
sheaf of the geometric tuples; representability does not need it. The deck-action facts on the
exceptional divisor are retained as source-inertia statements, not as obstructions.

Scope documents (`prob:B21`, `rmk:direct-coverage-scope`, `writing/open-questions.md`, the report's
status row) state the positive conclusion and keep the automorphism sheaf open.

Checks: `docs_check --source` 45 findings, all pre-existing, none on a touched page; one-page
render through the isolated `docs-lint` path: `Output created`, no Pandoc diagnostic.

Open in research#665: the geometric automorphism sheaves; the intrinsic essential image and
2-fibres over arbitrary bases with descent of $j$ and $c$; the descent of $h$ to the Coble quotient
and the quotient family; the larger fppf comparison; the excluded-wall replacement construction.
