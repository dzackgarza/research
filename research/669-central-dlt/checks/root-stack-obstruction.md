# The divisorial root-stack mechanism on the actual strict cover

## Outcome

The candidate root-stack step does **not** produce a reduced-SNC filling.  The
following is a coefficient-independent local calculation on the actual strict
model, not a replacement family.  It gives three mutually exclusive outcomes
for a symmetric root of the graph components:

* rooting only one component gives a chart exchanged by each of the two actual
  involutions, and its central fibre has multiplicity equal to the root order;
* rooting both components with even order has no commuting pair of root-chart
  lifts of the two involutions;
* rooting both components with odd order does have explicit commuting lifts,
  but the central fibre is nonreduced and the root chart is singular at the
  graph points.

Passing to the coarse space returns the original strict cover, so it neither
retains the stacky root nor repairs normal crossings.  Rooting the whole
central fibre instead is the chart $t=z^r$, i.e. precisely the forbidden
Kummer base change, and again makes the stack central fibre nonreduced.
Consequently no claim of a chamber, adapted section, or conductor comparison
is made below.

## 1. One regular local form containing all the strict charts

Let $s$ be the local expression of $\bar s$, so that
$\bar f_0=s^2$.  At $q_A=A'\cap e$ and $q_B=B'\cap e$ one has respectively
$$s=x^3Y^2,\qquad s=X^2y^3,$$
because the strict branch equations are $u^2=x^6Y^4$ and
$u^2=X^4y^6$.  Before the fixed-node blow-up the persistent point has
$s=x^2y^2$.  On a generic point of $A'$, $B'$, or $e$, the same formula has
$s=cz^d$ with $c$ a unit and $d=2$ or $3$.  These are all the graph strata;
$(s_0)=2A'+2B'+3e$ and its double is the literal central branch.

Since $\bar f-s^2$ vanishes at $t=0$, write locally
$$\bar f=s^2+t h,\qquad g_+=u-s,\qquad g_-=u+s.$$
The cover equation is exactly
$$t h=g_+g_-.\tag{1}$$
At a central graph point, $u=s=t=0$.  If $h$ is a unit, the total differential
of $u^2-s^2-th$ is $-h\,dt$, so the total space is regular there.  Equation
(1) also gives
$$t=h^{-1}g_+g_-,$$
and $g_+$ and $g_-$ cut out the two graph components as Cartier divisors on
this regular open.  Conversely, if $h$ vanishes at a graph point, the strict
total space is singular there; a standard divisor root stack cannot silently
assume unrestricted Cartier root data through such a point.  This case cannot
improve the regular-open counterexamples below.

The calculation uses no value of $h$ other than its being a unit on the
regular chart.  In particular it is not a specialization of the higher-order
coefficients of $F_M$.

## 2. Rooting one graph component: explicit central multiplicity

Root the Cartier divisor $D_+=\{g_+=0\}$ of order $r\ge2$.  On the root-chart
atlas put
$$a^r=g_+=u-s.$$
After eliminating $t$, the atlas has regular coordinates $(x,Y,a)$ and
$u=s+a^r$.  Moreover $g_-=a^r+2s$, so (1) becomes
$$\boxed{\quad t h=a^r(a^r+2s).\quad}\tag{2}$$
Thus $t=0$ has exponent $r$ on the rooted component.  At a generic point of
that component the second factor is a unit, so the central local ring already
has the nonreduced form $a^r=0$ with $a\ne0$.  This happens for every $r\ge2$
and on every graph line, independently of the singularities at their
intersection points.  Taking the underlying reduced central subscheme would
not be the central fibre of the flat family over the fixed trait.

This is not an ordinary blow-up and no discrepancy calculation is being used
to declare it crepant.  It is precisely a central-fibre multiplicity
obstruction of the root construction.

The two actual actions prevent choosing this one-sided chart as an invariant
object.  At $q_A$,
$$\iota_{\rm dP}=(x,Y,-u),\qquad \iota_{\rm Co}=(-x,Y,u),\qquad s=x^3Y^2,$$
and therefore
$$\begin{array}{c|cc}
 &g_+&g_-\\ \hline
 \iota_{\rm dP}&-g_-&-g_+\\
 \iota_{\rm Co}&g_-&g_+ .
\end{array}\tag{3}$$
Both involutions exchange $D_+$ and $D_-$.  They exchange the one-sided root
stack with the opposite root stack; neither preserves its root data.  The
chart at $q_B$ has the same formulas after exchanging the roles of the two
exponents.  The component-preserving product acts by
$(x,Y,u)\mapsto(-x,Y,-u)$ and sends $g_\pm$ to $-g_\pm$.

## 3. Rooting the two-component orbit

By (3), any root data stable under the group must root both components with
the same order.  Introduce
$$a^r=g_+,\qquad b^r=g_-.$$
Then the atlas satisfies
$$\boxed{\quad b^r-a^r=2s,\qquad th=a^rb^r.\quad}\tag{4}$$
The second equation again makes the central fibre nonreduced.  At $q_A$ the
first equation is
$$F=b^r-a^r-2x^3Y^2=0.$$
For every $r\ge2$, both $F$ and its Jacobian with respect to $(a,b,x,Y)$
vanish at $a=b=x=Y=0$.  Hence the root-both chart is itself singular there.
The same computation holds at $q_B$, at the original persistent point
($s=x^2y^2$), and along a generic graph line with $s=cz^d$, $d=2,3$.

There is also an exact even/odd action check.  A lift preserving the chosen
roots and squaring to the identity can be written at the graph point as
$$\widetilde D(a,b)=(\eta b,\eta^{-1}a),\quad \eta^r=-1,$$
$$\widetilde C(a,b)=(\zeta b,\zeta^{-1}a),\quad \zeta^r=1.$$
These induce the two rows of (3) on $(a^r,b^r)$.  Their two composites are
$$\widetilde D\widetilde C(a,b)
 =(\eta\zeta^{-1}a,\eta^{-1}\zeta b),\qquad
 \widetilde C\widetilde D(a,b)
 =(\zeta\eta^{-1}a,\zeta^{-1}\eta b).$$
Thus commutation requires $(\eta\zeta^{-1})^2=1$.  Since
$(\eta\zeta^{-1})^r=-1$, this is impossible for even $r$.  For odd $r$ it is
consistent: take $\eta=-1$ and $\zeta=1$.  The explicit actions are then
$$\widetilde\iota_{\rm dP}(a,b)=(-b,-a),\qquad
 \widetilde\iota_{\rm Co}(a,b)=(b,a),$$
which commute and are involutions.  This rules out dismissing the symmetric
root solely on group-theoretic grounds: odd roots really do admit the group.
They nevertheless fail regularity and central reducedness by (4).

Rooting the group-stable union $D_++D_-$ as one divisor does not avoid this.
On the strict cover that union is the central Cartier divisor $t=0$, and its
root chart has $z^r=t$.  This is a ramified base coordinate in disguise, not
a permitted same-trait construction.

## 4. Coarse passage and the effective fixed root

On a one-component root chart, $\mu_r$ acts only on $a$.  Its invariant ring
is obtained from $a^r=u-s$, so the coarse chart is exactly the original
strict-cover chart.  The same statement holds for the two-sided root using
$a^r=g_+$ and $b^r=g_-$.  Hence coarse passage returns
$$t h=(u-s)(u+s),$$
and on $t=0$ returns $u^2=s^2$, with its tangent graph components and literal
central multiplicities $4A'+4B'+6e$.  Coarsening therefore does not produce a
regular reduced-SNC model or a new discrepancy computation.

The failure does not discard the fixed-root closure.  Every root construction
above is an isomorphism over $K$, so the generic exceptional conic and its two
actual linearizations are unchanged.  Its effective flat closure is retained
on the stack/by its coarse closure; on the coarse strict model its central
algebra is still exactly
$$\mathcal O_{\mathbf P^1}\oplus\mathcal O_{\mathbf P^1}(-1)w,
 \qquad w^2=0,$$
with $\chi=1$, $\iota_{\rm Co}$ acting trivially and deck negating $w$.
On this unchanged coarse model $B_\kappa\cdot E=2(1-\kappa)>0$.  There is no
new polarizer or positive-degree theorem on a purported final chamber,
because no such chamber has been constructed.

## 5. Exact consequence for this direction

A divisorial root stack on the graph components cannot simultaneously supply
(a) regular root charts, (b) regular commuting extensions of both actual
involutions, and (c) a reduced central fibre.  The regular-open equations
(2)--(4) prove this before any global glue or adapted selection.  At points
where $h$ is not a unit, the assumed regular Cartier root data are not even
available without first resolving the strict cover; that preliminary
resolution is the unresolved non-root problem again.  The four-section
hypotheses are not met here, and applying the global-dlt or section-ring
results at this stage would be circular.

A further blow-up, flop, or crepant resolution could of course be attempted,
but it would be a different modification mechanism, not a successful root
stack construction.  The independently runnable `check_root_stack.py`
verifies the substitutions, action matrices, odd-order lifts, singular
Jacobian, and graph/root multiplicities above.
