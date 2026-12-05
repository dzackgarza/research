# An explicit same-$K$ diagonal-clearing representative of the accepted arc

Write \(\mu N_0\) for the logarithm of the supplied algebraic family, with
\(\mu=m\) the full multiplier recorded in
[typeii-central-constraint.md](typeii-central-constraint.md).

## Scope and result

Let $R=\mathbb C[[t]]$, $K=\mathbb C((t))$, and let
$\widehat X_K\to X^\sharp_K\to Y_K$ be the accepted resolved one-node
Horikawa cover.  It has the two commuting involutions, $H$ with $H^2=4$, the
pointwise-cover-fixed exceptional conic $E_K$, and the full marked monodromy
$G_0=\exp(\mu N_0)$ supplied by the accepted cusp-245 construction.

This note constructs another integral representative **of this same object**,
not a replacement K3 family.  In the new representative the central branch is
computed exactly.  Its only remaining numerical input is the order of one
specified nonzero coefficient of the actual branch section.  In the particular
$F(q)=1$ normalization used in `@prop:one-node-family`, that order is zero.

The result is:

* a finite, monotone diagonal $K$-coordinate change making the normalized
  central branch a constant times $X_0^4Y_0^4$;
* exact formulas $v=n$ and $\delta=n\bmod2$, where $n=\operatorname{ord}_t$
  of the coefficient at the chosen off-branch fixed corner;
* consequently $v=\delta=0$ if the actual cover section is supplied in the
  direct proposition's normalization $F(q)=1$;
* explicit central components and nonreduced intersection data for both
  parities;
* an equivariant crepant base-blowup representative with trivial relative
  dualizing sheaf, the centrally ample $B_\kappa$-extension, and flat root
  transport, all on the original trait.

If $F(q)=1$ was imposed only on the projective branch divisor, without keeping
track of the cover-coordinate square root, then it must not be used to set
$n=0$.  In that situation the general formula below, rather than a silent
quadratic twist, is the valid statement.  Thus the note also identifies the
precise remaining coefficient datum in the abstract-period presentation.

## 1. Exact hypotheses from the direct construction

The statements used from the source are narrow.

1. `@prop:one-node-family` concerns $\tau$-invariant $(4,4)$ sections with
   exactly one ordinary node at the fixed point $p$, no other singularity, and
   nondegenerate quadratic part there.  It puts these in a smooth proper
   equivariant family after blowing up the node section.  Its proof chooses a
   second $\tau$-fixed corner $q$ off the branch and normalizes its coefficient
   to one.  Both involutions and the exceptional divisor are regular in that
   family.
2. `@prop:tuple-of-the-construction` gives
   $X^\sharp=\{z^2=F\}\to\mathbf P^1\times\mathbf P^1$, the two commuting
   actions, $H=\pi^*\mathcal O(1,1)$, and the exceptional $(-2)$-curve.  It
   also checks $K_{X^\sharp}=\pi^*(K_Y+\mathcal O(2,2))=0$.
3. B24 supplies precisely the fine marked period image and geometric
   reconstruction of these one-node tuples.  B25 supplies their genuine local
   universal equivariant families.  The cusp-245 arc supplies the full lift
   $G_0$ and exact logarithm $\mu N_0$.  No formula for the Laurent coefficients
   of $F$ is asserted in those statements, and none is needed for the
   coordinate construction below.

Choose homogeneous coordinates so that the persistent node and the selected
off-branch corner are
$$p=([0:1],[0:1]),\qquad q=([1:0],[1:0]),$$
and
$$\tau([X_0:X_1],[Y_0:Y_1])=([X_0:-X_1],[Y_0:-Y_1]).$$
The actual cover section is a $\tau$-invariant bihomogeneous polynomial
$$F=\sum_{\substack{0\le i,j\le4\\i+j\ \mathrm{even}}}
 a_{ij}(t)X_0^{4-i}X_1^iY_0^{4-j}Y_1^j.$$
One-node incidence and the choice of $q$ give exactly
$$a_{44}=0,\qquad a_{00}\in K^\times.$$
Write
$$n=\operatorname{ord}_t(a_{00}).$$
It is important that no division by $a_{00}$ has yet been made.  The branch
section of a double cover has a scalar square class; treating its projective
class as the cover would lose precisely the possible odd twist.

## 2. Diagonal clearing over $K$

For integers $a,b$, define $\rho_{a,b}\in\operatorname{Aut}(Y_K)$ by
$$[X_0:X_1]\longmapsto[X_0:t^aX_1],\qquad
 [Y_0:Y_1]\longmapsto[Y_0:t^bY_1].$$
This automorphism commutes with $\tau$ and fixes every coordinate corner.
Pulling back the accepted cover by $\rho_{a,b}$ gives an isomorphic cover over
$K$, with section
$$F_{a,b}=\rho_{a,b}^*F
 =\sum a_{ij}t^{ai+bj}X_0^{4-i}X_1^iY_0^{4-j}Y_1^j.$$
Here the line-bundle linearization is part of the pullback.  No square root,
scalar quadratic twist, or substitution $t=s^r$ occurs.  The actions on the
new equation are again
$$\iota_{\rm dP}:(X,Y,z)\mapsto(X,Y,-z),\qquad
 \iota_{\rm Co}:(X,Y,z)\mapsto(\tau(X,Y),-z).$$

There is an explicit finite choice making all non-$q$ coefficients have order
strictly larger than $n$.  For example put
$$M=1+\max\bigl(\{0\}\cup
 \{n-\operatorname{ord}a_{ij}:
 a_{ij}\ne0,\ (i,j)\ne(0,0)\}\bigr),$$
and take $a=b=M$.  Indeed, for every nonzero non-$q$ coefficient,
$(i+j)\ge1$ and
$$\operatorname{ord}a_{ij}+M(i+j)
 \ge \operatorname{ord}a_{ij}+M>n.$$
The $q$-term is unchanged.  After multiplying the section by a nonzero
**constant** square if necessary (and simultaneously rescaling the cover
coordinate), assume that the order-$n$ coefficient of $a_{00}$ is one.  This
constant operation does not change valuations or the cover over $K$.

The least coefficient order of $F_{M,M}$ is therefore exactly $n$.  Following
the accepted normalization, put $\delta=n\bmod2$ and
$$f=t^{-n}F_{M,M},\qquad w=t^{(\delta-n)/2}z.$$
Then
$$\boxed{\quad w^2=t^\delta f,\quad f(0)\ne0,\quad
 v=n,\quad \delta=n\pmod2,\quad f_0=X_0^4Y_0^4.\quad}\tag{1}$$
More explicitly,
$$f=X_0^4Y_0^4+t h(t,X,Y),\qquad
 h\in H^0(Y,\mathcal O(4,4))^\tau\otimes R.$$
The normalization $w=t^{(\delta-n)/2}z$ is the accepted scalar change of the
cover coordinate, not a base change.

If the actual cover section is already the direct proposition's normalized
section with $a_{00}=1$, then $n=0$ and (1) becomes
$$\boxed{\quad v=\delta=0,\qquad w^2=f,\qquad
 f_0=X_0^4Y_0^4.\quad}\tag{2}$$
If only the projective branch was normalized to $F(q)=1$, the scalar relating
it to the actual double-cover section must first be retained; (1), not an
asserted $\delta=0$, is then the conclusion.

### Why the generic pair and exact $\mu N_0$ are literally preserved

The composition of the base automorphism $\rho_{M,M}$ and
$z\mapsto t^{(\delta-n)/2}z$ is a $K$-isomorphism from the new normalized
cover to $X^\sharp_K$.  It commutes with the displayed deck and covering
involutions, respects $H=\pi^*\mathcal O(1,1)$, and sends the persistent node
section to the original one.  Resolving that node identifies the two $E_K$'s
and hence the entire generic marked pair $(R_K,E_K)$, with
$R_K=2H-E_K$.  The marking is transported by this one isomorphism.

On the punctured analytic disc, $\rho_{M,M}$ is single valued and holomorphic
away from the puncture.  It therefore gives one global isomorphism of the two
punctured families, including their deck identifications.  Gauss--Manin
transport and the full lift $G_0$ are unchanged under this isomorphism;
there is no additional scalar-twist descent.  Thus the new family has the
same full monodromy $\exp(\mu N_0)$, not merely the same nilpotent rank or projective
monodromy.  The parameter is still $t$ on the original trait.

## 3. Every central branch stratum in this representative

Put
$$A=V(X_0)\subset Y,\qquad B=V(Y_0)\subset Y,\qquad
 g=X_0^2Y_0^2\in H^0(Y,\mathcal O(2,2)).$$
Then $A^2=B^2=0$, $A\cdot B=1$, and $A\cap B=\{p\}$.  Equation (1) gives
$$\operatorname{div}(f_0)=4A+4B.$$
In affine coordinates $x=X_0/X_1$, $y=Y_0/Y_1$ at $p$,
$$f_0=x^4y^4.$$
Consequently:

* the central branch has no other irreducible component;
* its support away from $p$ is two smooth ruling lines, each with branch
  multiplicity four;
* $p$ is the intersection of those lines and the branch equation has
  multiplicity eight there;
* the whole central branch is nonreduced, visibly placing this representative
  in the higher-multiplicity/nonreduced case singled out by the accepted
  necessary condition for a nontrivial unipotent logarithm.

The normalized central cover itself is also explicit.

* If $\delta=1$, the central equation is $w^2=0$.  It is nonreduced and is not
  reduced SNC.
* If $\delta=0$, the central equation is
  $$w^2=g^2=(w-g)(w+g).$$
  It has two reduced components $S_\pm\cong Y$, cut out by $w=\pm g$.
  Since $g$ is a nonzero section in characteristic zero, the central scheme is
  reduced.  On either component, the scheme-theoretic intersection with the
  other is
  $$(g)=2A+2B.$$
  Hence the two components meet along a **nonreduced** double locus, with
  reduced support $A\cup B$.  They are smooth individually, but the central
  fibre is singular along $A\cup B$ and is not reduced SNC.

These are equations for the new integral representative, not a claim that a
Kulikov filling has the same central surface.  In particular, the two displayed
components are not being classified as Kulikov Type II components.

## 4. A first equivariant crepant modification and the chamber

The following is a concrete step toward, but not a substitute for, the
regular reduced-SNC filling.

Let $b:\widetilde Y\to Y_R$ be the blowup of the horizontal section
$p(R)$, and let $\epsilon\subset\widetilde Y$ be its exceptional divisor.
Since $p$ is a $\tau$-fixed node throughout the punctured family, $F$ has no
constant or linear term at $p$ and $b^*f$ is divisible by $\epsilon^2$.
Define the integral strict branch section and square root by
$$\bar f=b^*f/\epsilon^2,\qquad
 M=b^*\mathcal O(2,2)(-\epsilon),\qquad M^2\ni\bar f.$$
Equation (1) makes the central value nonzero and computes it explicitly.  If
$\widetilde A,\widetilde B$ are the strict transforms on
$\widetilde Y_0\simeq\operatorname{Bl}_pY$ and $\epsilon_0$ is its exceptional
line, then
$$\boxed{\quad\operatorname{div}(\bar f_0)=
 4\widetilde A+4\widetilde B+6\epsilon_0,
 \qquad b^*g/\epsilon_0\ \text{has divisor}
 \ 2\widetilde A+2\widetilde B+3\epsilon_0.\quad}\tag{3}$$
Indeed, in the chart $(x,y)=(e,eY)$ one has $b^*f_0/\epsilon^2=e^6Y^4$.

Take the finite flat double cover
$$\widetilde{\mathfrak C}=\{u^2=t^\delta\bar f\}$$
with $u$ in $M$.  Blowing up the fixed corner commutes with the downstairs
$\tau$, and the $M$-linearization supplies the lift of the covering action;
one must not naively use $u\mapsto-u$ after dividing by $\epsilon$.
In the chart $(x,y)=(e,eY)$ and $u=z/e$, the two lifts are exactly
$$\iota_{\rm dP}(e,Y,u)=(e,Y,-u),\qquad
 \iota_{\rm Co}(e,Y,u)=(-e,Y,u).$$
Both preserve $u^2=t^\delta\bar f$, commute, and are regular on the whole
model by equivariance of the blowup; the second formula also explains the
pointwise-fixed exceptional conic.  Over $K$ the model is the accepted
minimal $A_1$-resolution.  The canonical calculation is exact:
$$\omega_{\widetilde Y/R}=b^*\omega_{Y_R/R}(\epsilon),\qquad
 \omega_{\widetilde{\mathfrak C}/R}
 =\pi^*(\omega_{\widetilde Y/R}\otimes M)
 =\pi^*b^*(\omega_{Y_R/R}\otimes\mathcal O(2,2))\simeq\mathcal O.$$
The central exceptional formula (3) also gives
$$\bar f_0=(b^*g/\epsilon_0)^2.$$
Thus for $\delta=0$ the central cover has two reduced graph components over
$\operatorname{Bl}_pY$, with nonreduced intersection divisor
$2\widetilde A+2\widetilde B+3\epsilon_0$; for $\delta=1$ it is $u^2=0$.
Neither is asserted to be Kulikov.

Let
$$A_{\rm pol}=\pi^*(-K_{\widetilde Y/R}),\qquad
 \widetilde H=(b\pi)^*\mathcal O(1,1).$$
On the generic fibre $A_{\rm pol}=2H-E$, and therefore
$$B_\kappa=(1-\kappa)A_{\rm pol}+2\kappa\widetilde H
 =2\widetilde H-(1-\kappa)E=R+\kappa E.$$
Here $S=\widetilde Y_0=\operatorname{Bl}_p(\mathbf P^1\times\mathbf P^1)$
is smooth projective with $K_S^2=7$.  To check ampleness directly, note that
$(-K_S)\cdot\epsilon_0=1$.  Every other irreducible curve is the strict
transform of a curve of bidegree $(a,b)$ with multiplicity $m$ at
$p$ and satisfies
$$(-K_S)\cdot C=2a+2b-m>0;$$
after subtracting any ruling through $p$ contained in the image, intersection
with the two rulings through $p$ gives $m\le a$ and $m\le b$, with strict
positivity also in the two exceptional ruling cases.  Since $(-K_S)^2=7>0$,
Nakai--Moishezon (on a smooth projective surface: positive square and positive
intersection with every irreducible curve are equivalent to ampleness) proves
that $-K_S$ is ample.  Stacks Lemma 29.38.7(2), Tag
[0892](https://stacks.math.columbia.edu/tag/0892), states precisely that the
pullback of an ample bundle by a quasi-affine morphism is ample.  The central
$\pi_0$ is finite, hence quasi-affine, so $A_{\rm pol,0}$ is ample.  (For the
nonreduced odd-parity scheme one also uses Stacks Lemma 32.11.4, Tag
[09MW](https://stacks.math.columbia.edu/tag/09MW): ampleness is equivalent on
schemes related by a closed immersion which is a homeomorphism.)  Meanwhile
$\widetilde H_0$ is nef.  It follows that
$$B_{\kappa,0}=(1-\kappa)A_{\rm pol,0}
 +2\kappa\widetilde H_0$$
is ample for every $0<\kappa<1$.  For rational $\kappa$, clear denominators.
Stacks Lemma 74.13.2, Tag
[0D3D](https://stacks.math.columbia.edu/tag/0D3D), states that for a proper
morphism and an invertible sheaf the locus of base points over whose base change
it is relatively ample is open.  The central point lies in this locus, so a
positive Cartier multiple of $B_\kappa$ is relatively ample on the original
trait.  Both involutions preserve this class.

Finally, take $\mathcal E=\pi^{-1}(\epsilon)$.  Finite flatness makes it flat
over $R$, and over $K$ it is precisely the accepted fixed exceptional conic.
Restriction to every fibre and the projection formula give
$$A_{\rm pol}\cdot\mathcal E=2,\qquad
 \widetilde H\cdot\mathcal E=0,\qquad
 B_\kappa\cdot\mathcal E=2(1-\kappa)>0.$$
Thus the effective root is retained in this actual modification.  What remains
for ARC-SEMISTABLE is a subsequent regular reduced-SNC modification with both
actions and a central divisor in this chamber avoiding every resulting
stratum; no such further completion is claimed here.

## 5. Exactly what is and is not determined by the accepted period record

Given an actual cover section $F$, equations (1)--(3) are wholly explicit:
they compute the least valuation, parity and every central component in the
constructed diagonal frame, then transport the chamber and root.  There is no
ordinary-ADE substitution and no unrelated example.

The original integral model and the diagonal-cleared one are two models of the
same marked $K$-family.  Their coefficient data are related by
$a_{ij}\mapsto a_{ij}t^{M(i+j)}$, and by nothing less than the global base
isomorphism $\rho_{M,M}$.  This is fundamentally different from multiplying
$F$ by an odd power of $t$ while holding the base fixed: the latter can impose
a deck twist, whereas $\rho_{M,M}$ moves the base and the cover simultaneously
and preserves the full Gauss--Manin identification.  Thus scalar-stripping
arguments inside a fixed frame do not obstruct this second representative.

In the direct $F(q)=1$ presentation, the requested numerical answer for this
representative is $v=\delta=0$ and $f_0=X_0^4Y_0^4$.  If the accepted
construction retains only the abstract B24/B25 descended tuple, however, it
does not by itself record whether the chosen $F(q)=1$ section is the actual
cover section or merely its projective branch representative.  The missing
item is then exactly the scalar square class of that comparison, equivalently
the integer $n=\operatorname{ord}a_{00}$ in (1).  Discarding it by an odd
power of $t$ would alter the cover; retaining it gives the valid explicit
representative above.  Contact one in $Q$ for the separate analytic arc proves unit winding and exact $N_0$,
but contains no coefficient valuation at $q$.

Accordingly, this note determines the numerical parity in the actual
q-normalized direct presentation and gives a fully computable same-$K$
representative otherwise.  It does not pretend to recover an unrecorded scalar
from the period matrix, and it does not claim the final regular SNC filling.

## Small exact check

`check_representative.py` checks the coefficient inequalities, the central
factorization and intersection classes, the blowup chart multiplicities in
(3), the canonical class cancellation, and the $B_\kappa$ root degree.  It is
an algebraic sanity check of the displayed formulas, not a numerical
substitute for the proof.
