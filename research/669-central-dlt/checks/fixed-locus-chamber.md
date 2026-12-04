# Exact fixed-locus obstruction for the strict cusp-245 graph chart

## Outcome and scope

The graph-separation equations obstruct adaptedness of the fixed-root
closure. They also exclude survival of the old graph valuations when the
supplied algebraic monodromy multiplier is odd:

1. The actual strict equation has a global factorization identity
   \(pq=tH\), where \(p=u-\bar s\), \(q=u+\bar s\), with the two actual
   involutions acting by
   \[
   \iota_{\rm Co}:(p,q)\mapsto(q,p),\qquad
   \iota_{\rm dP}:(p,q)\mapsto(-q,-p).
   \]
   On the entire exceptional root one has \(p=q=u\) and \(tH|_E=u^2\).
2. If a semistable separation uses these same two branch equations, the
   covering involution gives the exchanged-branch fixed-root chart
   \(t=a^2\) on its fixed surface.  The central support of that fixed
   surface is the entire double curve, so no effective divisor containing
   the fixed-root closure can be adapted there.
3. In a smooth, regular-action, reduced-SNC, \(K\)-trivial completion
   with logarithm \(\mu N_0\) and odd \(\mu\), neither original strict graph
   surface can survive as a central divisorial valuation. For even \(\mu\),
   interval reversal about a middle vertex remains possible, and this
   valuation argument does not settle survival of the old graph surfaces.
4. At a double-curve point of an admissible chamber, a pointwise-fixed
   horizontal divisor forces the local nonsymplectic fixed-surface normal
   form \((a,b,z)\mapsto(a,b,-z)\), \(t=ab\), not the exchanged form
   \((a,b,z)\mapsto(b,a,z)\), \(t=a^2\) on the fixed surface.

This is an equation-level failure of the graph-separation mechanism, not a
nonexistence theorem for the accepted family.

## 1. A global identity from the actual normalized representative

Use the same normalized fixed-node cover as in
`explicit-root-scheme.md` and `explicit-integral-representative.md`:
\[
 \mathfrak X=\underline{\operatorname{Spec}}_{\widetilde Y_R}
 (\mathcal O\oplus M^{-1}u),\qquad u^2=\bar f,
 \qquad \bar f_0=\bar s^2.
\]
Here \(\bar s=b^*(X_0^2Y_0^2)/\varepsilon\) is itself a section defined
over all of \(R\), not merely a central square root.  Define the unique
section \(H\) of \(M^{\otimes2}\) over \(R\) by
\[
 \boxed{\quad \bar f-\bar s^2=tH.\quad} \tag{1}
\]
No positive-order coefficient or valuation of \(H\) is guessed.  On the
strict double cover put
\[
 p=u-\bar s,\qquad q=u+\bar s.
\]
Then (1) gives the exact identity
\[
 \boxed{\quad pq=tH.\quad} \tag{2}
\]
The two central graph components are the \(t=p=0\) and \(t=q=0\)
specializations of the two old graph branches.

In the two fixed-node charts the equations are exactly
\[
 \begin{array}{c|c|c|c}
 \text{chart}&\bar f_0&\bar s&\text{exceptional coordinate}\\ \hline
 y=xY,\ z=xu&x^6Y^4&x^3Y^2&x\\
 x=Xy&X^4y^6&X^2y^3&y .
 \end{array} \tag{3}
\]
In particular, in the second chart the exceptional divisor is \(y=0\), not
\(X=0\).  Since \(\iota_{\rm Co}\) fixes \(u\) and negates \(\bar s\),
while deck fixes \(\bar s\) and negates \(u\), their actions on (2) are
\[
 \boxed{\quad \iota_{\rm Co}(p,q)=(q,p),\qquad
 \iota_{\rm dP}(p,q)=(-q,-p).\quad} \tag{4}
\]
Their product acts by \((p,q)\mapsto(-p,-q)\).  Thus covering and deck are
nonsymplectic and their product is symplectic, compatibly with the generic
action.  Formula (4) applies on both charts in (3): in the first
\(\iota_{\rm Co}(x,Y,u)=(-x,Y,u)\), and in the second
\(\iota_{\rm Co}(X,y,u)=(X,-y,u)\).

## 2. The exact fixed-root identity

The section \(\bar s\) vanishes on the full exceptional section-divisor:
in the charts (3) it contains \(x^3\), respectively \(y^3\).  Therefore on
the inverse-image root family \(E\) one has
\[
 p|_E=q|_E=u,\qquad \boxed{\quad tH|_E=u^2.\quad} \tag{5}
\]
This formula is valid without assuming \(H\) to be a unit.  Where \(H\) is
a unit it reads \(t=u^2/H\), and its central fibre on a fixed surface is a
double curve.  This is exactly the local meaning of the global central root
algebra
\[
 \operatorname{Spec}_{\mathbf P^1}
 (\mathcal O_{\mathbf P^1}\oplus\mathcal O_{\mathbf P^1}(-1)w),
 \qquad w^2=0.
\]
The covering action fixes \(p=q=u\) on \(E\); deck negates \(u\).  No
root-of-\(t\) coordinate and no reflection which negates an effective root
is introduced.

Equation (5) also shows why retaining the literal nonreduced root algebra
is not a neutral requirement in a semistable separation: an admissible
chamber may have to replace its scheme structure while retaining the flat
effective closure and its degree.

## 3. The failed semistable graph-separation chart

Consider the modification mechanism which tries to promote the two old
graph equations to independent normal-crossing coordinates.  Locally the
result would have the form
\[
 t=pq/H,\qquad D=\{p=q=t=0\},
\]
with a coordinate \(z\) along \(D\).  (If \(H\) is not a unit this is not
even the claimed regular semistable normal form; the no-go below is needed
only when that stronger situation is achieved.)  By (4), the covering
involution exchanges the two central branches.  At a fixed point on \(D\),
fixed-point linearization and nonsymplecticity give
\[
 \iota_{\rm Co}(p,q,z)=(q,p,z).
\]
Its fixed surface is \(p=q\), and on that surface (2) becomes
\[
 tH=p^2.
\]
Consequently its central fibre is supported on **all of** the local double
curve \(D\), with a square equation where \(H\) is a unit.  This is not an
abstract side-swap example: it is forced by the actual substitutions
\(p=u-\bar s\), \(q=u+\bar s\) and by the actual fixed-root equation (5).

For an entirely explicit unit-\(H\) counterexample to accepting this chart,
take
\[
 \mathfrak U=\operatorname{Spec}\mathbf C[p,q,z],\qquad t=pq,
\]
with the actions in (4) and with \(z\) fixed by all three.  Then
\(\mathfrak U\) is regular, its central fibre is reduced SNC, and its
logarithmic canonical form is trivial.  Nevertheless the covering-fixed
surface is \(p=q\), on which \(t=p^2\).  Its central fibre is
\(\operatorname{Spec}\mathbf C[p,z]/(p^2)\), supported on the whole double
curve.  Hence regularity, reduced SNC, \(K\)-triviality and regular commuting
actions have all been achieved locally, while the required effective
fixed-root closure makes adaptedness fail.  This isolates the failed
condition without pretending that this affine chart is a Kulikov completion.

If \(\mathcal E\) denotes the flat fixed-root closure and \(\mathcal P\) is
any effective divisor containing \(\mathcal E\), then in this chart
\(D\subset\operatorname{Supp}\mathcal P_0\).  Hence the requested
adaptedness cannot hold.  Choosing a different section cannot repair a
fixed-root closure which already contains the double curve; positivity of
\(B_\kappa\) is irrelevant to this support obstruction.

Deck gives the analogous formula
\(\iota_{\rm dP}(p,q,z)=(-q,-p,z)\).  Its product with covering is the
symplectic action \((-p,-q,z)\).  On
\(\Omega=dp/p\wedge dq/q\wedge dz\), covering and deck both have eigenvalue
\(-1\), and their product has eigenvalue \(+1\).  Thus residue signs alone
do not fix this chamber: the fixed-root support calculation is essential.

## 4. Graph valuations and the monodromy multiplier

The supplied algebraic family has logarithm \(\mu N_0\), with the full
multiplier \(\mu=m\) recorded in `typeii-central-constraint.md`. The
full-lattice primitivity of \(N_0\) gives \(\mu\) elliptic double curves
and \(\mu+1\) components in a Kulikov model
[@AE23, Theorem 3.13 and Proposition 3.3(3)]. The contact-one analytic
family has logarithm \(N_0\); its formal or algebraic realization over
its original trait remains a separate requirement.

The fixed-curve specialization in `typeii-central-constraint.md` excludes
exchange of adjacent components by either actual nonsymplectic involution.
It uses the fixed curves of genera \(0\) and \(8\): a reversal across the
middle edge would give a proper flat horizontal fixed surface with entire
central fibre \(2D\), forcing generic genus one. An automorphism of a
finite interval either fixes every vertex or reverses its order. When
\(\mu\) is odd, reversal exchanges the adjacent vertices of the middle
edge and is therefore excluded. Both involutions then preserve every
central component. When \(\mu\) is even, reversal about the middle vertex
is not excluded by this argument.

Suppose \(\mu\) is odd and the strict graph surface \(V_+\) survives as
a central divisorial valuation in such a final chamber. Its valuation
would belong to a final central component \(W\). The regular covering
action on both models induces
\[
 \iota_{\rm Co}(v_{V_+})=v_{V_-}.
\]
Preservation of \(W\) would instead fix \(v_{V_+}\). The distinct graph
components define distinct valuations, so this is a contradiction. The
same argument applies to \(V_-\). Thus
\[
 \boxed{\mu\text{ odd}\ \Longrightarrow\quad
 V_+,V_-\text{ do not survive as central divisorial valuations}.} \tag{6}
\]
For odd \(\mu\), a sequence retaining both strict transforms cannot be
the final chamber; both graph valuations must be contracted or replaced.
This includes any exact-\(N_0\) realization with \(\mu=1\).

For even \(\mu\), the action could exchange nonadjacent components under
middle-vertex reversal. Whether the old graph valuations can survive in a
proper regular model with both actions and the prescribed fixed root
therefore remains part of the original construction problem. The separate
negative-discrepancy argument in `log-crepant-flip-obstruction.md` still
excludes exclusively small \(K\)-trivial repairs for every \(\mu\).

## 5. Admissible fixed-surface normal forms

For completeness, here is the independent local check that any proposed
replacement chart must pass.  At a regular reduced-SNC double point, choose
coordinates \(t=ab\), with \(z\) along the double curve.  For a finite
involution fixing \(t\), the possible nonsymplectic tangent/fixed-locus
types are as follows after fixed-point linearization.

| branch action | action on \(z\) | fixed locus in the chart | central fixed support |
|---|---:|---|---|
| swap \(a,b\) | \(+1\) | surface \(a=b\), with \(t=a^2\) | whole double curve |
| preserve with normal signs \(++\) | \(-1\) | surface \(z=0\), with reduced central equation \(ab=0\) | transverse curves in the two components, not the double curve |
| preserve with normal signs \(--\) | \(-1\) | isolated central fixed point | no fixed surface through this point |

The logarithmic three-form is \((da/a)\wedge(db/b)\wedge dz\).  It has
eigenvalue \(-1\) in precisely the three displayed rows.  If the closure
of a horizontal pointwise-fixed divisor passes through a double-curve
point, the isolated row is excluded.  If that closure is not to contain
the double curve, the swapped row is also excluded.  Therefore only the
\(++,-\) preserved-branch row is admissible there.  Its fixed-surface
central fibre is reduced nodal \(ab=0\), showing explicitly the required
replacement of the old \(t=u^2/H\) root normal form.

This is a gluing test, not a claimed global construction.  No conductor or
component comparison is applied here, because no chamber satisfying it has
been produced.

## 6. Exact computation record

The companion script `verify_fixed_locus.py` independently checks both
polynomial charts, all three actions, the correct exceptional coordinate in
each chart, equation (5), and the fixed-locus table.  It does not read any
research file and makes no numerical approximation.

Run from this directory:

```sh
python3 verify_fixed_locus.py
```

The saved output is in `verify_fixed_locus.out`; the final line is
`ALL EXACT FIXED-LOCUS CHECKS PASSED`.
