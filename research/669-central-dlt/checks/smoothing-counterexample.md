# The displayed two-end F4 family is not the accepted cusp-245 smoothing

## Result and scope

This is a **scoped acceptance-clause counterexample**, not a universal nonexistence theorem.
The comparison uses the actual algebraic punctured family, its two regular generic involutions and its pointwise-fixed rational root, as constructed in `../../669-marked-cusp245-arc/work/corrected-cusp245-marking.md`. It does not require the former regularity claim for an arbitrary $A$-section model. I test only the explicit family in `research/669-fixed-root-central-model/checks/component.md` and `checks/gluing.md`.

I prove:

1. its displayed two-end surface $X_t$ is reducible for every $t\ne0$, so it is not a punctured family of K3 surfaces;
2. none of the three nontrivial elements of its displayed Klein-four group has a smooth rational $(-2)$-curve as fixed locus for $t\ne0$;
3. consequently finite base change, simultaneous resolution, or any modification that is birational on the generic fibres cannot promote this displayed family to the accepted direct one-node Coble family while preserving the generic pair.

Thus the candidate satisfies neither the **genuine marked degeneration/direct Coble generic-family clause** of `prob:cusp2-equivariant-contraction` nor the **prescribed generic pair** clause of `prob:stable-proj`.  Its central quarter-point and conductor calculations remain valid abstract calculations.  This note does not prove that its central fibre has no other smoothing, that no cusp-245 model exists, or that the original global-dlt assertion is false.

## 1. The exact object being tested

Let $Y=\mathbf F_4$, with negative section $C$ and ruling fibre $F$, so
$$C^2=-4,\qquad C.F=1,\qquad F^2=0,\qquad K_Y=-2C-6F.$$
Put $M=C+6F$.  The displayed double covers $\pi_t:S_t\to Y$ are
$$z^2=a(x)w^2+c_t(x),\qquad
 a=x^4+1,\qquad
 c_t=q\big((x-1)^2+t(x+1)^2\big),\qquad
 q=\sum_{k=0}^5x^{2k},$$
with transitions $x'=x^{-1}$, $w'=w/x^4$, $z'=z/x^6$.  Their commuting regular involutions are
$$\delta(x,w,z)=(x,w,-z),\qquad
 \sigma(x,w,z)=(x^{-1},-w/x^4,-z/x^6).$$
After shrinking the base, $S_t$ is smooth for $t\ne0$, and $S_0$ has one $A_1$ point.  On the minimal resolution $V\to S_0$, the exceptional curve $E_0$ is pointwise fixed by $\sigma$.  The noncentral smoothness can be checked directly: $q$ is squarefree, $r_t=(x-1)^2+t(x+1)^2$ has discriminant $-16t$, and
$$\operatorname{Res}(q,r_t)=4(t-3)^2(t-1)^2(3t-1)^2(t^2-14t+1)^2,$$
$$\operatorname{Res}(a,c_t)=16(t^2-6t+1)^2.$$
Away from the finitely many zeros of these resultants, $c_t$ is squarefree and prime to $a$.  The branch-curve Jacobian criterion therefore proves smoothness in the finite chart; reciprocity and transversality at $C$ give the other charts.

The elliptic boundary $E=\pi_t^{-1}C$ is independent of $t$.  Near $C$, put $u=w^{-1}$ and $s=z/w$; then
$$E=(u=0,\ s^2=a(x)),\qquad
 \sigma(x,u,s)=(x^{-1},-x^4u,s/x^2),\qquad
 \delta(x,u,s)=(x,u,-s).$$
The second end is $W=\mathbf P^1\times\mathbf P^1$, into which $E$ is embedded as a $(2,2)$ curve.  The glued surface is
$$X_t=S_t\cup_E W.$$
For $t=0$, replace $S_0$ by its resolution $V$.  Both involutions extend to $W$ and glue.  The following properties of the descended actions are direct consequences of the two displayed degree-two pencils on $E$:

* on the first projection, $\bar\delta$ is trivial and $\bar\sigma$ is nontrivial;
* on the second projection, both $\bar\delta$ and $\bar\sigma$ are nontrivial;
* $\bar\delta$ fixes two ruling fibres, while $\bar\sigma$ has four fixed points, all on $E$;
* $\delta\sigma|_E$ is a nonzero translation, hence has no fixed point.

The last statement also follows directly from elliptic-curve automorphisms: a point-fixing involution is an elliptic involution, the product of two commuting elliptic involutions is a translation, and if that translation had a fixed point it would be zero, forcing $\delta|_E=\sigma|_E$.  This is impossible because their fixed-point sets are disjoint: $\delta|_E$ fixes the four points with $a(x)=0$, whereas $\sigma|_E$ fixes four points over $x=\pm1$.

## 2. Generic reducibility cannot be repaired by the allowed comparisons

For every $t\ne0$, $S_t$ and $W$ are distinct integral surfaces, and $E$ is a proper closed curve in each.  Hence $S_t$ and $W$ are the two irreducible components of $X_t$.  In particular $X_t$ is not a smooth irreducible K3 surface.

A finite substitution $t=s^r$ changes neither the equations nor the component count on any fibre with $s\ne0$. The simultaneous $A_1$-resolution on the first component, followed by the same gluing to $W$ along $E$, is an isomorphism over the punctured base because $S_t$ is smooth there. The glued fibres $S_t\cup_E W$ retain their crossing along $E$.

More generally, no modification that is **birational on generic fibres** can make $X_t$ an integral K3 surface.  A birational identification restricts to an isomorphism of dense open subschemes.  A dense open of $X_t$ meets both $S_t$ and $W$, hence is reducible; a dense open of an integral K3 surface is integral.  A modification that does not preserve this generic birational type does not preserve the prescribed generic pair and is not the requested comparison.

This argument is deliberately limited to the displayed family.  It leaves open the existence of a different smoothing of the central two-end scheme.

## 3. Complete generic fixed-locus table for the displayed Klein-four group

The displayed nontrivial automorphisms are $\delta$, $\sigma$ and $\delta\sigma$.  For every $t\ne0$ in the shrunken base, their fixed loci on the two ends are as follows.

| automorphism | fixed locus on $S_t$ | fixed locus on $W$ | divisorial type |
|---|---|---|---|
| $\sigma$ | four points on $E$ | the same four points on $E$ | none |
| $\delta$ | the ramification curve $R_t$, of genus $7$ | two ruling fibres, each of square $0$ | genus $7$, or rational of square $0$ |
| $\delta\sigma$ | four points off $E$ | four points off $E$ | none |

On the glued surface the $\sigma$-fixed points coincide at the conductor.  The $\delta\sigma$ calculation gives eight isolated points in total.  In particular, no displayed involution has a smooth rational $(-2)$-curve as a fixed component.

### 3.1 The involution $\sigma$

In a finite chart, fixedness gives
$$x^2=1,\qquad w=-w,\qquad z=-z,$$
so $w=z=0$ and the cover equation forces $c_t(x)=0$.  But exact expansion gives
$$c_t(1)=24t,\qquad c_t(-1)=24,$$
both nonzero for $t\ne0$.  The reciprocal chart has the same formulas.

Near $C$, fixedness forces $x=\pm1$ and $u=0$, with no condition on $s$ beyond the equation of $E$.  Thus
$$s^2=a(\pm1)=2,$$
giving two points over each of $x=1$ and $x=-1$.  They are distinct from the four $\delta$-fixed points, which lie over the roots of $a$.

To locate the four $\bar\sigma$-fixed points on $W$, note first that each nontrivial factor involution has two fixed points, so there are exactly four fixed coordinate pairs.  On $E$, consider either of the two first-pencil values fixed by the descended action $\bar\sigma$.  Its $p_1$-fibre is $\{x,\delta x\}$.  The two points cannot be exchanged by $\sigma$, since $\sigma x=\delta x$ would imply $\delta\sigma(x)=x$, contradicting the fixed-point-free translation.  Hence both are fixed by $\sigma$.  This gives four distinct $\sigma$-fixed points on $E$, and their embedded images exhaust the four fixed coordinate pairs on $W$.

### 3.2 The deck involution $\delta$

On the smooth double cover $S_t$, the fixed divisor is precisely its reduced ramification divisor $R_t$, isomorphic to the smooth branch divisor $B_t\in|2M|$.  Since $M$ is ample, $B_t$ is connected.  Here
$$M^2=C^2+12C.F=8,\qquad M.C=C^2+6C.F=2.$$
Because $R_t\sim\pi_t^*M$, $E=\pi_t^*C$, $K_{S_t}=-E$ and $\deg\pi_t=2$,
$$R_t^2=2M^2=16,\qquad R_t.E=2M.C=4.$$
Adjunction therefore gives
$$2g(R_t)-2=R_t^2+K_{S_t}.R_t=16-4=12,$$
so $g(R_t)=7$.

On $W$, $\bar\delta$ is trivial on the first factor and a nontrivial involution on the second.  Its two fixed ruling fibres are smooth rational curves whose self-intersection is zero.  Hence neither the $S_t$ nor the $W$ part of its fixed divisor is a rational $(-2)$-curve.

### 3.3 The product $\delta\sigma$

Near $C$ and on $E$,
$$\delta\sigma(x,u,s)=(x^{-1},-x^4u,-s/x^2).$$
A fixed point on $E$ would require $s=-s$ and $s^2=a(\pm1)=2$, impossible.  This agrees with the translation argument above.

In a finite chart,
$$\delta\sigma(x,w,z)=(x^{-1},-w/x^4,z/x^6).$$
Fixedness gives $x=\pm1$ and $w=0$, but leaves $z$ free.  The cover equation becomes
$$z^2=c_t(\pm1),$$
whose right-hand sides are $24t$ and $24$.  Thus there are exactly two points over each of $x=\pm1$, all off $E$.

On $W$, the first-factor action of $\bar\delta\bar\sigma$ is nontrivial.  If its second-factor action were trivial, its fixed locus would contain ruling fibres.  Every ruling fibre meets the $(2,2)$ curve $E$, so this would produce a fixed point of $\delta\sigma|_E$, a contradiction.  Therefore both factor actions are nontrivial involutions.  Each has two fixed points on $\mathbf P^1$, so $\bar\delta\bar\sigma$ has exactly four fixed points on $W$.  None lies on $E$.

## 4. Why the central fixed root does not repair the generic obstruction

At $t=0$, resolving the $A_1$ point creates the pointwise $\sigma$-fixed rational $(-2)$-curve $E_0$.  This is a genuine central fixed curve, but it is not the specialization of a relative $\sigma$-fixed divisor over the punctured displayed family: Section 3 proves that no such divisor exists.

Finite base change does not change the generic fixed-locus computation.  Simultaneous resolution is an isomorphism on the already smooth noncentral fibres.  Relabelling $\sigma$ as $\delta$ or $\delta\sigma$ also fails by the fixed-locus table.  Consequently this example does not contradict the restricted no-jump theorem for a regular action on a smooth total semistable family: that theorem's hypotheses are not satisfied by the displayed $A_1$-degeneration family.

Supplying the central equations $E_0^2=-2$, $\psi^*C_0=2E_0$ and the $\frac14(1,1)$ quotient therefore does not identify a member of the accepted direct one-node family.

## 5. Exact acceptance clauses and unchanged conclusions

### `prob:cusp2-equivariant-contraction`

The failed clause is the initial requirement to construct the **“genuine marked cusp-$2$ Type II degeneration ... with its direct Coble involution”** and then obtain the required contraction after permitted base change and modifications.  The displayed candidate fails before the central contraction: its generic fibres are reducible non-K3 surfaces, and its displayed group has no generic fixed rational $(-2)$-root.  Hence its central quarter point cannot be used as evidence that its quotient agrees with the accepted KSBA limit as the Heegner parameter tends to zero.

The local statement
$$\psi^*C_0=2E_0,\qquad C_0^2=-4,$$
and the fact that $C_0$ contracts over a $\frac14(1,1)$ point are not refuted.  No branch divisor is inserted through that point.

### `prob:stable-proj`

The failed clause is **“prove that the output is the stable family with the prescribed generic pair.”**  Relative generation, flat quotients and Proj base change preserve the generic input; they cannot turn the displayed reducible generic cover into the accepted K3 cover.  The abstract stable pairs may therefore be studied in their own right, but their relative Proj is not a computation of the accepted stable limit without a separate generic-family identification.

### What is not decided

This is not a counterexample to `qst:coble-global-dlt-realization`, to condition (A), to stable-root purity, to the actual cusp-245 conductor problem, or to the existence of some other modified model.  The abstract Ferrand conductor, four branch points and volume computations remain scoped results.  To use them at cusp 245 one must first supply a genuine smoothing/comparison satisfying the generic root and K3 hypotheses, then transport the fixed loci and conductor through that comparison.  No central branch formula is inferred here from a diagram or from regularity on another model.

## 6. Independent exact computation and hand check

The script `verify_smoothing_obstruction.py` uses exact SymPy arithmetic only.  Run:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 verify_smoothing_obstruction.py
```

Its output is retained in `verify_smoothing_obstruction.out` and includes:

```text
x^4*a(1/x)-a = 0
x^12*c_t(1/x)-c_t = 0
x^12*F(sigma(x,w,z))-F = 0
c_t(1) = 24*t ; c_t(-1) = 24
a(1) = 2 ; a(-1) = 2
Res(q,r_t) = 4*(t - 3)**2*(t - 1)**2*(3*t - 1)**2*(t**2 - 14*t + 1)**2
Res(a,c_t) = 16*(t**2 - 6*t + 1)**2
gcd(q,q') = 1
t=1/10: gcd(a,c_t) = 1
t=1/10: gcd(c_t,c_t') = 1
t=0: gcd(c_0,c_0') = x - 1
discriminant_x((x-1)^2+t(x+1)^2) = -16*t
M^2 = 8 ; M.C = 2
R^2 = 16 ; R.E = 4
2g(R)-2 = R^2+K_S.R = 12 ; hence g(R) = 7
ALL EXACT CHECKS PASSED
```

The small hand check is visible without computation: $q(1)=q(-1)=6$ gives $c_t(1)=6(4t)=24t$ and $c_t(-1)=6(4)=24$.  Likewise $M^2=-4+12=8$, $M.C=-4+6=2$, and adjunction gives $2g-2=16-4=12$.  These are exactly the facts separating the central $A_1$ fixed-root jump from the noncentral fixed loci.
