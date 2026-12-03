# Recorded review of the adapted-model reduction

The incoming review attributes the bounded proofs to members
`m3`, `m4`, `m6`, `m7` and `m8` of `smx738il0`, and their
independent reading to the orchestrator. It records that the
submitted Type II note was changed only by removing a
printed-page parenthetical before that review was accepted.
The integration corrections below change its mathematical
argument; they are source repairs, not a new independent
review or a rerun of the saved computations.

## Direct family and ampleness

The source results @prop:local-operators,
@prop:del-pezzo-type-on-the-resolution,
@prop:tuple-of-the-construction,
@prop:det-saturation-del-pezzo and @lem:face-at-H identify
the genus-eight ramification curve \(R\), the rational
covering-fixed exceptional curve \(E\), and the unique
\(H\)-null curve. Pulling back the ramification class gives
\(R+cE=2H\); intersection with \(E\) gives \(c=1\).
Thus \(R=2H-E\), with the positivity and invariant types
stated in [canonical-fixed-divisors.md](canonical-fixed-divisors.md).

The ramification choices for the two involutions are
\(E\) and \(R\), respectively. Simultaneous realization
of their ordered pair in one divisor-\(\lambda\) family
remains required for that recognizability route.

## Integral periods and the ample chamber

The rational eigenspace ranks remain \((11,7)\) and
\((3,15)\). The earlier review inferred anti-invariance
from the restrictions \(\psi(S)\subset D[2]\) and
\(\psi(S_{\rm dP})\subset D[2]\). Those restrictions
alone do not account for integral gluing.

The corrected proof in
[arc-chamber-compatibility.md](arc-chamber-compatibility.md)
uses
\[
 \psi\circ g=-\psi
 \quad\Longleftrightarrow\quad
 \psi((1+g)\Lambda)=0
\]
and proves \((1+j)\Lambda\subseteq(1+\iota)\Lambda\)
in the actual reflected marking. Thus the original
implication is retained on every component of the
character group.

The root hyperplanes \(d^2=-2,\ d\cdot A=0\) obstruct
the \(A\)-ample chamber in @thm:B24. The marked arc,
its full period map and descent cocycle still require
comparison with the one-involution smoothing. Additional
equatorial \((-2)\)-curves can obstruct regularity on
that smoothing [@AET23, proof of Theorem 6.35].

## Full-lattice primitivity and fixed-curve specialization

The primitivity argument survives: if
\(\lambda=k\mu+c\eta\), then \(N_0=kM\) with \(M\)
integral on the full lattice. Its restriction has
content two, forcing \(k=2\). Unimodular gluing would
then make the half-transvection discriminant-trivial,
contrary to its nonzero \(E_8(2)\) discriminant component.
For the actual algebraic logarithm \(mN_0\),
[@AE23, Theorem 3.13] gives \(m\) double curves.

The earlier review's exclusion of component exchange
omitted the minus sign on the overlap term of
Mayer–Vietoris. With exchange,
\(g|_I=-g_D^*\), so a translation on \(D\) is compatible
with \(g|_I=-1\). The example in
[@AEGS25, Proposition 4.8 and Example 4.16] realizes this
case with empty fixed locus.

The repaired proposition in
[typeii-central-constraint.md](typeii-central-constraint.md)
uses the actual fixed curves of genera \(0\) and \(8\).
Their horizontal fixed-surface closures are regular,
proper and flat. Reversal across the middle edge would
make the entire central fibre \(2D\); its Euler
characteristic is zero, forcing generic genus one.
Adjacent components therefore cannot be exchanged.
On preserved double curves the residue character is
\(-1\), giving four fixed points. The literal fixed
divisors consequently avoid every stratum on a supplied
common regular model. Existence with their relative
nefness remains required.

## The product section and the prescribed boundary

The finite \(G\)-orbit of selected stratum points
makes the product-section argument valid. Relative
generation gives surjective central evaluations,
and a section outside their finitely many kernels
has an invariant tensor product nonzero at every
selected point.

Its class is a positive multiple of \(B_\kappa\);
its effective generic boundary need not be that
multiple of \(R+\kappa E\). The marked surface and
the separate \(R,E\) labels remain, while comparison
with the prescribed stable pair is required.
The construction preserves the supplied \(mN_0\).
The ramified prescribed-section construction of
[@AET23, Theorem 3.14 and Claim 3.15] is a separate
construction.

## Crepant choices and retained computation

On \(xy=uv\), the involution interchanges
\((x,u)\) and \((x,v)\). On the \((x,u)\)-resolution,
the pullback of \((x,v)\) is a height-two
nonprincipal ideal in a smooth chart. This prevents
a regular lift to that resolution; the other
resolution is symmetric. The vertex of \(xy=uv\)
itself is singular, contrary to the earlier review's
description of its local ring as regular.
The complete chart argument is in
[crepant-chamber-obstruction.md](crepant-chamber-obstruction.md).

The incoming record reports that
`verify_adapted_reduction.py` was run with
`python3 -u` and finally exited zero after
coordinate, sign and rectangular-solve corrections.
That arithmetic output is retained unchanged.
No tests, checkers, builds or renders were run
during the integration repairs.

## Integral representative and realization requirements

For a supplied algebraic generic Horikawa cover,
the valuation normalization
\[
 F=t^vf,\qquad
 w=t^{(\delta-v)/2}z,\qquad
 w^2=t^\delta f,\qquad f(0)\ne0
\]
is over the same field. It extends the two actions
and gives trivial relative dualizing sheaf by
double-cover adjunction. Its logarithm remains
\(mN_0\); the analytic contact-one arc has a
separate formal or algebraic realization
requirement. Odd \(\delta\) is centrally
nonreduced. Even \(\delta\) leaves regularity,
reduced-SNC modification and simultaneous
equivariant choices to be established.

The split-square test was not an identification
of this generic cover. Neither the incoming
review nor these source corrections constructs
the common regular nef Kulikov model. The full
adapted/dlt realization, stable-root purity and
comparison, quotient/conductor formula, stable
contraction and component gluing remain required
by [problem.md](../problem.md).

## Kulikov existence and branch specialization

The incoming direction `d5` review attributes the criterion to member
`m2`. It corrects the appeal to [@AE23, Theorem 3.2]: existence over
the original trait for an algebraic K3 surface with unipotent monodromy
uses [@HT17, Theorem 35]. The current statement records the exact
condition \(M\mid e\), where \(M\) is the order of the semisimple part
and \(t=s^e\). For the actual algebraic family, \(M=1\) and the
logarithm is \(mN_0\). This criterion concerns existence of a model;
it does not define log smoothness for an unspecified completion.

The generic branch node extends to a section by properness of \(Y_A\).
The identities \(f=f_x=f_y=0\) along it imply \(f_t=0\).
They do not make the entire relative singular locus finite or keep the
special Hessian nondegenerate. Blowing up the section preserves the
relative dualizing class: the ambient codimension-three blow-up has
discrepancy \(2\), and the hypersurface has multiplicity \(2\).
The example \(f=x^2+t^2y^2+y^4\) leaves the singular chart
\(v^2-u^2-t^2-y^2=0\) after this blow-up. Smoothness requires further
analysis of the actual special branch data.

If \(C_0\) is reduced and all its singularities have multiplicity two,
Weierstrass preparation gives central surface germs \(uv=y^r\).
Together with the generic \(A_1\) point, these satisfy the hypotheses
of [@Art74, Theorem 2]. A finite extension gives a smooth proper
simultaneous resolution as an algebraic space, so the full monodromy
has finite order. For \(\delta=1\), the quadratic extension first gives
the normalized model \(v^2=f(s^2)\), to which the same argument applies.
This does not determine the least base-change exponent or a projective
simultaneous resolution [@LM18, proof of Proposition 3.1].

The incoming review also cited
[Kerr–Laza–Saito, introduction and Corollary 1](https://doi.org/10.14231/AG-2022-014)
for the relation between simultaneous resolution and semisimple
monodromy. Corollary 1 inherits Theorem 3's hypothesis that the total
space outside the central fibre is smooth. The contracted cover is
singular along its generic node, so direct application would require
a resolution first. The complete finite-order argument now uses Artin's
theorem on the whole proper family. A general deformation of an \(A_{r-1}\)
point need not have the single-parameter form \(uv=y^r+h(t)\);
Coxeter-power and reflection-power calculations apply to the stated
special normal forms.

Consequently, the actual nonzero \(mN_0\) forces a nonreduced \(C_0\)
or a point of multiplicity at least three. Neither condition is
sufficient for the prescribed simultaneous regular nef realization.
The actual coefficients, singularities and parity remain to be
determined. The analytic contact-one realization, the two labelled
divisors, stable-root comparison, full quotient/conductor formula and
component gluing remain required.

The incoming `verify_kummer_criterion.py` output records a zero exit
for local normal forms, reflection powers, deck descent and
intersection identities. It is retained unchanged. These source
repairs have not been independently reviewed, and no test, checker,
build or render was run during them.
