# The base-first ordinary-blow-up mechanism fails on the actual central equations

Write \(\mu N_0\) for the logarithm of the supplied algebraic family, with
\(\mu=m\) the full multiplier recorded in
[typeii-central-constraint.md](typeii-central-constraint.md).

## Status and scope

This note **does not construct the requested Kulikov model**. It proves a precise
local obstruction to constructing one by first making ordinary blow-ups on the
base and then taking a finite flat double cover with the K-trivial canonical
square root. The obstruction uses only the actual central equations, and hence
needs none of the unknown positive-order branch coefficients.

It applies at generic points of every one of the three non-adapted graph
curves $A',B',e$. It does not rule out a modification on the double cover
itself, a weighted/root-stack modification, a small resolution or flip, or a
base modification involving a subsequent vertical contraction. In particular,
this is a failed mechanism, not a nonexistence theorem for the accepted arc.

## 1. The local input on the fixed-node base

Let $Z=\widetilde Y_R$, with central fibre $S$, and let the strict finite flat
cover have branch section $f\in |2M|$, where
$$M=-K_Z,\qquad \omega_{\mathfrak C/R}=\pi^*(K_Z+M)=\mathcal O.$$
On an open dense subset of each graph curve $C\subset S$, choose regular
parameters $x,y,t$ so that $C=\{x=t=0\}$ and $S=\{t=0\}$. The actual equations
$x^6Y^4$ and $X^4y^6$ give
$$f_0=x^{2m}U,\qquad m=
 \begin{cases}2,&C=A'\ \text{or }B',\\3,&C=e,\end{cases}$$
where $U$ is a unit at the generic point of $C$. I make no assumption on
$$f=f_0+tP\in\mathcal O_{Z,c};$$
in particular, $P$ need not be a unit.

On $\operatorname{Bl}_p(\mathbf P^1\times\mathbf P^1)$ the strict rulings
$A'$ and $B'$ are disjoint. The finite graph points on the two charts are their
respective intersections with $e$ and have the displayed equations. Since the
argument below fails on a dense open subset of each curve, no special gluing at
these finite points can rescue the base-first mechanism.

## 2. The first nontrivial base blow-up

Let a regular base-first construction alter the generic point $c$ of $C$ by
ordinary smooth-centre blow-ups. Blow-ups away from $c$ do not change its local
normal crossings equation. Consequently, the first nontrivial step over $c$
is the ordinary blow-up $b:Z'\to Z$ of $C$. Put $Q$ for its exceptional divisor.
Since $C$ has codimension two in a smooth threefold,
$$K_{Z'}=b^*K_Z+Q. \tag{2.1}$$
In the relevant chart write
$$t=xT. \tag{2.2}$$
Then $Q=\{x=0\}$, the strict transform is $S'=\{T=0\}$, and
$$D=Q\cap S'=\{x=T=0\}.$$
The other blow-up chart has the same discrepancy and multiplicity conclusions.

A flat double cover over $Z'$ with square root $M'$ has
$$\omega_{X'/R}=\pi'^*(K_{Z'}+M').$$
If $X'$ is K-trivial and is the same generic double cover, then
$$M'=-K_{Z'}=b^*M(-Q). \tag{2.3}$$
Indeed, the generic identity is the given K3 double-cover identity. Norm from
the flat double cover shows that $K_{Z'}+M'$ is at most two-torsion; its class
is vertical. When $Z'_0$ is reduced, a vertical two-torsion class is principal.
Finally, reducedness of $X'_0$ implies reducedness of $Z'_0$: the trace splits
$\mathcal O_{Z'}$ as a direct summand of $\pi'_*\mathcal O_{X'}$, so a nonzero
base nilpotent would give a nonzero nilpotent section of $\mathcal O_{X'_0}$.

The square-root transformation in (2.3) is therefore exactly division of the
pulled-back branch section by $Q^2$.

## 3. The strict central component cannot be repaired

At the generic point $c$, the only scalar square-class change of cover
coordinate is multiplication by $t^\ell$ (up to a unit absorbed in $U$ and
$P$). The new section has the local form
$$f'=t^\ell b^*f/x^2. \tag{3.1}$$
Same-$K$ and exact-$\mu N_0$ require $\ell$ even. An odd $\ell$ is the forbidden
quadratic twist; the argument below fails for odd $\ell$ as well, so the twist
does not provide an escape.

On $S'=\{T=0\}$, equation (2.2) shows that positive powers of $t$ vanish.
If $\ell<0$, (3.1) has a pole and does not define a regular flat cover.
If $\ell>0$, $f'|_{S'}=0$, so the central cover is $v^2=0$ and is nonreduced.
Central reducedness therefore forces $\ell=0$. All residual terms in $tP$
contain at least one factor $T$ after the blow-up, and hence
$$\boxed{\qquad f'|_{S'}=x^{2m-2}U,\qquad 2m-2=2\ \text{or}\ 4.\qquad}
\tag{3.2}$$
This identity is independent of every positive-order coefficient.

At a point over $D$, write the transformed branch locally as
$$f'=x^{2m-2}U+T\,P'(x,y,T).$$
The cover has one additional coordinate $v$ and equation $v^2=f'$. At
$x=T=v=0$, all derivatives in $x,y,v$ vanish because $2m-2\ge2$. Thus
regularity of the cover forces $P'$ to be a unit there. Put $H=P'$. The cover
equation itself gives
$$T=(v^2-Ux^{2m-2})/H.$$
Regularity also permits $(x,y,v)$ as local coordinates by the implicit function
theorem. Consequently the new chart has the normal form
$$\boxed{\qquad t=x\bigl(v^2-Ux^{2m-2}\bigr)/H,
 \qquad U,H\ \text{units}.\qquad} \tag{3.3}$$
Here $H$ may depend on $x,y,v$. In particular, the total space can be regular
and its central divisor reduced, yet it is never SNC:

* **$m=2$ (the curves $A'$ and $B'$).** After an etale choice $U=c^2$,
  $$tH=x(v-cx)(v+cx).$$
  Along $D_{\rm cov}=\{x=v=0\}$ these three smooth factors have Jacobian
  rank two, not three. Their common intersection is the curve
  $D_{\rm cov}$. Hence (3.3) is not normal crossings.

* **$m=3$ (the exceptional graph curve $e$).** After an etale choice
  $U=c^2$, the two components
  $$V_\pm=\{v\mp cx^2=0\}$$
  are tangent along $\{x=v=0\}$. Their component-ideal sum is
  $$(v-cx^2,v+cx^2)=(v,cx^2),$$
  which is nonreduced. This again contradicts reduced SNC.

The presence of the third divisor $x=0$ does not remove either defect.
Both conclusions are etale-local, so a possible nonsquare unit $U$ causes no
additional difficulty: before extracting its root, the equation is already
singular at the displayed points.

## 4. No continuation by ordinary base blow-ups

Any further ordinary base modification that changes the bad locus must alter
its generic point. Before that step, the local bad locus is the dense open
part of $D=\{x=T=0\}$. A divisor exceptional over $D$ has both $x$ and $T$
positive on it. Since $t=xT$, its central multiplicity is at least two. More
explicitly, the two charts of the ordinary blow-up of $D$ give
$$t=x^2T_1,\qquad\text{and}\qquad t=x_1T^2. \tag{4.1}$$
The new base central fibre is nonreduced. By the trace argument in Section 2,
a flat double cover could not have reduced central fibre. Leaving $D$
unchanged retains (3.3). Therefore no sequence consisting only of ordinary
base blow-ups, followed by the K-trivial flat double cover, gives a regular
reduced-SNC completion at even one of the original graph curves.

A successful construction must consequently do something genuinely different:
resolve on the cover, use a nonordinary/weighted operation, make a small
modification, or contract one of the base central components rather than
continuing these blow-ups.

## 5. A previously tempting explicit chart is a useful counterexample

Consider, only as an explicitly labelled local computation and not as supplied
arc coefficient data,
$$f=x^4y^4+t\,xy.$$
After $t=xT$ and the crepant base square-root division, put $v=y^2w$. Then
$$v^2=x^2y^4+Ty,\qquad w^2=x^2+T/y^3,$$
and hence
$$t=xy^3(w^2-x^2)=xy^3(w-x)(w+x). \tag{5.1}$$
This is regular and has reduced central divisor, and its two actions can lift
on suitable invariant charts. Nevertheless it is **not SNC** along
$\{x=w=0\}$: the three displayed component normals have rank two. Thus such a
chart cannot be used as a completed Type-II chamber or as input to the global
section-ring/dlt results.

## 6. Root, monodromy, polarizer, and the stopping point

Every proper intermediate model considered above is an isomorphism over the
original $K$, for even $\ell$. Hence the closure of the generic fixed root is
still an integral effective flat scheme, and degree against a chosen polarized
extension remains $2(1-\kappa)$ by flatness. This limited closure statement
does **not** assert preservation of the central nilpotent root algebra,
relative nefness, or adaptedness; those would require a genuine final chamber.

Likewise, even $\ell$ leaves the generic marked pair and exact $\mu N_0$ unchanged,
while odd $\ell$ is excluded. The necessary center is stable under each of the
two base actions, but no lifting statement can repair the non-SNC equation
(3.3). Consequently I do not invoke the four-section orbit-product theorem,
the section-ring construction, or the global-dlt comparison. Those arguments
start only after a regular K-trivial reduced-SNC chamber with both actions has
actually been constructed.

## 7. Independent exact checks

`check_base_first.py` verifies equation (3.2) with an arbitrary sample residual
polynomial, the normal form substitutions for $m=2,3$, the rank-two Jacobian,
the nonreduced ideal $(v,cx^2)$, the multiplicity-two charts (4.1), and the
explicit counterexample (5.1). Run it independently with

```text
PYTHONDONTWRITEBYTECODE=1 python3 check_base_first.py
```

The checked output is saved in `check_base_first.out` and ends with

```text
ALL EXACT CHECKS PASSED: regular base-first charts are not reduced SNC
```
