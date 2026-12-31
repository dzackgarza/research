# Square/square-class descent: a crepant chart and two exact failed normal forms

Write \(\mu N_0\) for the logarithm of the supplied algebraic family, with
\(\mu=m\) the full multiplier recorded in
[typeii-central-constraint.md](typeii-central-constraint.md).

## Status

This is **not** a Kulikov chamber and not a global modified model of the accepted
arc.  It is a computation of what the strict-square/square-class descent
actually does.  It gives:

1. the two possible global halvings of the stray exceptional class and their
   effect on the canonical class and root degree;
2. a concrete discrepancy criterion for the first crepant descent;
3. a regular, crepant, equivariant intermediate chart which is nevertheless
   not SNC; and
4. two explicit local normal forms, with checked non-unipotent monodromy,
   which obstruct that mechanism over the *same* parameter.

Consequently no global-dlt, stable-section-ring, conductor, or component
comparison is invoked below.  The examples test the modification mechanism;
they are not presented as replacements for the actual normalized arc or as a
nonexistence theorem for every higher-order choice.

The exact verifications are in `check_square_descent.py`.

## 1. The stray exceptional class cannot simply be halved

Write $S=\operatorname{Bl}_p(\mathbf P^1\times\mathbf P^1)$, with Picard basis
$H_1,H_2,e$, and put $H=H_1+H_2$.  Thus
$$A'=H_1-e,\qquad B'=H_2-e,\qquad -K_S=2H-e.$$
The strict square is governed by
$$D:=(s_0)=2A'+2B'+3e=2H-e.$$
Put $Q:=A'+B'+e=H-e$.  Direct arithmetic gives
$$\boxed{D=2Q+e,\qquad D-e=2Q,\qquad D+e=2H,\qquad Q+H=-K_S.}\tag{1.1}$$
The class $e$ is primitive: $2(aH_1+bH_2+ce)=e$ would require $2c=1$.
Therefore there is no square root of the stray class $e$ in $\operatorname{Pic}S$.

These identities do not authorize replacing the actual square root by either
natural half.  On the unchanged central base,
$$K_S+Q=-H,\qquad K_S+H=-Q,$$
whereas only $K_S+(Q+H)=0$.  In particular a literal double cover over the
unchanged $S$ with square root $Q$ or $H$ is not $K$-trivial.  Moreover
$$Q\cdot e=1,\qquad H\cdot e=0,\qquad(Q+H)\cdot e=1.$$
Thus the $D+e$ halving has zero residual base-root degree, unlike the actual
root $M_0=-K_S$.  The $D-e$ halving retains the number one but loses the
canonical-triviality identity.  Neither operation preserves, by itself, the
input algebra
$$\mathcal O_{\mathbf P^1}\oplus\mathcal O_{\mathbf P^1}(-1)w,
\qquad w^2=0,\qquad\chi=1.$$
They are class computations only, not an allowed deletion or negation of the
fixed-root closure.

## 2. What crepant square descent requires

Let $B$ be a regular relative threefold, let $X\to B$ be a double cover with
branch section $f\in H^0(B,L^{\otimes2})$, and suppose $K_B+L=0$.  Blow up a
regular codimension-two centre $Z\subset B$, with exceptional divisor $F$.
After subtracting an even square factor $F^2$ from the branch, the new square
root is $L'=\sigma^*L(-F)$.  The cover condition is
$$K_{B'}+L'=\sigma^*(K_B+L)+(1-1)F=0.\tag{2.1}$$
This operation is legitimate exactly when $\operatorname{mult}_F(f)\ge2$.
The even multiplicity visible in $f|_{t=0}$ is not sufficient: a term linear
in $t$ can make the total multiplicity along the centre equal to one.

More generally, for a weighted blowup with weights $(a,b)$ on transverse
coordinates $(t,x)$, the crepant correction requires
$$\operatorname{mult}_F(f)\ge2(a+b-1).\tag{2.2}$$
These formulas are discrepancy calculations on the base; none is an ordinary
blowup of a smooth point of the $K$-trivial cover.

For example, along a generic reduced graph curve write locally
$$f=x^{2m}+t\,h(t,x,y).$$
At the centre $Z=\{t=x=0\}$,
$$\operatorname{mult}_Zf=\min\{2m,1+\operatorname{mult}_Zh\}.$$
If $h$ is a unit, this is one, so (2.1) cannot be applied.  If $h\in(t,x)$,
the first correction is possible, and in the chart $t=xT$ it changes the
strict central term $x^{2m}$ to $x^{2m-2}$.  This is the real square/class
descent; merely writing the two graphs as $u=\pm x^m$ is not a modification.

## 3. The unit-jet obstruction at multiplicities two and three

The following exact local models test what happens in the first, unit, case:
$$X_m:\qquad u^2=x^{2m}+t,\qquad m=2\ \text{or}\ 3. \tag{3.1}$$
The additional variable $y$ is understood, as in the strict-cover charts.
The total space is regular because the $t$-derivative is $-1$, and its
relative dualizing sheaf is locally trivial.  The central fibre is reduced,
$$u^2-x^{2m}=(u-x^m)(u+x^m),$$
but the two graphs meet with multiplicity $m>1$.  The commuting regular signs
are
$$\iota_{\rm dP}=(x,y,u)\mapsto(x,y,-u),$$
$$\iota_{\rm Co}=\begin{cases}
 (-x,-y,-u),&m=2,\\[2pt]
 (-x,-y,u),&m=3.
\end{cases}$$
Both exchange the graph components.  These are local transverse models, not a
claim that the whole actual root scheme has this form.

### 3.1 No crepant weighted divisor correction

For (3.1), the multiplicity along a weighted $(t,x)$ blowup is
$$r=\min\{2mb,a\}.$$
If $a\le2mb$ and $r\ge2(a+b-1)$, then $a+2b\le2$, impossible for positive
integers.  If $a>2mb$, the right side exceeds $2a>2mb$, again impossible.
Hence (2.2) fails for every positive $a,b$.  In particular square descent
cannot rescue this normal form by an even divisor subtraction alone.

### 3.2 Non-unipotent monodromy

The smoothing in (3.1) is the standard smoothing of the transverse
$A_{2m-1}$ singularity.  Its Coxeter transformation $C_m$ satisfies
$$\begin{aligned}
m=2:&\quad \det(\lambda I-C_2)=(\lambda+1)(\lambda^2+1),
       &C_2^4=I,\\
m=3:&\quad \det(\lambda I-C_3)=(\lambda+1)(\lambda^2-\lambda+1)
          (\lambda^2+\lambda+1),\quad &C_3^6=I.
\end{aligned}\tag{3.2}$$
Neither transformation is unipotent.  The checker computes these matrices
from the root-lattice reflections and verifies their orders.  This is the
monodromy on the $(2m-1)$-dimensional vanishing cohomology of the transverse
$A_{2m-1}$ smoothing; no compact-fibre period spectrum is being substituted
for it.  A proper regular reduced-SNC model over the same trait would have
unipotent cohomological monodromy.  Thus this local unit germ is not made
semistable by a sign choice or a square-class label.  Any such germ postulated
on the actual arc would conflict with the required same-trait semistable
objective; it cannot be silently assumed away.

## 4. A compatible next term gives a crepant modification, but a $D_4$ triple curve

To test the case in which even subtraction is possible, use the
involution-compatible local branch
$$f=x^4y^4+t\,xy.\tag{4.1}$$
This is a mechanism test, not a substitution for the unknown higher terms of
the accepted arc.  At $p$ one has $f=f_x=f_y=0$ and
$$\det\operatorname{Hess}(f)|_p=-t^2,$$
so the displayed quadratic term is a persistent nondegenerate node for
$t\ne0$.  The central equation is still $x^4y^4$, and $\tau(x,y)=(-x,-y)$
preserves (4.1).

Work near $A'\setminus e$, where $y$ is a unit.  Blow up $\{t=x=0\}$ on the
base, set $t=xT$, subtract $x^2$ from the branch, and put
$$v=\frac{u}{xy^2}.$$
Then
$$v^2=x^2+\frac{T}{y^3},\qquad
\boxed{t=x y^3(v^2-x^2)=y^3\,x(v-x)(v+x).}\tag{4.2}$$
The total space is regular in this chart, since $T$ is eliminated with
nonzero coefficient $y^{-3}$.  Formula (2.1) proves that the operation is
crepant.  The central scheme is reduced.  The two strict graph components are
$V_\pm=\{v=\pm x\}$, and there is a new component $W=\{x=0\}$.

The input actions lift precisely to
$$\iota_{\rm dP}(x,y,T,v)=(x,y,T,-v),\qquad
 \iota_{\rm Co}(x,y,T,v)=(-x,-y,-T,v).\tag{4.3}$$
Equivalently, after eliminating $T$, they are $(x,y,-v)$ and $(-x,-y,v)$.
They preserve (4.2), commute, preserve $W$, and exchange $V_+$ and $V_-$.
Thus this is a substantive regular crepant reduced intermediate modification,
not just an algebraic sign manipulation.

### 4.1 Why it is not an SNC chamber

All three components meet along the curve
$$\Gamma=\{x=v=0\}.$$
But
$$(v+x)-(v-x)=2x,$$
so the normal Jacobian of $(x,v-x,v+x)$ has rank two, not three.  In a slice
transverse to $\Gamma$, the central equation is
$$t=x(v-x)(v+x),$$
three concurrent lines, i.e. transverse $D_4$.  This chart must therefore not
be counted as finished.

The smooth centre $\Gamma$ has codimension two in the total threefold.  Its
ordinary blowup has canonical discrepancy $+1$ and is not crepant.  Since $t$
has transverse order three at a generic point of $\Gamma$, that blowup also
introduces a vertical exceptional fibre multiplicity three; it does not solve
reducedness either.

Finally, the $D_4$ Coxeter check gives
$$\det(\lambda I-C_{D_4})=(\lambda+1)^2(\lambda^2-\lambda+1),
\qquad C_{D_4}^6=I,\tag{4.4}$$
so this residual smoothing also has non-unipotent monodromy.  A different
coordinate presentation of the same local abstract family cannot turn this
into a same-trait semistable smoothing.  This certifies failure of the
single square-descent step for (4.1), not existence of a later Kulikov model.

For completeness, applying the original fixed-node modification to (4.1)
gives, in the chart $y=xY$, $z=xu$,
$$\overline f=x^6Y^4+tY.\tag{4.5}$$
At a generic point of $e$ (where $Y\ne0$) this has the unit-jet $m=3$ form of
Section 3 after absorbing units.  It therefore meets the second obstruction
at the fixed-root stratum.  The two failures are visible in the actual types
of local equations distinguished in the input; neither is inferred from a
period diagram.

## 5. Consequence for the actual normalized arc

The central identities $D=2Q+e$ and $u^2=s_0^2$ do not select a regular
reduced-SNC chamber.  The descent depends on the positive-order branch data:

* the leading section and valuation of $h$ along each of $A'$, $B'$, and $e$;
* the full leading terms at the two charts with central equations $x^6Y^4$
  and $X^4y^6$;
* the new stray branch sections and root classes after every permitted even
  subtraction; and
* the lifts of both actions in each new chart, followed by the actual fixed
  locus, not merely an exchange of component names.

The supplied exact same-$K$ normalization preserves the generic marked pair
and $\mu N_0$, but it does not list those post-clearing Laurent coefficients.
The computations above show why this is geometrically consequential, rather
than a request for another period-jet calculation.  They also rule out using
$Q$ or $H$ as a standalone replacement square root while declaring the root
and $K$-triviality retained.

Accordingly, this direction does not produce the requested global chamber.
It supplies an exact crepant intermediate construction and explicit checked
counterexamples to completing it by square/square-class descent alone.  A
continuation on the actual arc must use its higher-order equations at every
graph stratum and construct a different modification around the resulting
singular critical locus; no conductor or section-ring conclusion is drawn
before that chamber exists.
