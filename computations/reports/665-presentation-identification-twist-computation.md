# research-665: the two-torsion base twist, computed on real objects

Run `66ee7d70`, work unit `research-665-presentation-identification`, continuing after the verified
correction of the resolved fixed-curve type (genus 8). This is a computation on actual tuples, not a
new invariant. Its conclusion is that the nominated two-torsion base twist does **not** produce a
counterexample to essential surjectivity: it produces two different genuine tuples, each presented,
rather than two presentations of one underlying family. The relative presentation question remains
open and is stated at the end.

## The objects

Let $S=\Spec\CC[u,u^{-1}]$ and $f\in\CC[x,y]$ a $\tau$-invariant $(4,4)$ section with its single
node at the fixed corner $(0,0)$, for instance the generic $f$ of @lem:direct-presented-quotient(5).
Let $Y=\PP^1\times\PP^1\times S$, with $L=\omega_Y^{-1}=\OO(2,2)$ and with $p:Y\to S$. Consider the
algebras
$$A_+=\OO[z]/(z^2-f),\qquad A_u=\OO[z]/(z^2-uf).$$
Each describes a double cover $X_\pm\to Y$, with the branch section of the second multiplied by the
unit $u$. Both are *genuine objects of `def:resolved-coble-cover-tuple`*: every clause is checked
below.

**Numerical clauses.** In each case $h_S$ is the descended class of @prop:relative-class-descends,
$h=q^*h_S$, with $q^*$ injective on the relative Picard sheaf by the argument of
@thm:atlas-inputs-for-the-presented-locus(1). Because $u$ is a unit of $\OO_S$, the two classes have
the same fibre values: the degree-two projection formula gives $h_S^2=h^2/2$ and $h^2=4$ as in
@thm:presented-universal-family(4), so $h_S^2=2$ on every geometric fibre, $h_S\cdot K_{S_b}=0$, and
$h$ is nef and big with $h\cdot E_b=0$ where $E=\Fix(\iota)$.

**Finite locally free degree two and Cartier loci.** The cover algebras are locally free of rank two
over $\OO_Y$ with $\OO_Y\oplus L^{-1}$, with the anti-invariant summand $L^{-1}$ and the trace map
$(1+\iota)/2$ projecting onto the unit summand, so the quotient is flat of degree two and the fixed
loci are relative effective Cartier divisors.

**Involutions and type.** $\iota$ is the covering deck involution, $j$ the deck of the del Pezzo
cover ($\tau$ lifted to $L=\omega_Y^{-1}$ with local sign $+1$), and they commute; $j$ acts by $-1$
on the two-form. The resolved fixed curve $R_X=\widetilde B$ is connected smooth of genus $8$ with
$[R_X]=2h-E$, $[R_X]^2=14$ and $R_X\cdot E=2$ as computed in the previous correction.

**Contraction.** On each geometric fibre the minimal resolution of the one ordinary double point at
the corner is $E$ only, an $A_1$ point and an isomorphism elsewhere, by the same local model
$(u,y,t)\mapsto(u^2,y,t)$ as @prop:presented-quotient-family(1); $c$ is equivariant for both
involutions and $h=c^*A$ for the relatively ample class from the relative section ring of $h$.

So **no clause breaks**: the twist completes to genuine objects.

## The point on which it fails to be a counterexample

The two families would give a counterexample only if they were two presentations of *the same*
underlying family, one having no global identification. They are not the same family. An algebra
isomorphism
$$\sigma:A_u\longrightarrow A_+,\qquad z\longmapsto a+bz,\quad a,b\in\OO_S,$$
would satisfy $(a+bz)^2\equiv uf$ in $A_+$, that is $a^2+b^2f+2abz\equiv uf$, hence
$$2ab=0,\qquad a^2+b^2f=uf.$$
If $a=0$ this says $b^2=u$, and the units of $\CC[u,u^{-1}]$ are exactly the $a_0u^m$ with
$a_0\in\CC^\times$, $m\in\ZZ$: every square of a unit has even exponent, whereas $u$ has exponent
one. If $b=0$ it says $a^2=uf$, which fails for a generic $(4,4)$ section $f$, which is not of the
form $a_0u^{-1}$ times a square of a Laurent polynomial in two variables. So no $\sigma$ exists over
$S$, and $A_+\not\cong A_u$ as $\OO_S$-algebras. At every geometric point of $S$ the unit $u$ is a
square in the algebraically closed residue field, so the two are isomorphic there: this is the same
reasoning that already showed the deck-marked covers are not identified over $S$ while being
identified pointwise.

Hence the twist is an instance of the gerbe phenomenon (nontrivial 2-fibres of the presented tower),
**not** a candidate for essential surjectivity to fail. Each of $A_+$ and $A_u$ *is* presented, by
definition, and the obstruction is that they are distinct objects, not that either fails to be one.

## What remains open

Nothing in this computation decides essential surjectivity of $\mathcal P\to\mathfrak F_{\mathrm{all}}$
over an arbitrary locally Noetherian base. The remaining obligations, unchanged and stated without a
new invariant:

1. fppf-local identification of the quotient $Y=X^\sharp/\langle j\rangle$ with the constant
   $\PP^1\times\PP^1$ over the base, with $-K_Y=B/2$ relatively ample and the even Picard data of
   `thm:B24` used where its labelled hypotheses hold (a degree-eight del Pezzo with an even Picard
   lattice gives $\PP^1\times\PP^1$ and not $\mathbb F_1$), or the precise failure of that
   identification;
2. identification of the induced involution with the standard $\tau$, of branch divisor and odd
   eigensheaf with $\omega_Y^{-1}$ and an invariant $(4,4)$ section with all base twists and
   ramification matching;
3. the unique node at a $\tau$-fixed corner with the other three corners off the branch, in local
   equations with base-change behaviour;
4. the comparison isomorphisms, cocycle and effective descent for that data;
5. smoothness of the candidate map, kept distinct, and no substitution of pointwise reconstruction,
   minimality or a coarse quotient for it.

## Checks

`python3 scripts/docs_check.py --source` on this revision is in the same sorted state as the base
worktree (no finding on any page of this unit), and the focused one-page render of
`direct-coble-geometry.md` still exits 0 with
`docs-terms: 1482 term forms; 42 references verified`. No page text changed.
