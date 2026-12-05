# Exact graph-component blow-ups on the strict cusp-245 model

Write \(\mu N_0\) for the logarithm of the supplied algebraic family, with
\(\mu=m\) the full multiplier recorded in
[typeii-central-constraint.md](typeii-central-constraint.md).

## Outcome and scope

This is a **failed-modification certificate**, not a Kulikov chamber.  The
ordinary successive blow-ups of the two graph components and of their
intersection loci do not produce a regular, $K$-trivial, reduced-SNC model.
The two graph components can in fact be separated by explicit blow-ups, but
the same blow-ups introduce nonreduced central components and positive
canonical discrepancies.  At the final chart these defects are completely
visible.

The calculations use the actual strict branch equations $x^6Y^4$ and
$X^4y^6$.  They isolate the local multiplicities $m=3$ on $e$ and $m=2$ on
$A',B'$.  They do not pretend that the unknown positive-order coefficients
of $F_M$ are equal to one everywhere.  In particular, this is a precise
counterexample to the proposed ordinary component-blow-up mechanism even in
its best, regular case, not a nonexistence theorem for every possible
birational modification of the accepted arc.

No global-dlt theorem, conductor formula, or section-ring theorem is applied:
the required chamber has not been constructed.

## 1. A complete local normal form, including higher-order valuation

Work over a generic point of one old graph-intersection curve, after the
fixed-node modification.  The strict cover has the form

$$
u^2=x^{2m}g+t^q h,
\qquad m\in\{2,3\},
$$

where $g$ and $h$ are units in the chosen complete regular local base ring,
$q\geq1$, and $g$ is a square unit.  The last statement follows locally from
the actual central factorization $u^2=s_0^2$; equivalently, the central
local equation is $u^2=x^{2m}g(0)$ with $g(0)$ a square.  After replacing
$u$ by $u/\sqrt g$ and writing $\ell=h/g$, this becomes

$$
u^2=x^{2m}+t^q\ell, \qquad \ell(0)\neq0. \tag{1}
$$

Here $m=3$ comes from $x^6Y^4$ with $Y$ a unit on the generic part of $e$,
and $m=2$ comes from either $Y^4$ or $X^4$ on the generic part of the other
strict ruling.  At a point where neither monomial variable is a unit one
must use the full coefficient vector, not (1).

The parameter $q$ records information not determined by $\overline F_M(0)$.
This distinction matters:

* If $q=1$, equation (1) is regular along $C=\{u=x=t=0\}$, since the
  $t$-derivative is $\ell\neq0$.  Locally $(u,x,Y)$ are regular coordinates
  and
  $$t=(u^2-x^{2m})\ell^{-1}. \tag{2}$$
* If $q\geq2$, all derivatives of $u^2-x^{2m}-t^q\ell$ vanish along $C$;
  the cover is singular there.  The regular-coordinate blow-up formulas
  below cannot simply be invoked in that case.

Thus $q=1$ is the most favourable possible case for the component-blow-up
proposal.  It already gives a checked failure.

## 2. Blowing up one graph component is trivial; the intersection blow-up is not

The graphs are Cartier divisors on a regular germ.  Blowing up either graph
component itself is therefore an isomorphism and changes neither its
tangency nor the central divisor.

Instead blow up their common curve $C=\{u=x=0\}$, using (2).  This is a
smooth codimension-two centre.  If $b:\widehat X\to X$ is the blow-up and
$E$ is its exceptional divisor, then

$$
K_{\widehat X}=b^*K_X+E. \tag{3}
$$

In particular, even though $K_X$ is trivial on the strict double cover, the
ordinary blow-up is not crepant.

In the chart $u=xv$, the new regular coordinates are $(x,v,Y)$ and (2)
gives

$$
t=x^2\bigl(v^2-x^{2m-2}\bigr)\ell',
\qquad \ell'\ \text{a unit}. \tag{4}
$$

The two strict graph transforms are

$$
C_\pm:\quad v=\pm x^{m-1}.
$$

Consequently

$$
(b^*X_0)_{\rm chart}=2E+C_++C_-. \tag{5}
$$

The exceptional central component has multiplicity two and the old two
components still have tangency $m-1$.

For completeness, in the other chart $x=u\xi$,

$$
t=u^2\bigl(1-u^{2m-2}\xi^{2m}\bigr)\ell' . \tag{6}
$$

The second factor is a unit near $u=0$ because $m\geq2$.  This chart checks
that no hidden reduced exceptional component has appeared: the exceptional
central multiplicity is again two.

## 3. Complete iteration: separation creates multiplicity $2m$

Continue in the first chart by blowing up the successive intersection of the
strict graph transforms, each time choosing the ratio chart
$v_r=xv_{r+1}$.  After the $r$-th displayed ratio chart, with $0\leq r\leq
m-1$, direct substitution gives

$$
t=x^{2r+2}\bigl(v_{r+1}^2-x^{2m-2r-2}\bigr)\ell_r,
\qquad \ell_r\ \text{a unit}. \tag{7}
$$

At every step the ambient centre is smooth and codimension two, so every
step adds another positive canonical discrepancy.  At $r=m-1$ the two graph
components have finally separated:

$$
\boxed{\quad
t=x^{2m}(v_m-1)(v_m+1)\ell_{m-1}.
\quad} \tag{8}
$$

The factors $v_m\mp1$ are reduced and disjoint in this chart, but the factor
$x^{2m}$ remains.  Hence:

* on $A'$ and $B'$ ($m=2$), the final displayed central component has
  multiplicity $4$;
* on $e$ ($m=3$), it has multiplicity $6$.

These are not reduced central fibres, hence certainly not reduced SNC.
Moreover, after all the ordinary blow-ups the canonical divisor is the
pullback of the old canonical divisor plus a nonzero effective combination
of exceptional divisors, all of whose discrepancies are positive.  Separated
graphs in (8) therefore do not supply the required $K$-trivial model either.

Earlier exceptional divisors remain nonreduced in the other charts.  Taking
further blow-ups does not divide the coefficient of $t$ on an already
existing exceptional divisor.  To finish by this route, one would have to
introduce nontrivial contractions cancelling both the canonical
discrepancies and the nonreduced central exceptional loci.  That is a
different small/crepant modification problem; no such contraction follows
from the displayed component blow-ups.

This is the exact point at which the mechanism fails: it does repair the
formal tangency, but only by replacing it with the non-semistable divisor in
(8).

## 4. Intersection and normal-bundle checks

Let $S=\operatorname{Bl}_p(\mathbf P^1\times\mathbf P^1)$, with ruling
classes $h_1,h_2$ and exceptional class $\varepsilon$.  Then

$$
A'=h_1-\varepsilon,\qquad B'=h_2-\varepsilon,\qquad e=\varepsilon.
$$

On either graph component put $D=2A'+2B'+3e$.  Exact intersection calculus
gives

| quantity | $A'$ | $B'$ | $e$ |
|---|---:|---:|---:|
| self-intersection on $S$ | $-1$ | $-1$ | $-1$ |
| intersection with $D$ | $1$ | $1$ | $1$ |

Also $A'\cdot e=B'\cdot e=1$ and $A'\cdot B'=0$ on $S$; the strict rulings
have been separated by the fixed-node blow-up.

On a regular germ of the strict total space, the central relation
$X_0=V_++V_-$ gives

$$
V_+|_{V_+}=-D.
$$

For $C\in\{A',B',e\}$, the normal exact sequence for
$C\subset V_\pm\subset X$ consequently has subbundle and quotient bundle
both of degree $-1$:

$$
0\to\mathcal O_{\mathbf P^1}(-1)\to N_{C/X}
 \to\mathcal O_{\mathbf P^1}(-1)\to0.
$$

It splits because $\operatorname{Ext}^1(\mathcal O(-1),\mathcal O(-1))=0$.
Thus each of the three curves has **numerical $(-1,-1)$ type** on a regular
germ.  This explains why a small flop might be suggested.  It does not prove
that a flop exists globally across singular higher-order strata, nor does
it make the divisorial blow-up (3) crepant.  The curves $A'$ and $B'$ do not
meet on $S$, so there is no justified shortcut that ignores the two distinct
strata $A'\cap e$ and $B'\cap e$.

## 5. The actual involutions on the intersection blow-up

The centres are central and invariant under both strict involutions, so the
actions lift by the universal property of the blow-up.  In the explicit
$e$-chart, before normalization of units,

$$
\iota_{\rm dP}:(x,u)\longmapsto(x,-u),\qquad
\iota_{\rm Co}:(x,u)\longmapsto(-x,u).
$$

After $u=xv$, these are respectively

$$
(x,v)\longmapsto(x,-v),\qquad
(x,v)\longmapsto(-x,-v). \tag{9}
$$

In the other chart $x=u\xi$, they are

$$
(u,\xi)\longmapsto(-u,-\xi),\qquad
(u,\xi)\longmapsto(u,-\xi). \tag{10}
$$

Thus both lift regularly and preserve $E$.  In the successive ratio charts
on $e$ ($m=3$), the sign of $v_r$ is $-1$ for deck and $(-1)^r$ for the
covering involution.  At the final chart (8), both exchange $v_3=1$ and
$v_3=-1$ while preserving $x=0$.

Hence the action calculation does not rescue the model: the exceptional
central component is $G$-stable, but it is nonreduced and has positive
discrepancy.  No fixed reduced-SNC chamber is claimed.

## 6. What happens to the effective fixed root

No naive regular reflection or square-root deletion is used.  On any of the
above regular blow-ups, let $\widehat{\mathcal E}$ be the closed integral
subscheme obtained as the closure of the horizontal covering-fixed root.
It is an effective Cartier divisor because the ambient blow-up is regular.
It dominates $\operatorname{Spec}R$ and is $R$-torsion-free, hence is flat
over $R$.  Its central one-dimensional fundamental cycle is nonzero and
effective.  Closedness of the fixed scheme implies that it remains
pointwise fixed by $\iota_{\rm Co}$ and preserved by deck.

This is a legitimate replacement for the original nonreduced root algebra
in the failed intermediate model, but only in the following limited sense.
For a positive integral multiple $dB_\kappa$ and its pullback
$\widehat{\mathscr L}$, flatness and the fact that the blow-up is an
isomorphism over $K$ give

$$
\deg(\widehat{\mathscr L}|_{\widehat{\mathcal E}_0})
 =dB_\kappa\cdot E_K
 =2d(1-\kappa)>0. \tag{11}
$$

Thus root effectivity, flatness, fixedness and positive degree are not
silently discarded.  Equation (11) is not a claim of nefness or ampleness on
the blow-up, and it does not repair (3), (5), or (8).

All centres lie over $t=0$, so these failed intermediate models are still
proper over the same trait and are isomorphisms over the same $K$.  Their
generic marked pair and exact $\mu N_0$ are unchanged.  This preservation is
not a substitute for the missing central model.

## 7. Global gluing limit and precise conclusion

At special points the complete positive-order terms of $F_M$ enter through
$q$ and $\ell$ in (1).  Along a generic curve with $q=1$, formulas (4)--(8)
are exact after local unit normalization.  If $q\geq2$, the strict cover is
singular along the proposed centre and those regular-chart formulas are not
applicable.  At $A'\cap e$ and $B'\cap e$ both central monomial variables
occur, so the two exponents must be treated together with the actual Newton
data.  Consequently the central monomials alone do not justify a globally
glued sequence of regular component blow-ups.

The independently runnable checker verifies (4), (6), (7), (8), the $m=2,3$
multiplicities, every intersection number in Section 4, and the final
$e$-chart exchange signs.  Its output is saved next to it.

**Conclusion.** The proposed successive ordinary blow-ups of separate graph
components/intersection curves are not a construction of the requested
model.  Their best regular local case has the explicit terminal failure
normal form $t=x^{2m}(v-1)(v+1)\ell$, with $2m=4$ or $6$, and positive
canonical discrepancies.  A successful next step would require a genuinely
different non-crepant divisorial modification followed by an explicit small
contraction, or a separately proved global flop construction across the
higher-order strata.  None is asserted here.
