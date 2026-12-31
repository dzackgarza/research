# Author-side defect report on `prop:marked-tuple-algebraizes`

Contribution under audit: `a0612b7595ab50744df6db322a2dc4541d5c3067` (on `main`).
Unit `research-665-marked-to-algebraic-transfer`, run `c449e772`, paused at `audit-contribution`.

This is **not** an independent review and it resolves nothing about the run: it is the author's own
reading of the proposition that is waiting for an independent non-author reviewer, recorded so that
that reader starts from the defects instead of rediscovering them. No page text has been changed by
this file, and no gate was moved.

All locators are at `a0612b7595`. No printed or PDF page numbers appear here; blocks are named by
label and line.

DM = `writing/coble/heegner-report/coble-heegner-research-report/direct-moduli-functors-arithmetic-groups-and-period-spaces.md`.
The proposition is DM:215-226, its proof DM:228-236.

## D1. DM:220, first sentence: the stated reason is a non sequitur, and the conclusion is false for a bare object of $\mathcal K_2$

Quoted (DM:220): "The relative $(-2)$-curve $E=\Fix(\iota)$ is exactly the set of curves contracted
by $h$, since $h\cdot E=0$ and $h$ is relatively big and nef."

$h\cdot E=0$ together with nefness and bigness does not make $E$ the whole null locus. The page
proves the opposite for the general member of the same problem: DM:308 ("It contracts the entire
branch and exactly the additional $h$-null ADE configurations"), DM:329 ("All the other null curves
are thus disjoint from $C$ and are $(-2)$-curves ... the additional trees contract to rational double
points"), and `def:coble-contracted-polarized-family` at DM:264, whose $\mathcal V_2$ admits further
Du Val singularities while $\mathcal V_2^{\mathrm{one}}$ does not (DM:345, "the sole-null-curve locus
for $\mathcal V_2^{\mathrm{one}}$"). In the K3-cover language: a $(-2)$-curve $D$ disjoint from $E$
with $h\cdot D=0$ is precisely the preimage of one of those ADE configurations, and it exists exactly
when the contracted model has the corresponding Du Val point. So the sentence as written is false for
a general $Y\in\mathcal K_2(B)$; what is true is that the *marked* tuple cannot lie over such a fibre.
The one-node hypothesis is already visible at DM:5 ("fix those data on the one-node open locus"), and
this is where it has to be spent.

Correct replacement, statement bullet 2, first sentence:

> The only curves contracted by $h$ are those in $E=\Fix(\iota)$: clause 3 of
> @def:resolved-coble-cover-tuple gives $h=c^*A$ with $A$ relatively ample and $c$ an isomorphism away
> from $E$, so a curve $D\not\subset E$ has $h\cdot D=A\cdot c_*D>0$, while $h\cdot E=0$. This is a
> property of the marked tuple and not of $Y$ alone: for a bare object of $\mathcal K_2$ the relative
> class is null also on the additional $h$-null ADE configurations of
> @def:coble-contracted-polarized-family, which is why the one-node locus is the only one carrying
> tuples.

Correct replacement, proof bullet 2, replacing the clause "Nefness and bigness of $h$ are
@thm:presented-universal-family(4) transported along $h=q^*h_S$; ...":

> Nefness and bigness of $h$ are @thm:presented-universal-family(4), and $h_b\cdot E_b=0$ is the same
> item as recorded in @prop:relative-class-descends(3). For a curve $D\not\subset E_b$, clauses 2 and
> 3 of @def:resolved-coble-cover-tuple read on the analytic fibre give
> $h_b^{\mathrm{an}}\cdot D^{\mathrm{an}}=A^{\mathrm{an}}\cdot c^{\mathrm{an}}_*D^{\mathrm{an}}>0$.
> The algebraic and analytic intersection numbers of an algebraic curve class with $h_b$ agree, and
> $c_1$ is injective on $\mathrm{Pic}(X_b)$ because $H^1(X_b,\OO)=0$, so an algebraic curve with
> $h_b\cdot D=0$ is contained in $E_b$. The contraction is then that of the relatively $(-2)$-curve
> $E$ and its section-ring description, which also gives relative ampleness of $A$.

The structure of the step is unchanged: the section-ring construction still produces $c$ and $A$, and
the analytic tuple supplies only the null-locus fact.

## D2. DM:220 and DM:230: quasi-finiteness rests on a finiteness claim that is asserted, not proved, and the reason given does not give it

Quoted (DM:220): "an automorphism fixing an ample class is bounded in the discrete group of lattice
isometries of the resolution, hence finite". Quoted (DM:230): "Boundedness of the automorphisms
fixing $A$ is that they fix a point of the ample cone, inside the discrete group of isometries of the
resolution's lattice."

Three separate problems.

1. Boundedness in a discrete group is not finiteness. The isometry group of the resolution lattice
   fixing a vector $h$ with $h^2>0$ is the orthogonal group of $h^\perp$, of signature $(2,19)$ here,
   and that group is infinite. Nothing in the displayed reason excludes an infinite subgroup of it.
2. "An automorphism fixing an ample class is finite" is false as a general principle, so it cannot be
   quoted as one: $\PP^1\times\PP^1$ with the class of $\OO(1,1)$ has the infinite group
   $\mathrm{PGL}_2\times\mathrm{PGL}_2$ of automorphisms fixing that class, and a cone over a curve
   has a positive-dimensional stabilizer of its hyperplane class. For a K3 the positive-dimensional
   case is excluded because $\mathrm{Aut}$ is discrete ($H^0(T_X)=0$), but discreteness is not
   finiteness either, and it is finiteness that is used.
3. What the next step needs is not merely discreteness. DM:221 applies Zariski's main theorem to a
   section of $\underline{\mathrm{Aut}}^{\mathrm{an}}_{(q,\iota,h_S)}\to B'^{\mathrm{an}}$ and then
   invokes algebraicity of clopen subsets. In the form used, that needs the morphism quasi-finite,
   that is of finite type with finite fibres; a countable infinite discrete fibre is locally
   quasi-finite but not of finite type, and a clopen subset of the analytification that picks out
   infinitely many isolated points is not produced by an algebraic clopen subscheme in the way the
   argument supposes. So the same finiteness is load-bearing for DM:221 as well as for quasi-finiteness.

What would discharge it: a finiteness statement for $\mathrm{Aut}(X_b,h_b)$ at a K3 fibre with $h_b$
big nef of square four and null locus exactly $E_b$. For $h_b$ ample this is standard, from proper
discontinuity of $\mathrm{Aut}(X_b)$ on the ample cone; here $h_b$ lies on a wall of that cone
($h_b\cdot E_b=0$ with $E_b$ effective), which the standard argument does not cover. I did not find
such a statement in the corpus, and I did not manufacture one: the defect is open, and it is the
reason this proposition should not be recorded as proved in its present form.

## D3. DM:223: relative codimension one needs one clause that is not there

SGA 3, Expose XII, Corollaire 9.8 gives that $\Fix(j)$ is smooth over $B'$. "Hence a regular closed
immersion of relative codimension one" does not follow from smoothness alone; the missing clause is
that the fixed locus has relative dimension one, and it comes from the antisymplectic condition:

> At a fixed point, $j$ is diagonalisable with eigenvalues $\pm1$; $j^*\omega=-\omega$ gives
> $\det(j^*\mid\wedge^2T^*)=-1$ there, so the eigenvalues are $(1,-1)$ and the fixed subscheme is
> smooth of relative dimension one.

This is closable in one sentence and is not a mathematical error in the conclusion.

## D4. DM:218 and DM:229: the closedness of $g_S^*h_S=h_S$ is true, but the reason given does not produce a closed subscheme

"Equality of two sections of a separated sheaf is a closed condition" is not by itself an argument
for a *closed subscheme of the Isom scheme*: separatedness of the relative Picard sheaf does not make
the preimage of a section under a morphism from a scheme representable. The statement is nevertheless
true, and the two-line proof is available and worth using:

> Over the Isom scheme $I$ there is a universal isomorphism, hence a line bundle $\mathcal M$ on
> $S_I$ restricting to $g^*h_S\otimes h_S^{-1}$ on the fibre over $g$. For a proper geometrically
> connected fibre $S_i$, $\mathcal M_i\cong\OO$ exactly when $h^0(\mathcal M_i)\ge1$ and
> $h^0(\mathcal M_i^{-1})\ge1$, and each of these is a closed condition on $I$ by upper semicontinuity
> of $h^0$.

## D5. The unit's issue comment and the page name different imports, and the comment's step 3 says something the page does not

`computations/reports/665-marked-to-algebraic-transfer-issue-comment.md` lists as imported "the
flatness criterion by constant Hilbert polynomial", which the page does not use (DM:223 uses SGA 3,
Expose XII, Corollaire 9.8), and describes the section in step 3 as "closed (separatedness)", which
is the sentence D2 above shows is not available. The comment should be brought into line with the
page before it is posted.

## What I read and did not find defective

- $h^2=4$, $h_S^2=h^2/2$ and the degree-two projection formula at DM:150 and DM:167 are consistent
  with @thm:presented-universal-family(4) and were not recomputed here.
- Steps 4 and 5's positive content (descent of $j$ through the contraction since $j$ preserves $E$;
  clause 4 from $j^*h=h$ with $q^*$ injective; the branch divisor as the image of the intrinsic
  ramification divisor) read correctly once D3 is supplied.
- Step 6: uniqueness of the comparison isomorphism from faithfulness on cohomology, and the cocycle
  over the triple product, are as stated; effectivity of the finite etale descent was read, not
  independently verified.

## What this file does not do

It does not edit the page, does not push anything, and does not unblock, align or close the run. D1
and D3-D5 are closable by the text quoted above; D2 is an open obligation with no proof in hand.

---

## Status after the independent adjudication (issue comment 7404566239)

The adjudication confirms D2 as raised, supplies a finite-fibre proof (positive Hodge plane, and
$P^\perp\cap h^\perp$ negative definite, with cohomological faithfulness from Huybrechts,
Chapter 15, §2.1, Proposition 2.1) and shows that **no finiteness is needed** for the algebraization:
a section of a separated unramified morphism is open and closed, and SGA 1, Exposé XII, compares
algebraic and analytic connected components and reflects the isomorphism property.

Accordingly this revision replaces the quasi-finite/Zariski step by the separated-unramified one, and
applies D1, D3 and D4 as written above. D2's finiteness claim is no longer asserted at all, not even
in the strengthened form. D5 was applied by rewriting the unit's issue comment to match the page.

---

## Status after the second review (issue comment 7405194407)

Confirmed and repaired: the representability step used projective-scheme hypotheses
(Nitsure, Theorem 5.23) that `def:coble-surface-family` and `def:involution-stack` do not supply,
since the families are smooth proper finite-presentation **algebraic spaces**, projective only fppf
locally. The step is replaced by the algebraic-space statements `[@stacks-0DPL]`, `[@stacks-0DPM]`,
`[@stacks-0DPN]`, `[@stacks-0DPP]`, whose hypotheses are checked, and the analytic step is moved to
an fppf chart where the families are projective schemes, so SGA 1, Exposé XII applies in the category
of schemes. The descent is a rigidity lemma proved in the text, not a finiteness claim.

Also confirmed and repaired: the semicontinuity argument now uses the canonical representative of
`thm:coble-branch-normalized-picard`, and the contraction is the section-ring construction of the
first step of the proof of `thm:coble-relative-degree-two-contraction`, with the null locus proved to
be exactly $E$ before it is applied, so that the $E$-only marked contraction is distinguished from
the branch-side $S\to Z$ contraction of that theorem.

What remains open in this unit, stated as such: unmarked $2$-fibres (the descended tuple keeps its
automorphisms), the essential image and automorphism sheaves of $\mathfrak F_{\mathrm{all}}$, fppf
descent for the complete $\mathcal J_Y$ data, the arrow-class comparison behind $T(Y)$, the larger
fppf comparison, and the excluded walls.

---

## Status after the third review (issue comment 7405845369)

Repaired: (1) Nitsure, Theorem 5.23, is restored **on the fppf chart only**, where the base is
locally Noetherian and the families are projective flat of finite presentation, and the chart's
Isom schemes are used for both $j$ and the comparison Isom; SGA 3, Exposé XII, Corollaire 9.8 is
applied on the chart and descended (ideal invertibility by `[@stacks-04W8]`, flatness by
`[@stacks-02L2]`). (2) The $h^0$ semicontinuity argument is deleted in favour of the preimage of the
zero section in the separated relative Picard space (`[@stacks-0D2C]`, `[@stacks-0DNJ]`,
`[@stacks-03KP]`). (3) The rigidity lemma's geometric-point premise is now proved from the descent of
$\varphi$ by fine-moduli uniqueness, then the closed equalizer on the reduced K3 fibre and the fibre schemes; the
analytic cocycle comparison is supplied by applying the same lemma on the triple product. (4) $Rc^{\mathrm{an}}_*\mathcal O=\mathcal O$
is derived universally as in step 4 of the proof of `thm:coble-relative-degree-two-contraction`
before the two contractions are identified.

Still open, unchanged: unmarked $2$-fibres, the essential image and automorphism sheaves of
$\mathfrak F_{\mathrm{all}}$, fppf descent for the complete $\mathcal J_Y$ data, the arrow-class
comparison behind $T(Y)$, the larger fppf comparison, and the excluded walls.
