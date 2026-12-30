# Formulae

## Divisors and intersection numbers

For a @{term:def:cells/morphism} $f:Y\to X$ and a Cartier divisor $D$ whose @{term:def:pullback-of-divisor/pullback} is
defined, $f^*\OO_X(D)\cong\OO_Y(f^*D)$. If $f$ is a finite surjective
@{term:def:cells/morphism} of @{term:def:smooth-projective-surface/smooth-projective-surfaces} of @{term:def:degree-of-finite-morphism/degree} $d$, then
$$
f_*f^*D=dD,\qquad (f^*D\cdot f^*E)_Y=d(D\cdot E)_X.
$$
The second equality follows from the first and the projection formula.
For a smooth curve $C\subset X$, $(D\cdot C)=\deg\OO_X(D)|_C$
[@Bea96, Chapter I].

If distinct curves have local equations $a,b$ at an isolated intersection
point $p$ on a smooth surface, their local intersection multiplicity is
$\operatorname{length}(\OO_{X,p}/(a,b))$. It equals one precisely when
$a,b$ form a [regular]{.other-sense} system of parameters, which means the curves are
smooth and transverse at $p$ [@Bea96, Chapter I].

For a rank-$r$ vector bundle $E$ on a @{term:def:smooth-projective-surface},
Hirzebruch–Riemann–Roch gives
$$
\chi(E)=r\chi(\OO_X)+\frac12c_1(E)\cdot(c_1(E)-K_X)-c_2(E).
$$
On an @{term:def:enriques-surface} $K_X$ is numerically trivial and
$\chi(\OO_X)=1$. For @{term:def:rank-of-free-module/rank} two this becomes
$\chi(E)=2+\tfrac12c_1(E)^2-c_2(E)$.
On a @{term:def:k3-surface/k3-surface} $\chi(\OO_X)=2$ and $K_X=0$, so for any @{term:def:rank-of-free-module/rank} $r$
the formula is
$$
\chi(E)=2r+\frac12c_1(E)^2-c_2(E).
$$
For a line bundle $L$ this gives $\chi(L)=2+L^2/2$.

The exponential sequence identifies
$\operatorname{Pic}^0(X)=H^1(X,\OO_X)/\operatorname{im}H^1(X,\ZZ)$.
For a @{term:def:smooth-projective-surface} this is a complex [torus]{.other-sense} of dimension
$q(X)$; the @{term:def:codomain-of-a-map/image} of integral cohomology is a full @{term:def:lattice/lattice} (see [@Bea96, Chapter I]).

## Canonical and ramification divisors

::: {.proposition #prop:canonical-class-of-blowup title="Canonical class of a blowup"}

Let $X$ be a @{term:def:regular-scheme/nonsingular} variety, let $V\iscontainedin X$ be a @{term:def:regular-scheme/nonsingular} @{term:def:closed-subvariety/subvariety} of codimension $r\geq 2$, let $f\colon Y = \Bl_V X\to X$ be the blowup of $X$ along $V$, and let $E = f^{-1}(V)$.
Then
$$
K_Y = f^* K_X + (r - 1)E
$$
[@Har77, II Ex. 8.5(b)].
If $X$ is a @{term:def:smooth-projective-surface/nonsingular-projective-surface} and $V$ is a point, then $K_Y = f^*K_X + E$ and $K_Y^2 = K_X^2 - 1$ [@Har77, V.3.3].
:::

::: {.proof proves="prop:canonical-class-of-blowup"}

Work locally in smooth coordinates $x_1,\ldots,x_n$ with $V$ defined by $x_1=\cdots=x_r=0$. On the blowup chart $x_i=x_1t_i$ for $2\le i\le r$, the @{term:def:pullback-of-divisor/pullback} of $dx_1\wedge\cdots\wedge dx_n$ is $x_1^{r-1}\,dx_1\wedge dt_2\wedge\cdots\wedge dt_r\wedge dx_{r+1}\wedge\cdots\wedge dx_n$. The charts with the other distinguished coordinates give the same order $r-1$ along $E$; off $E$ the blowup is an @{term:def:isomorphism-of-objects/isomorphism}. Thus the relative @{term:def:canonical-bundle/canonical-divisor} is $(r-1)E$. For a surface blown up at a point, $E\simeq\mathbf P^1$, its normal bundle is $\mathcal O_{\mathbf P^1}(-1)$ from the blowup charts, and the restriction of any pulled-back line bundle to $E$ is trivial. Consequently $E^2=-1$ and $f^*K_X\cdot E=0$, giving $(f^*K_X+E)^2=K_X^2-1$.
:::

::: {.proposition #prop:ramification-formula-curves title="Canonical divisors under a finite separable morphism of curves"}

Let $k$ be an @{term:def:algebraically-closed-field}, and let $f\colon Y\to X$ be a finite separable @{term:def:cells/morphism} of [complete]{.other-sense} @{term:def:regular-scheme/nonsingular} curves over $k$.
The ramification divisor of $f$ is
$$
R \definedas \Sum_{p\in Y} \mathrm{len}\qty{\Omega_{Y/X, p}}\, p
.
$$
Then $K_Y \sim f^* K_X + R$ [@Har77, IV.2.3 and the definition before it].
:::

::: {.proof proves="prop:ramification-formula-curves"}

The @{term:def:exact-pair} of differentials is
$$
f^*\Omega^1_{X/k}\longrightarrow\Omega^1_{Y/k}\longrightarrow\Omega^1_{Y/X}\longrightarrow0.
$$
The first map is a nonzero map of line bundles because $f$ is separable, hence @{term:def:injective-map/injective}. At a point $p$, the local ring is a discrete valuation ring; in local generators the map is multiplication by a nonzero element with order equal to the [length]{.other-sense} of its @{term:def:kernel-cokernel/cokernel}. Thus its vanishing divisor is precisely $R$, so $\Omega^1_{Y/k}\simeq f^*\Omega^1_{X/k}\otimes\mathcal O_Y(R)$. Taking divisor classes proves the formula. This argument includes wild ramification, since it uses the [length]{.other-sense} of relative differentials rather than $e_p-1$.
:::
