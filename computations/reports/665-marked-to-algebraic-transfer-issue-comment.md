Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-marked-to-algebraic-transfer`: the marked analytic tuple algebraizes (repaired revision)

Native run `c449e772`. `prop:marked-tuple-algebraizes`, on the moduli-functors page. Two independent
adjudications are applied: 7404566239 (the quasi-finite / Zariski route is replaced by the
separated-unramified one, so **no finiteness of any automorphism group enters the algebraization**)
and 7405194407 (the families are **algebraic spaces**, so no projective-scheme representability is
assumed; the canonical line-bundle representative and the numbered contraction theorem are the ones
actually used). The null-locus and codimension-one defects of the earlier revisions are repaired.

**The result.** For $Y\in\mathcal K_2(B)$ over a finite type $\mathbb C$-scheme with a finite etale
marking cover $B'\to B$ and marked periods in $O$, the analytic tuple of `thm:B24`/`thm:B25` over
$B'^{\mathrm{an}}$ is the analytification of an **algebraic** tuple over $B'$ satisfying the four
clauses of `def:resolved-coble-cover-tuple`, and it descends to $Y$.

**The steps, as repaired after the review of `755d6818`.**

1. *The functor, as an algebraic space.* $X\to B'$ and $S\to B'$ are the smooth proper
   finite-presentation families of **algebraic spaces** of `def:coble-surface-family`, not projective
   schemes. So $\underline{\mathrm{Aut}}_{(q,\iota,h_S)}$ is a closed subfunctor of
   $\underline{\mathrm{Isom}}(X,X)\times\underline{\mathrm{Isom}}(S,S)$, and these are algebraic
   spaces locally of finite presentation and separated over $B'$: `[@stacks-0DPL]` gives
   $\mathit{Mor}_{B'}$ as an algebraic space locally of finite presentation under exactly these
   hypotheses, `[@stacks-0DPM]`/`[@stacks-0DPN]` its separatedness and local finite presentation, and
   `[@stacks-0DPP]` that Isom is open in it because the sources are proper. Nitsure's Theorem 5.23 is
   no longer used anywhere.
2. *The canonical representative and the $E$-only contraction.* $h_S$ has the canonical
   representative $L_{h_S}$ of `thm:coble-branch-normalized-picard`, and $L=q^*L_{h_S}$ represents
   $h$; this is what makes "$\mathcal M$ is trivial" a closed condition in the semicontinuity
   argument, and what supplies the section ring. The null locus of $h$ is exactly $E$, from
   $h^{\mathrm{an}}=(c^{\mathrm{an}})^*A^{\mathrm{an}}$ with $A^{\mathrm{an}}$ relatively ample.
   Applying the first step of the proof of `thm:coble-relative-degree-two-contraction`
   (Kawamata--Viehweg, basepoint-free, Proj, `[@stacks-0D4E]`, `[@stacks-01NJ]`) to $X$ and $L$
   gives $X^\sharp=\Proj_{B'}\bigoplus f_*L^m$, flat projective over $B'$, with section-ring
   morphism $c$, $c_*\mathcal O_X=\mathcal O_{X^\sharp}$ universally and $h=c^*A$; fibrewise it
   contracts exactly the null locus, i.e. $E_b$, to one $A_1$ point. It is not the branch-side
   $S\to Z$ contraction of that theorem, which also contracts the additional $h$-null ADE trees.
   Unramifiedness is the fibre criterion `[@stacks-02GF]` on $H^0(X_b,T_{X_b})=0$.
3. *The section is algebraic.* The analytic step is done on an fppf chart $\widetilde B\to B'$ over
   which $X$ and $S$ are projective schemes (`def:involution-stack`); there SGA 1, Expose XII,
   Proposition 2.4, Corollaire 2.6 and Proposition 3.1(ii), (viii), (ix) and `[@stacks-024T]` apply
   in the category of schemes. The analytic tuple and the analytification of the algebraic one over
   the chart have the same marked period map into the fine space $O$ of `thm:B24`, so they are
   isomorphic by a unique $\varphi$; SGA 1 then makes $\varphi j\varphi^{-1}$ algebraic. The
   descent to $B'$ uses a rigidity lemma proved in the text: two sections of a separated morphism
   with $\Omega^1=0$ agreeing at every $\mathbb C$-point agree (equalizer closed, dense
   $\mathbb C$-points, then formal unramifiedness across nilpotent thickenings). No finiteness of
   any automorphism group is used or claimed, and $\varphi$ itself descends by the uniqueness in
   the fine-moduli property.
4. *The contraction, the fixed locus and the cocycle.* The algebraic contraction is identified with
   the analytic one because both are categorical contractions of the same fibre map. $\Fix(j)$ is
   smooth by SGA 3, Expose XII, Corollaire 9.8, and of relative dimension one because at a fixed
   point the eigenvalues are $(1,-1)$; clause 4 follows from $j^*h=h$ and the intrinsic ramification
   divisor. The comparison Isom between the two pullbacks is algebraized by the same chart argument,
   is unramified because the tangent space at an isomorphism is $H^0(X_1,T_{X_1})=0$, and the
   cocycle is obtained by the same rigidity lemma; finite etale descent gives the tuple over $Y$.

**What is imported rather than proved.** Stacks 0DPL, 0DPM, 0DPN, 0DPP, 0D4E, 01NJ, 02GF, 024T,
0D1G; SGA 1, Expose XII, Propositions 2.4 and 3.1(ii), (viii), (ix) and Corollaires 2.3, 2.6; SGA 3,
Expose XII, Corollaire 9.8; the Kawamata--Viehweg and basepoint-free theorems, as already used in the
first step of the proof of `thm:coble-relative-degree-two-contraction`; and the fine-moduli property
of $O$ from `thm:B24`. Each is named by number, and its hypotheses are checked in the text. One step
is not a citation but a proof obligation discharged in the text: the rigidity lemma.

**Not claimed.** No finiteness of any automorphism group and no quasi-finiteness. The unmarked
$2$-fibres are not asserted contractible; the essential image and automorphism sheaves of
$\mathfrak F_{\mathrm{all}}$, fppf descent for $\mathcal J_Y$, the arrow-class comparison behind
$T(Y)$, the larger fppf comparison and the excluded walls remain open.

**Corrections to the previous revision**, recorded in
`computations/reports/665-marked-to-algebraic-transfer-defects.md`: the null locus is not $E$ by
bigness and nefness (the page's own exact-exceptional-configurations computation and
`def:coble-contracted-polarized-family` give further $h$-null ADE trees for bare $\mathcal K_2$
objects); relative codimension one needs the eigenvalue clause; and the closedness of $g_S^*h_S=h_S$
now uses the universal line bundle and upper semicontinuity rather than separatedness of the Picard
sheaf.

Checks, in `computations/reports/665-marked-to-algebraic-transfer-checks-run.txt`: `docs_check
--source` gives 45 findings, identical after sorting to a clean worktree at the base; the touched
page renders with `Output created`, no Pandoc diagnostic, no undefined macro, and all four Stacks
keys resolving.
