Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## Work unit `research-665-presented-family-representability`, corrected

Native run `2533d663`. The previous version claimed that the presented family is not
representable, inferring it from the order-four stabiliser of `lem:direct-presented-quotient(5)`.
That inference is invalid and is withdrawn; `thm:presented-family-representability` now makes
the relative determination.

**Accepted and kept:** the fppf presentation $V^\circ\times_{\mathcal P}V^\circ\cong\widetilde G\times V^\circ$,
the descent of the universal family, and the Isom sheaves of the presented stack,
$\underline{\mathrm{Isom}}_{\mathcal P}(f,f')(T')=\{(g,t)\in\widetilde G(T'):f'=t^2(g\cdot f)\}$
with $\underline{\mathrm{Aut}}_{\mathcal P}(f)=\mathrm{Stab}_{\widetilde G}(f)$.

**The relative Isom sequence.** For a geometric point $f$, the automorphism group of $(f,\id)$ in
$\mathcal P\times_{\mathfrak F}\mathcal P$ is
$\ker(\mathrm{Stab}_{\widetilde G}(f)\to\Aut_{\mathfrak F}(\Phi(f)))$, the relative-Isom kernel of
Stacks `0CPJ` — not the source inertia.

**The kernel is trivial.** Each nonidentity element of the stabiliser acts faithfully on the
retained tuple: if $g\ne\id$, the isomorphism of tuples covers the nontrivial automorphism $g$ of
the fibre $Y\times\{f\}$; if $g=\id$ then $t^2f=f$ forces $t=\pm1$, and $t=-1$ acts by the deck
involution, whose fixed locus is the reduced ramification divisor $R$. So the fibre products have
trivial automorphism group at the presented points, and nothing here shows nonrepresentability.

**What representability now reduces to.** $\Phi$ is fully faithful at $f$ exactly when the
presented-stack Isom sheaf equals the Isom sheaf of the tuples, i.e. when the geometric tuples
carry no isomorphism beyond the $\widetilde G$-action of `thm:presented-universal-family(6)`. That
is the automorphism-sheaf obligation of `prob:B21`, so neither representability nor its failure is
decided here.

**Resolved versus singular.** $q_T:\mathcal X_T\to Y\times T$ is finite; $\widehat{\mathcal X}_T\to Y\times T$
is not finite along $E_T$, which $c_T$ contracts. The deck involution preserves the divisor $E_T$
but moves every point of $E_T\setminus R_T$, and at points of $R_T\cap E_T$ all four stabiliser
elements fix the point; so inertia of the presentation does not decide representability of
$\mathfrak X\to\mathcal P$ either.

`prob:B21`, `rmk:direct-coverage-scope`, `writing/open-questions.md` and the report's status row are
corrected: no global nonrepresentability and no "no scheme-level family" claim survives.

Checks: `docs_check --source` 45 findings, all pre-existing, none on a touched page (the two inline
Stacks URLs are now cited as `[@stacks-0CPJ]`); one-page render through the isolated `docs-lint`
path: `Output created`, no Pandoc diagnostic.

Still open in research#665: the automorphism sheaf of the geometric tuples (and with it full
faithfulness and representability); the intrinsic essential image and 2-fibres over arbitrary bases
with descent of $j$ and $c$; the descent of $h$ to the Coble quotient and the quotient family; the
larger fppf comparison; the excluded-wall replacement construction.
