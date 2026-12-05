# Scoped counterexample: the displayed $F_4$ family is not the accepted cusp-245 smoothing

## 0. Claim and scope

The explicit component family in `research/669-fixed-root-central-model/checks/component.md`, and its two-end gluing in `checks/gluing.md`, cannot be identified with the accepted marked family by finite base change and simultaneous resolution. The obstruction is already on the punctured fibres: none of the three nonidentity involutions has the required relative pointwise-fixed rational $(-2)$-curve. The glued punctured fibres are, independently, reducible.

Thus the exact false clause for this proposed candidate is the **genuine smoothing/comparison with the direct one-node Coble family and its relative fixed curve**, required by `prob:cusp2-equivariant-contraction` and requirement (1) of the present task. This is not a universal nonexistence assertion and not a counterexample to `qst:coble-global-dlt-realization`. The central $A_1$, quotient discrepancy, $\frac14(1,1)$, Ferrand-pushout and conductor computations remain valid only on the abstract countermodel.

The comparison input is the actual algebraic punctured family in `../../669-marked-cusp245-arc/work/corrected-cusp245-marking.md`, with its reference-fibre full marking, two regular generic involutions and relative pointwise-fixed root. The counterexample uses these generic facts; it does not assume an unramified stable completion or regularity on an arbitrary $A$-section model.

## 1. Complete fixed-locus check on the component family

Let $Y=\mathbf F_4$, with negative section $C$ and fibre $F$, and put $M=C+6F$. On $Y-C=\operatorname{Tot}\mathcal O_{\mathbf P^1}(4)$, use $x'=x^{-1}$ and $w'=w/x^4$. The family is
$$
S_t:\quad z^2=a(x)w^2+c_t(x),\qquad z'=z/x^6,
$$
where
$$
a=x^4+1,\qquad q=\sum_{j=0}^5x^{2j},\qquad
c_t=q\big((x-1)^2+t(x+1)^2\big).
$$
Reciprocity, $x^4a(x^{-1})=a(x)$ and $x^{12}c_t(x^{-1})=c_t(x)$, makes the equations global. Write
$$
\delta(x,w,z)=(x,w,-z),\qquad
\sigma(x,w,z)=(x^{-1},-w/x^4,-z/x^6),\qquad
\tau=\delta\sigma.
$$
These commute and have order two. After shrinking the base, $S_t$ is smooth for $t\ne0$.

### 1.1 The involution $\sigma$

In a finite base chart, the fixed-point equations are $x=x^{-1}$, $w=-w/x^4$ and $z=-z/x^6$; hence $x=\pm1$ and $w=z=0$. On $S_t$ this would require $c_t(x)=0$, but direct substitution gives
$$
\boxed{c_t(1)=24t,\qquad c_t(-1)=24.}
$$
Hence there is no finite-chart fixed point for $t\ne0$. The reciprocal chart gives the same conclusion.

At $w=\infty$, put $u=w^{-1}$ and $s=z/w$. The whole preimage of the negative section is
$$
E:\quad u=0,\qquad s^2=a(x),
$$
and $\sigma|_E(x,s)=(x^{-1},s/x^2)$. Exactly two points over each of $x=\pm1$ are fixed, since $a(\pm1)=2$. Thus, for every $t\ne0$,
$$
\operatorname{Fix}(\sigma_t)=\{4\text{ points on }E\}.
$$
There is no fixed divisor. For a small hand check, $c_{1/10}(1)=12/5$ and $c_{1/10}(-1)=24$.

### 1.2 Relabelling to $\delta$ or $\tau$ does not help

The fixed divisor of the deck involution $\delta$ is the smooth ramification curve $R_t$ of $S_t\to Y$. Here $R_t\sim\pi_t^*M$, $K_{S_t}=-E$, $R_t^2=16$ and $R_t.E=4$. Adjunction gives
$$
2g(R_t)-2=R_t.(R_t+K_{S_t})=16-4=12,
$$
so $g(R_t)=7$, not zero. On the second glued component $W=\mathbf P^1\times\mathbf P^1$, the only $\delta$-fixed divisors are the two ruling fibres described in `gluing.md`; their squares are $0$, not $-2$.

Next,
$$
\tau(x,w,z)=(x^{-1},-w/x^4,z/x^6).
$$
In a finite chart, fixedness gives $x=\pm1$ and $w=0$, while $z$ is unrestricted by the involution. The cover equation leaves only the two values $z=\pm\sqrt{c_t(x)}$ for each $x$. These are isolated points because $c_t(\pm1)\ne0$ for $t\ne0$. On $E$, fixedness would force $s=-s/x^2=-s$, hence $s=0$, contradicting $s^2=a(\pm1)=2$. The reciprocal chart adds nothing. Therefore $\tau$ also has no fixed divisor on $S_t$.

For completeness on $W$, the first-pencil quotient action of $\tau$ is nontrivial. If its second-pencil quotient action were trivial, $\tau$ would fix ruling fibres; each would meet $E$, contradicting the fixed-point-free computation just made on $E$. Hence both quotient actions are nontrivial and $\tau$ has only isolated fixed points on $W$ as well. Thus no nonidentity element of the displayed Klein-four group has a generic fixed rational $(-2)$-curve, even on the glued object.

## 2. Base change and simultaneous resolution cannot repair this

Make any finite substitution $t=s^r$. On every punctured fibre the same calculation applies, since
$c_{s^r}(1)=24s^r\ne0$ and $c_{s^r}(-1)=24\ne0$. Simultaneous resolution is an isomorphism on these already smooth generic component fibres. It therefore cannot create a relative effective divisor pointwise fixed by $\sigma$, $\delta$, or $\tau$. A comparison with the accepted punctured family would transport its actual relative pointwise-fixed root to exactly such a divisor.

The companion gluing has a second independent defect as a proposed smoothing: it sets
$$
X_t=S_t\cup_E W
$$
for every $t$. Every $X_t$ is reducible, whereas the accepted punctured fibres are smooth K3 surfaces. A Ferrand pushout of these reducible fibres does not turn the displayed component deformation into that K3 family.

The central exceptional curve does not change the conclusion. At $t=0$, $c_0=q(x-1)^2$, and the unique node at $p=(1,0,0)$ has quadratic part $2w^2+6(x-1)^2$. The derivative of $\sigma$ on $(x-1,w,z)$ is $-\mathrm{id}$. On the ambient blowup, its projectivized tangent action is trivial, so the exceptional $(-2)$-curve $E_0$ is pointwise fixed. This proves that $E_0$ is an **acquired central fixed curve**, not the specialization of a relative fixed divisor in the displayed family. Consequently the valid abstract identities $\psi^*C_0=2E_0$ and $C_0^2=-4$, and the later quarter contraction, cannot supply the missing comparison.

## 3. The monodromy index must also be compared

The actual algebraic family's full logarithm is \(mN\), where the
central subgroup index, curve contact and all later local
ramification indices are recorded in the owning construction.
The analytic chart certificate separately realizes the primitive
translation \(N\); it does not show that the algebraic completion
has \(m=1\).

[@AE23, arXiv:2101.12186v3, Theorem 3.13] relates the divisibility of the Type II
invariant to the number of double curves in a Kulikov model.
For the primitive full pair defining \(N\), logarithm \(mN\)
therefore gives \(m\) double curves and \(m+1\) components.
The two-end shape \(V\cup_E W\) has the primitive count.
A proposed comparison as Kulikov models must match this integer.
A stable contraction can change component counts, so this count
does not alone decide a comparison of stable models. The generic
fixed-locus and reducibility obstructions in Sections 1--2
remain valid for every \(m\).

Its Euler characteristic is compatible as well. On $\mathbf F_4$,
$$
K_Y=-2C-6F,\qquad M=C+6F,\qquad M^2=8,\qquad M.C=2.
$$
For noncentral $t$, the branch curve $B_t\in|2M|$ is smooth and
$$
2g(B_t)-2=(2M+K_Y).2M=12,
$$
so $g(B_t)=7$ and $e(B_t)=-12$. The finite double-cover formula gives
$$
e(S_t)=2e(\mathbf F_4)-e(B_t)=8+12=20.
$$
A one-$A_1$ smoothing has $e(S_t)=e(S_0)+1$, and minimal resolution replaces the singular point by $\mathbf P^1$, adding one again. Hence $e(V)=20$. With $e(W)=4$ and $e(E)=0$,
$$
e(V\cup_E W)=20+4=24.
$$
The same number results from the nearby-fibre calculation on the smooth central stratum, since the double curve is elliptic. This Euler equality does not determine the monodromy index or supply the failed fixed-locus/smoothing comparison.

## 4. Exact acceptance diagnosis

For a proposal asserting that these displayed equations are the actual cusp-245 construction, the following necessary clause is false:

> Its punctured part is the accepted resolved one-node K3-cover family with the prescribed involutions and relative pointwise-fixed exceptional $(-2)$-curve, and the displayed central component/gluing is obtained from that family by permitted base change and central modification.

Sections 1--2 disprove this clause before any central quotient calculation. Accordingly, no central conductor, discrepancy, normalized component, stable Proj, gluing parameter or four-point coordinate of this countermodel can be transferred to the accepted family without a different actual smoothing and a proved comparison map.

This says nothing against other cusp-245 models. It does not assert adaptedness from monodromy, absence of new central ramification, stable-root purity, or genus zero. All old arc retractions remain intact.

## 5. Independent exact computation

From `.ultramath/smx7058t4/m6`, run
```sh
PYTHONDONTWRITEBYTECODE=1 python3 -u verify_scoped_counterexample.py
```
The retained `verify_scoped_counterexample.out` has exit status $0$ and `TOTAL 16 PASS`. It checks reciprocity, involution identities, all finite/boundary fixed-value obstructions, the $t=1/10$ hand check, the central node, the genus-seven adjunction computation, and the Type II/Euler cross-check. No suite, rendering, compilation or QC gate was run.
