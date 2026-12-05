# The explicit $F_4$ family is not a smoothing of the accepted fixed-root family

## Claim and exact scope

This is a scoped counterexample to one proposed completion method, not a
nonexistence theorem for cusp 245.  I prove that the one-parameter component
family in `research/669-fixed-root-central-model/checks/component.md`, and its
glued version in `checks/gluing.md`, cannot be identified with the accepted
punctured fixed-root family by finite base change and simultaneous resolution.
The obstruction occurs on the punctured fibres, before any central conductor,
stable Proj, or period comparison.

Consequently, the clause that fails for this candidate is the **genuine
smoothing/comparison with the direct one-node Coble family and its relative
fixed curve**, required by `prob:cusp2-equivariant-contraction` and by
requirement (1) of the present task.  Its valid central $A_1$ and
$\frac14(1,1)$ calculations remain calculations on an abstract countermodel.
They do not identify the central fibre of the actual marked stable degeneration.

The comparison input is the actual algebraic punctured family of
`../../669-marked-cusp245-arc/work/corrected-cusp245-marking.md`:
it has two regular generic involutions and a pointwise-fixed effective
$(-2)$-curve, with a full marking of a reference fibre. The argument below
uses only those generic facts. It requires neither an unramified completion
nor regularity on an arbitrary $A$-section model.

## 1. Equations and complete fixed-locus calculation

Let $Y=\mathbf F_4$, with negative section $C$ and fibre $F$, and put
$M=C+6F$.  On $Y-C=\operatorname{Tot}\mathcal O_{\mathbf P^1}(4)$ use
transitions
$$
x'=x^{-1},\qquad w'=w/x^4.
$$
The displayed double covers and involutions are
$$
S_t:\quad z^2=a(x)w^2+c_t(x),\qquad z'=z/x^6,
$$
$$\begin{aligned}
a&=x^4+1,& q&=1+x^2+x^4+x^6+x^8+x^{10},\\
c_t&=q\big((x-1)^2+t(x+1)^2\big),&&
\end{aligned}$$
and
$$
\delta(x,w,z)=(x,w,-z),\qquad
\sigma(x,w,z)=(x^{-1},-w/x^4,-z/x^6).
$$
Both coefficients are reciprocal:
$x^4a(x^{-1})=a(x)$ and $x^{12}c_t(x^{-1})=c_t(x)$.
After shrinking the base, $S_t$ is smooth for $t\ne0$.

**Proposition 1.** For every $t\ne0$ in this shrunken base,
$\operatorname{Fix}(\sigma_t)$ consists of exactly four points on the elliptic
boundary $E=\pi_t^{-1}C$.  In particular it has no divisorial component.

**Proof.** Away from $w=\infty$, fixedness gives
$$
x=x^{-1},\qquad w=-w/x^4=-w,\qquad z=-z/x^6=-z,
$$
so $x=\pm1$ and $w=z=0$.  The equation of $S_t$ then forces $c_t(x)=0$.
But direct substitution gives
$$
\boxed{c_t(1)=24t,\qquad c_t(-1)=24.}
$$
Neither vanishes for $t\ne0$.  The reciprocal chart has the same fixed-point
formulas after replacing $(x,w,z)$ by $(x',w',z')$, so it adds nothing.

It remains to examine $w=\infty$.  Put $u=w^{-1}$ and $s=z/w$.  The full
preimage of $C$ is
$$
E:\quad u=0,\qquad s^2=a(x),
$$
and
$$
\sigma|_E(x,s)=(x^{-1},s/x^2).
$$
Fixed points therefore lie over $x=\pm1$.  Since $a(1)=a(-1)=2$, there are
precisely two points over each value.  These four points are distinct from
the ramification points of $E\to C$, which lie over the roots of $a$.
Together, the two finite base charts and the negative-section chart cover
$S_t$, proving the assertion. $\square$

For a small hand check, at $t=1/10$ the two finite-chart values are
$c_t(1)=12/5$ and $c_t(-1)=24$; hence there is no finite-chart fixed point.

### The other involution is not a relabelling escape

For $t\ne0$, the divisorial fixed locus of the deck involution $\delta$ is the
ramification divisor $R_t$ of $\pi_t:S_t\to Y$.  It is smooth and
$R_t\sim\pi_t^*M$.  With $C^2=-4$, $M^2=8$, $M\cdot C=2$, and
$K_{S_t}=-E$, adjunction gives
$$
R_t^2=16,\qquad R_t\cdot E=4,
$$
$$
2g(R_t)-2=R_t\cdot(R_t+K_{S_t})=16-4=12,
$$
so $g(R_t)=7$.  It is not a smooth rational $(-2)$-curve.  Thus exchanging
the names $\sigma$ and $\delta$ cannot repair Proposition 1.

## 2. No finite-base-change or resolution repair

**Theorem 2.** There is no finite substitution $t=s^r$ followed by
simultaneous resolution, isomorphic to this family over the punctured base,
which produces a relative $\sigma$-fixed effective divisor specializing to
the central exceptional root.  In particular this displayed family cannot be
the accepted direct one-node fixed-root family under an involution-preserving
comparison over the punctured disk.

**Proof.** The substitution $t=s^r$ leaves every fibre with $s\ne0$ smooth
and leaves the computation of Proposition 1 unchanged: $c_{s^r}(1)=24s^r$ and
$c_{s^r}(-1)=24$ are still nonzero.  Simultaneous resolution is an isomorphism
on these already smooth fibres.  A relative effective divisor has a divisor
as its fibre over a general punctured-base point.  If it were pointwise fixed
by $\sigma$, that fibre would be a divisorial component of
$\operatorname{Fix}(\sigma_s)$, contrary to Proposition 1.  An isomorphism
with the accepted punctured family would transport its relative pointwise
fixed $(-2)$-curve to precisely such a divisor. $\square$

The glued object does not avoid this argument.  The companion construction
sets $X_t=S_t\cup_E W$ with the second component $W$ independent of $t$.
Thus $X_t$ is reducible for **every** $t$, not only at $t=0$; it is a family
of Type-II-shaped central surfaces, not a degeneration whose punctured fibres
are smooth K3 surfaces.  Neither the gluing nor its Ferrand pushout changes
the fixed-locus obstruction on $S_t$.

## 3. The central curve does not rescue the comparison

The displayed central cover has the $A_1$ point $p=(1,0,0)$: here
$c_0=q(x-1)^2$, $a(1)=2$, and $c_0''(1)=12$, giving quadratic part
$2w^2+6(x-1)^2$.  The derivative of $\sigma$ on the three ambient coordinates
$(x-1,w,z)$ is $-\mathrm{id}$.  On the strict transform in the ambient blowup
at $p$, the induced projectivised tangent action is therefore trivial, so its
exceptional conic is fixed pointwise.  This blowup is the minimal $A_1$
resolution, as one sees in a chart by writing the $A_1$ cone as $xy=z^2$ and
blowing up the ambient origin.

Hence the central acquired root and its quotient calculations are genuine on
the abstract component.  They are, nevertheless, a **new central fixed
curve**, not the specialization of a relative fixed divisor in the displayed
family.  The valid identities on its resolution $V$ and quotient $W=V/\sigma$,
$$
\psi^*C_0=2E_0,\qquad C_0^2=-4,
$$
and the subsequent $\frac14(1,1)$ contraction therefore do not supply the
missing smoothing/comparison.  They should not be deleted; their scope is
what changes.

## 4. Acceptance-clause diagnosis

For any proposal asserting that these equations are the actual cusp-245
construction, the following necessary clause is false, rather than merely
unproved:

> The punctured part is the accepted direct resolved one-node K3-cover family,
> with its prescribed involutions and relative pointwise-fixed exceptional
> $(-2)$-curve, and the displayed central $F_4$ component is obtained from it
> by permitted base change and central modification.

Proposition 1 and Theorem 2 disprove this clause for the displayed family.
The reducibility of every glued $X_t$ independently disproves the assertion
that the companion gluing is itself a smoothing.  Accordingly, no central
conductor, discrepancy, stable Proj, component-period, or four-point
coordinate computed from this countermodel may be transferred to the
accepted degeneration without a **different actual smoothing and a proved
comparison map**.

This does **not** decide `qst:coble-global-dlt-realization`: the displayed
object is not a proper Kulikov family satisfying that question's hypotheses,
so it is not a counterexample to its original unmodified quotient assertion.
It also does not prove that no other adapted or stable cusp-245 model exists.

All old arc retractions are retained.  In particular, this note makes no
fixed-$N$ claim beyond the fixed inputs, no unconditional central
no-new-ramification claim, no stable-root purity/genus claim, and no
adaptedness inference from regularity on the section-ring model.

## 5. Independent exact check

The accompanying `verify_fixed_family.py` uses only SymPy exact arithmetic.
Run from this directory:
```sh
PYTHONDONTWRITEBYTECODE=1 python3 verify_fixed_family.py
```
It checks both reciprocity identities, the values at $x=\pm1$, the explicit
$t=1/10$ hand check, the central gcd/node data, the boundary fixed-point
values, and the genus-seven adjunction arithmetic.  The retained output in
`verify_fixed_family.out` ends with `TOTAL 10 PASS`.
