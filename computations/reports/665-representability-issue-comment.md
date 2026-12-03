Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## Work unit `research-665-presented-family-representability`

Native run `2533d663`. The Isom sheaves of the presented stack and the representability of
its morphism to $[V^\circ/\widetilde G]$ are decided by `thm:presented-family-representability`
on `writing/coble/heegner-report/coble-heegner-research-report/direct-coble-geometry.md`.
The answer is negative where the inertia is nontrivial, and the inertia is computed exactly.

1. **Presentation and descent.** $V^\circ\times_{\mathcal P}V^\circ\cong\widetilde G\times V^\circ$
   with the arrows of `lem:direct-presented-quotient(2)`, so $q:V^\circ\to\mathcal P$ is an fppf
   atlas, in particular representable; a $\widetilde G$-equivariant family corresponds to an
   object over $\mathcal P$, unique up to unique isomorphism, so the universal family descends.
2. **Isom sheaves.** For $T$-points $f,f'$ of $V^\circ$,
   $\underline{\mathrm{Isom}}_{\mathcal P}(f,f')(T')=\{(g,t)\in\widetilde G(T'):f'=t^2(g\cdot f)\}$
   and $\underline{\mathrm{Aut}}_{\mathcal P}(f)=\mathrm{Stab}_{\widetilde G}(f)$: exactly the
   arrow sheaves of `lem:direct-presented-quotient(2)`. These are the presented stack's Isom
   sheaves, not the automorphism sheaf of the geometric tuples, which stays open.
3. **Not representable.** At a geometric point of the open subset of
   `lem:direct-presented-quotient(5)` the stabiliser is $(\mathbb Z/2)^2$, so the fibre of the
   morphism over the corresponding object has that inertia; an algebraic space has trivial
   inertia, so the morphism is not representable and no scheme-level family over $\mathcal P$
   carries the presented data.
4. **The total family's inertia.** Trivial at a general point of $\mathfrak X$; $\mu_2$, the deck
   involution, at the general point of the ramification curve $R$; and $\langle(\tau,1)\rangle$
   at the general point of the exceptional conic family $E$, since $\iota_\Co$ fixes $E$ and
   $\iota_{\mathrm{dP}}$ moves it. So $\mathfrak X\to\mathcal P$ is representable off $R\cup E$
   and not at those curves.
5. **Consequence.** Representability fails globally, with obstruction exactly the displayed
   inertia; the deck rigidification of `lem:direct-presented-quotient(4)` removes the $\mu_2$
   along $R$ and leaves the $\langle(\tau,1)\rangle$ along $E$.

`prob:B21`, `rmk:direct-coverage-scope`, `writing/open-questions.md` and the report's status row
now record this as decided and keep the geometric automorphism sheaf open.

Checks: `docs_check --source` 45 findings, all pre-existing, none on a touched page; one-page
render through the isolated `docs-lint` path: `Output created`, no Pandoc diagnostic.

Still open in research#665: the automorphism sheaf of the geometric tuples; the intrinsic
essential image and 2-fibres over arbitrary bases with descent of $j$ and $c$; the descent of
$h$ to the Coble quotient and the quotient family; the larger fppf comparison; the excluded-wall
replacement construction. Independent review is required; nothing here is self-certified.
