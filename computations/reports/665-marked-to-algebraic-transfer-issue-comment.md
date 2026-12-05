Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-marked-to-algebraic-transfer`: the marked analytic tuple algebraizes (repaired revision)

Native run `c449e772`. `prop:marked-tuple-algebraizes`, on the moduli-functors page. Three
adjudications are applied: 7404566239 (separated-unramified sections replace the quasi-finite/Zariski
route, so **no finiteness of any automorphism group enters the algebraization**), 7405194407 (the
families are **algebraic spaces**, and the canonical line-bundle representative and the numbered
contraction theorem are the ones actually used), and 7405845369 (scheme representability is restored
**on the fppf chart**, the class condition is a Picard-space equalizer, the rigidity lemma's premise
is proved from the descended fine-moduli isomorphism, and the analytic contraction is derived before
being compared). The null-locus and codimension-one defects of the earlier revisions are repaired.

**The result.** For $Y\in\mathcal K_2(B)$ over a finite type $\mathbb C$-scheme with a finite etale
marking cover $B'\to B$ and marked periods in $O$, the analytic tuple of `thm:B24`/`thm:B25` over
$B'^{\mathrm{an}}$ is the analytification of an **algebraic** tuple over $B'$ satisfying the four
clauses of `def:resolved-coble-cover-tuple`, and it descends to $Y$.

**The steps, as repaired after the reviews of `755d6818` and `106561fc`.**

1. *The functor, as an algebraic space.* $X\to B'$ and $S\to B'$ are smooth proper
   finite-presentation families of algebraic spaces, so $\mathit{Mor}_{B'}$ and $\mathrm{Isom}$ are
   algebraic spaces over $B'$ by `[@stacks-0DPL]`, `[@stacks-0DPM]`, `[@stacks-0DPN]`,
   `[@stacks-0DPP]`. The condition $g_S^*h_S=h_S$, equivalently $g_X^*h=h$, is the preimage of the
   zero section under $g\mapsto g^*h-h$ into the relative Picard space: an algebraic space by
   `[@stacks-0D2C]`, separated over $B'$ by `[@stacks-0DNJ]` because the fibres are integral, with
   closed zero section by `[@stacks-03KP]`. So it is a closed subfunctor stable under arbitrary base
   change, not a closed set of points.
2. *The canonical representative and the $E$-only contraction.* $L_{h_S}$ from
   `thm:coble-branch-normalized-picard`, $L=q^*L_{h_S}$, the null locus exactly $E$, and the
   section-ring construction of the first step of the proof of
   `thm:coble-relative-degree-two-contraction`, over $B'$ as the Proj of a quasi-coherent graded
   algebra and on the chart as the ordinary scheme Proj. Unramifiedness is the fibre criterion
   `[@stacks-02GF]` on $H^0(X_b,T_{X_b})=0$.
3. *The section is algebraic, on the chart.* Over the fppf chart $\widetilde B\to B'$ the families
   are projective schemes over a locally Noetherian scheme, so the Hom scheme exists by Nitsure,
   *Construction of Hilbert and Quot Schemes*, Theorem 5.23, and Isom is an open subscheme of it by
   `[@stacks-0DPP]`; there SGA 1, Expose XII (Propositions 2.4, 3.1(ii), (viii), (ix), Corollaires
   2.3, 2.6) and `[@stacks-024T]` apply in the category of schemes. The unique marked isomorphism
   $\varphi$ descends to $B'^{\mathrm{an}}$ by the fine-moduli uniqueness of `thm:B24`, and that
   descended identity is what proves the geometric-point premise of the rigidity lemma: at a
   $\mathbb C$-point of $V=\widetilde B\times_{B'}\widetilde B$ the two pullback automorphisms have
   the same analytification, so their equalizer is a closed subscheme of the reduced K3 fibre
   containing every $\mathbb C$-point, hence the whole fibre; the rigidity lemma (separated
   $J/T$ with $\Omega^1=0$; equality on the reduction by density, then through every nilpotent
   thickening by the unramified lifting property), stated and proved in item 3, then gives the
   descent over $V$ and, applied on the triple product, the algebraic cocycle.
   The same conversion supplies the analytic-cocycle comparison before the algebraic one.
4. *The contraction, the fixed locus and the cocycle.* $Rc^{\mathrm{an}}_*\mathcal O=\mathcal O$ is
   proved universally as in step 4 of the proof of `thm:coble-relative-degree-two-contraction`
   (Tor-independent derived base change, bounded coherent cone of the unit, derived Nakayama, and
   the same after base change), so both contractions are categorical and coincide. SGA 3, Expose
   XII, Corollaire 9.8 is applied on the chart and descended: invertibility of the ideal by
   `[@stacks-04W8]`, flatness by `[@stacks-02L2]`. Clause 4 is unchanged.

**What is imported rather than proved.** Nitsure, Theorem 5.23 (on the chart); Stacks 0DPL,
0DPM, 0DPN, 0DPP, 0D24, 0D2C, 0DNJ, 03KP, 04W8, 02L2, 024T, 02GF, 0D4E, 01NJ, 0D1G; SGA 1, Expose
XII, Propositions 2.4 and 3.1(ii), (viii), (ix) and Corollaires 2.3, 2.6; SGA 3, Expose XII,
Corollaire 9.8; the Kawamata--Viehweg and basepoint-free theorems as used in the first step of the
proof of `thm:coble-relative-degree-two-contraction`; and the fine-moduli property of $O$ from
`thm:B24`. Each is named by number with its hypotheses checked in the text. The rigidity lemma is stated
and proved in item 3 of the proposition.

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
