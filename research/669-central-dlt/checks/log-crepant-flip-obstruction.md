# Why a small log-crepant/MMP chamber cannot repair the actual strict arc

## Status and scope

This is a **failed-mechanism result**, not a Kulikov filling and not a
nonexistence theorem for the cusp-245 family. Starting with the actual
normalized representative and its fixed-node strict double cover, it proves:

1. the central pair is not log canonical along the original graph-intersection
   curves;
2. at every regular transverse germ, explicit divisorial valuations have log
   discrepancy `-1` or `-2`;
3. consequently no sequence of **small $K$-trivial birational modifications**
   over the original trait (in particular, no conifold flop or small
   log-crepant flip in the central pair) can end at a smooth reduced-SNC model.

A successful construction therefore needs a genuinely divisorial step which
changes these discrepancies. Merely choosing opposite sides of small
resolutions, averaging a chamber, or extending the two actions to another
small chamber cannot work. The effective root is not discarded or modified
in this argument, and no base change is made.

The strict model is denoted by $X\to\operatorname{Spec}R$,
$R=\mathbf C[[t]]$, with
$$X=\underline{\operatorname{Spec}}_{\widetilde Y}
  (\mathcal O\oplus M^{-1}u),\qquad u^2=\bar f,\qquad
  M=b^*\mathcal O(2,2)(-\varepsilon).$$
Its generic fibre, full marking and $\mu N_0$, effective root, and commuting
involutions are those of the accepted same-$K$ representative. Its relative
dualizing sheaf is trivial. All modifications considered below are also
assumed to be isomorphisms over $K$, so they retain the same generic marked
pair and the supplied $\mu N_0$ by the same dense-open identification.
Here $\mu=m$ is the algebraic multiplier in `typeii-central-constraint.md`;
the local exponent $m$ below measures graph tangency.

## 1. The actual failed local normal forms

The central strict branch is $\bar f_0=s_0^2$, with
$$ (s_0)=2A'+2B'+3e,$$
and the two graph components are $C_\pm=\{u=\pm s_0\}$. After absorbing a
local unit into $s_0$ and $u$, their central intersection has the following
transverse equations.

* At a general point of $A'$ or $B'$,
  $$t=u^2-x^4=(u-x^2)(u+x^2),\qquad m=2. \tag{1.1}$$
* At a general point of $e$,
  $$t=u^2-x^6=(u-x^3)(u+x^3),\qquad m=3. \tag{1.2}$$

Here the displayed equality is the central divisor $t=0$ in a regular
transverse germ; the unspecified higher-order coefficients of the full
family do not alter it. More intrinsically, on either smooth graph component
the other component has equation $2s_0$, hence has conductor/intersection
multiplicity $2$ along $A',B'$ and $3$ along $e$. This already shows that
the central surface is not semi-log-canonical: an slc surface has double
normal crossings in codimension one, and its normalization/conductor pair
cannot have boundary coefficients $2$ or $3$.

There are two non-generic points to keep separate. In the chart
$y=xY,\ z=xu$ the strict central branch is $x^6Y^4$, and
$$u^2-x^6Y^4=(u-x^3Y^2)(u+x^3Y^2). \tag{1.3}$$
In the other chart it is $X^4y^6$, with the analogous factorization. These
describe $B'\cap e$ and $A'\cap e$, respectively. Any isolated modification
at only these two points leaves the generic curves (1.1)--(1.2) unchanged and
therefore cannot cure the obstruction.

On $\operatorname{Bl}_p(\mathbf P^1\times\mathbf P^1)$, the strict transforms
$A'$ and $B'$ are disjoint: their tangent directions at the blown-up point
are distinct. In (1.3), for example, $B'$ is $Y=0$, while $A'$ lies at
$Y=\infty$. Thus there is no literal third point $p=A'\cap B'$ after the
fixed-node blow-up. Before that blow-up the corresponding equation is
$u^2=x^4y^4$ at $p$; afterwards it is covered by the two displayed charts.
This avoids introducing a false glue condition.

## 2. An explicit divisorial valuation and its discrepancy

Work at a regular germ over a generic point of one of the double curves and
use the transverse equation
$$t=u^2-x^{2m},\qquad m\ge2.$$
Let $F$ be the valuation obtained by the weighted blow-up with
$$\operatorname{wt}(x)=1,\qquad \operatorname{wt}(u)=m,\qquad
  \operatorname{wt}(y)=0,$$
where $y$ parametrizes the double curve. The two transverse weighted charts
make the calculation completely explicit:
$$(x,u)=(a,a^m b)\quad\Longrightarrow\quad
  t=a^{2m}(b^2-1), \tag{2.1}$$
$$(x,u)=(ab,a^m)\quad\Longrightarrow\quad
  t=a^{2m}(1-b^{2m}). \tag{2.2}$$
The exceptional divisor in either chart is $a=0$. More invariantly,
$$K_Y=\pi^*K_X+mF,\qquad
  \pi^*X_0=C_+^{\prime}+C_-^{\prime}+2mF. \tag{2.3}$$
Indeed the weighted canonical coefficient is $1+m-1=m$, while
$\operatorname{ord}_F(t)=2m$. Writing $A_X(F)=m+1$ for the ordinary log
discrepancy gives
$$\boxed{\quad A_{(X,X_0)}(F)=A_X(F)-\operatorname{ord}_F(X_0)
  =(m+1)-2m=1-m.\quad} \tag{2.4}$$
Equivalently, in the log-crepant pullback
$$K_Y+C_+^{\prime}+C_-^{\prime}+mF=\pi^*(K_X+X_0),$$
the exceptional coefficient is $m$. Log canonicity requires it to be at most
one. For the actual strata,
$$A_{(X,X_0)}(F)=-1\quad(m=2\text{ on }A',B'),\qquad
 A_{(X,X_0)}(F)=-2\quad(m=3\text{ on }e). \tag{2.5}$$
For comparison, $m=1$ is an ordinary node and the same formula gives zero,
the expected log-canonical boundary case. This also explains why merely
resolving a nodal section is a different and insufficient calculation.

The same equations give the log-canonical threshold upper bound
$$\operatorname{lct}(u^2-x^{2m})\le\frac{m+1}{2m}
 =\frac12+\frac1{2m},$$
although only (2.4)--(2.5) are needed below.

If a germ is not regular, the normalization/conductor statement in Section 1
still rules out log canonicity in codimension one by log adjunction. The
weighted computation is included to give an explicit valuation wherever the
regular-germ hypothesis holds, not to assert that the total space is regular
along every entire graph curve.

## 3. Small $K$-trivial modifications preserve precisely the failed invariant

The central log canonical class $K_X+X_0$ is principal, since $X_0=(t)$ and
$K_X$ is trivial. Thus it is numerically trivial over the trait: the central
log MMP has no negative contraction that could manufacture the desired
resolution. The non-log-canonicity in Section 1 also means that the usual dlt
(or lc-pair) MMP cannot simply be invoked with its hypotheses unchecked.
The remaining proposals in this direction are small numerically
crepant/log-crepant modifications, which the following valuation argument
rules out.

Let $\phi:X\dashrightarrow X'$ be a small birational map over the same trait,
and suppose both models are normal and $K$-trivial as in the strict model.
Assume $\phi$ is an isomorphism over $K$. Choose a common resolution
$Z$ with maps $\alpha:Z\to X$ and $\beta:Z\to X'$ and a divisorial valuation
$E$ over their common function field.

Because both relative canonical modules are trivial and $\phi$ identifies
them on the dense generic family, the ordinary log discrepancy of $E$ is the
same on the two models. This is the crepant-birational calculation: on a
common log resolution, pullbacks of the two relative canonical divisors have
zero discrepancy relative to their respective models. Equivalently one may
compare valuations of the same trivializing rational canonical form.

On the other hand, $X_0$ and $X'_0$ are both defined by the **same
uniformizer** $t$. Hence
$$\operatorname{ord}_E(X_0)=v_E(t)=\operatorname{ord}_E(X'_0).$$
Consequently
$$\boxed{\quad A_{(X,X_0)}(E)
 =A_X(E)-v_E(t)=A_{X'}(E)-v_E(t)
 =A_{(X',X'_0)}(E).\quad} \tag{3.1}$$
This uses smallness and $K$-triviality; it does not require $\phi$ itself to
be a morphism in either direction.

A smooth reduced-SNC target has $(X',X'_0)$ log canonical, so all its log
discrepancies are nonnegative. By (3.1) the source pair would then be log
canonical. This contradicts Section 1, and is made numerical by (2.5) at
every regular transverse germ. Therefore:

> **No smooth reduced-SNC $K$-trivial model over the original trait can be
> reached from this strict model by a composition of small $K$-trivial
> modifications.** In particular, flips/flops between small resolutions and
> a change of log-crepant chamber cannot provide the requested construction.

The statement starts before any group-action issue. It also covers the
proposal to let an involution exchange two small resolutions: changing the
side does not change (3.1).

## 4. The two actual actions do not alter the calculation

In the exceptional chart the strict actions are
$$\iota_{\rm dP}=(x,Y,u)\mapsto(x,Y,-u),\qquad
 \iota_{\rm Co}=(x,Y,u)\mapsto(-x,Y,u).$$
Both exchange the graph components $C_+$ and $C_-$ (the second also changes
the sign of $s_0$ through the base coordinate), while their product preserves
them. Both preserve the central divisor $t=0$.

Along $e$, the sign actions preserve the order used for the weighted
valuation:
$$\iota_{\rm dP}^*(u)=-u,\qquad \iota_{\rm Co}^*(x)=-x.$$
Changing the square root by $-1$ likewise does not change
$u^2-x^{2m}$ or any multiplicity in (2.1)--(2.4). Thus the displayed
negative log discrepancy is not an artefact of choosing one graph sign or one
of the two commuting lifts. A group-compatible small modification would
satisfy the same valuation argument; neither finite involution can turn the
failed chamber into a log-canonical one.

The horizontal pointwise-$\iota_{\rm Co}$-fixed root remains, on the strict
model, the effective flat algebra
$$\mathcal O_{\mathcal E_0}=\mathcal O_{\mathbf P^1}\oplus
 \mathcal O_{\mathbf P^1}(-1)w,\qquad w^2=0,\qquad \chi=1.$$
The covering action fixes this algebra and the deck action negates $w$. For
$0<\kappa<1$,
$$B_\kappa\cdot\mathcal E=2(1-\kappa)>0.$$
No operation in this note replaces, reflects, contracts, or negates that
root. In particular, (2.3) is **not** presented as a root-preserving final
modification: its central pullback has multiplicity $2m$ on $F$ and its
boundary coefficient is $m$, so it is visibly not reduced-SNC. Any later
divisorial repair must separately compute the transform of the flat root
algebra and the above positive degree; the small-chamber argument gives no
shortcut.

## 5. Consequence for the remaining construction, and what is not claimed

A successful continuation must contain a non-small/divisorial operation that
changes at least one of the negative log discrepancies above. It must still
end with $\mu+1$ central components and $\mu$ elliptic double curves:
$N_0$ is primitive and the supplied algebraic logarithm is $\mu N_0$
[@AE23, Proposition 3.3(3) and Theorem 3.13]. Every temporary extraction and
later contraction must be compared with that count and with the transforms
of both actual involutions and the fixed root. The negative-discrepancy
obstruction above holds independently of $\mu$.

No component-count theorem, residue calculation, adapted-section theorem,
normalized conductor formula, global-dlt result, or section-ring contraction
is applied to the failed starting model. In particular, positive
$B_\kappa$-degree proves neither log canonicity nor adaptedness. This note
also does not deny that a genuinely divisorial birational Kulikov model may
exist; it rules out reaching one by the proposed **small log-crepant/MMP**
mechanism.

## Independent exact check

`verify_weighted_discrepancy.py` uses only Python integer arithmetic and
SymPy substitutions. It verifies both weighted charts for $m=1,2,3$, the
canonical and fibre multiplicity identities, the log discrepancies `-1` and
`-2`, the two blow-up monomial identities $x^6Y^4$ and $X^4y^6$, and the sign
invariance of both actual actions. Run:

```sh
python3 verify_weighted_discrepancy.py
```

The global non-log-canonicity deduction uses inversion of adjunction in the
reduced-divisor form of Odaka--Xu, *Log-canonical models of singular pairs
and its applications*,
[Corollary 1.2](https://arxiv.org/abs/1108.1996v2): log canonicity of
$(X,D)$ along a reduced Cartier divisor $D$ is equivalent to log canonicity
of its normalized adjunction pair. Here the normalization of $X_0$ is the
disjoint union of the two graph copies of
$S=\operatorname{Bl}_p(\mathbf P^1\times\mathbf P^1)$, and in codimension
one the conductor is exactly $2A'+2B'+3e$ on each copy. The coefficient
$2$ or $3$ itself rules out log canonicity; moreover
$$[2A'+2B'+3e]=2L_1+2L_2-e=-K_S,$$
as required by the trivial central dualizing class. Karu,
*Minimal models and boundedness of stable varieties*, Theorem 2.5,
arXiv:math/9804049, records the closely related KSB central-fibre criterion.
No HT35, Kulikov--Persson--Pinkham construction, or AEGS 4.6 is invoked to
construct or regularize a chamber.
