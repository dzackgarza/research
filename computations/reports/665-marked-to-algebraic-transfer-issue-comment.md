Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-marked-to-algebraic-transfer`: the marked analytic tuple algebraizes (repaired revision)

Native run `c449e772`. `prop:marked-tuple-algebraizes`, on the moduli-functors page. The
adjudication in issue comment 7404566239 is applied: the quasi-finite / Zariski route is replaced by
the separated-unramified one, so **no finiteness of any automorphism group enters the
algebraization**, and the null-locus and codimension-one defects of the previous revision are
repaired.

**The result.** For $Y\in\mathcal K_2(B)$ over a finite type $\mathbb C$-scheme with a finite etale
marking cover $B'\to B$ and marked periods in $O$, the analytic tuple of `thm:B24`/`thm:B25` over
$B'^{\mathrm{an}}$ is the analytification of an **algebraic** tuple over $B'$ satisfying the four
clauses of `def:resolved-coble-cover-tuple`, and it descends to $Y$.

**The steps.**

1. *The functor* is the closed subfunctor $\underline{\mathrm{Aut}}_{(q,\iota,h_S)}$ of the product
   of the two relative Isom functors, cut out by $qg_X=g_Sq$, $g_X\iota=\iota g_X$ and
   $g_S^*h_S=h_S$. For projective flat finitely presented families over the noetherian base $B'$ the
   Hom scheme exists (Nitsure, *Construction of Hilbert and Quot Schemes*, Theorem 5.23), Isom is
   open in it [@stacks-0DPP], and it is separated and locally of finite presentation over $B'$
   [@stacks-0DPN]. The first two conditions are equalities of morphisms; the third is closed because
   over the Isom scheme of $S$ there is a universal line bundle, and $\mathcal M\cong\OO$ on a
   proper geometrically connected fibre exactly when $h^0(\mathcal M)\ge1$ and
   $h^0(\mathcal M^{-1})\ge1$, both closed by upper semicontinuity.
2. *The marked contraction, and unramifiedness.* The null locus of $h$ is exactly $E=\Fix(\iota)$,
   because clauses 2 and 3 of `def:resolved-coble-cover-tuple`, read on the analytic tuple, give
   $h^{\mathrm{an}}=(c^{\mathrm{an}})^*A^{\mathrm{an}}$ with $A^{\mathrm{an}}$ relatively ample and
   $c^{\mathrm{an}}$ an isomorphism off $E_b$, so $h\cdot D=A^{\mathrm{an}}\cdot c^{\mathrm{an}}_*D>0$
   for $D\not\subset E$ while $h\cdot E=0$. This is a property of the marked tuple: for a bare object
   of $\mathcal K_2$ the class is null also on the additional $h$-null ADE configurations of
   `def:coble-contracted-polarized-family`. The section-ring contraction of $h$ is therefore the
   $E$-only contraction, and it is identified with the analytic one intrinsically. Unramifiedness is
   the fibre criterion [@stacks-02GF] on $H^0(X_b,T_{X_b})=H^0(X_b,\Omega^1_{X_b})=0$; cover
   compatibility only restricts the tangent space. No finiteness is used or claimed.
3. *The section is algebraic.* A section of a separated unramified morphism is open and closed
   [@stacks-024T], in the analytic category by SGA 1, Expose XII, Proposition 3.1(ii) and (viii). By
   SGA 1, Expose XII, Proposition 2.4 and Corollaire 2.6 the connected components of $I$ and of
   $I^{\mathrm{an}}$ form the same partition, so the clopen image of the analytic section is a union
   of components, hence a clopen subscheme $C\subset I$; and $C\to B'$ is an isomorphism because its
   analytification is, by SGA 1, Expose XII, Proposition 3.1(ix). So $j$ is algebraic.
4. *The contraction* is the intrinsic one, so the equivariance and the identification with the
   analytic contraction are as stated; $h=c^*A$ with $A$ relatively ample.
5. *The fixed locus.* $\Fix(j)$ is smooth by SGA 3, Expose XII, Corollaire 9.8, and of relative
   dimension one because at a fixed point $j$ has eigenvalues $(1,-1)$ ($\det=-1$ by
   $j^*\omega=-\omega$); a smooth closed immersion of relative codimension one is a relative
   effective Cartier divisor flat over $B'$. Clause 4 follows from $j^*h=h$ with $q^*$ injective and
   from the intrinsic ramification divisor of the double cover.
6. *The comparison isomorphisms.* The same argument applies to the relative Isom functor between the
   two pullbacks over $B'\times_BB'$, with $(j,c)$-compatibility part of the data; it is unramified
   because the tangent space at an isomorphism is $H^0(X_1,T_{X_1})=0$. The analytic cocycle is
   algebraic because a morphism of $\mathbb C$-schemes locally of finite type is determined by its
   analytification (SGA 1, Expose XII, Corollaire 2.3, applied to the closed locus of agreement), and
   finite etale descent gives the tuple over $Y$.

**What is imported rather than proved.** Nitsure's Theorem 5.23; Stacks 0DPP, 0DPN, 02GF, 024T;
SGA 1, Expose XII, Proposition 2.4, Corollaires 2.3 and 2.6, Proposition 3.1(ii), (viii), (ix);
SGA 3, Expose XII, Corollaire 9.8; and the relative contraction theorem for a relatively $(-2)$-curve
with its section-ring description. Each is named by number, and its hypotheses are checked in the
text; none of them is in this corpus.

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
