# The accepted arc's actual normalized formal double cover

## Result and limit

This note concerns only the accepted cusp-245 family itself. It supersedes the
separate split-square test as evidence: that test was an unrealized method and
makes no assertion about this arc.

Let $R=\mathbf C[[t]]$, $K=\mathbf C((t))$, and let
$\widehat X_K\to\operatorname{Spec}K$ be the accepted resolved one-node K3
fibre, with its actual commuting nonsymplectic involutions, degree-four class,
and pointwise-cover-fixed exceptional curve $E_K$. Its Horikawa structure has
an $A_1$-contraction $X_K^\sharp$ and a finite degree-two map
$\pi_K:X_K^\sharp\to Y_K$, where $Y=\mathbf P^1\times\mathbf P^1$. Write
$\iota_{\rm dP}$ for the deck involution, $\iota_{\rm Co}$ for the other actual
involution, and $\tau$ for its action on $Y$.

**Theorem 1 (actual normalized integral cover).** There are
$$
 f\in H^0(Y,\mathcal O_Y(4,4))^\tau\otimes_{\mathbf C}R,
 \qquad f(0)\ne0,
$$
a parity $\delta\in\{0,1\}$, and a finite flat projective $R$-scheme
$$
 \mathfrak C^\sharp
 =\underline{\operatorname{Spec}}_{Y_R}
   (\mathcal O_{Y_R}\oplus\mathcal O_Y(-2,-2)w),
 \qquad w^2=t^\delta f,
$$
with the following properties.

1. Over $K$, a rescaling $w=\lambda z$ in the cover coordinate identifies
   $\mathfrak C^\sharp_K$ with the accepted $X_K^\sharp$, including its two
   involutions. Thus the generic marked pair and exact $N_0$ are unchanged;
   no substitution $t=s^r$ is made.
2. The extensions $w\mapsto-w$ over $\operatorname{id}_Y$ and
   $w\mapsto-w$ over $\tau$ are the two regular commuting involutions on
   $\mathfrak C^\sharp$.
3. $\omega_{\mathfrak C^\sharp/R}\simeq\mathcal O_{\mathfrak C^\sharp}$ by
   the finite-double-cover formula.
4. If $\delta=1$, the central scheme has local equation $w^2=0$ and is
   nonreduced. If $\delta=0$, its equation is $w^2=f(0)$, but no smoothness,
   reduced SNC, or Type-II conclusion about this particular central scheme is
   inferred.

This is not the requested Kulikov/divisor model. It supplies an explicit
actual degeneration of the accepted generic cover and isolates the precise
modification problem at its central fibre.

## Proof

The formal Horikawa branch datum is a nonzero
$$
 F\in V_K,\qquad
 V=H^0(Y,\mathcal O_Y(4,4))^\tau,
$$
and the accepted singular cover is $z^2=F$ in the square root
$L=\mathcal O_Y(2,2)$ of $\mathcal O_Y(4,4)$. This is part of the actual
one-node double-cover family, not a new family inferred from its period.
Choose a fixed $\mathbf C$-basis of $V$. Let $v\in\mathbf Z$ be the least
$t$-order of the finitely many coefficients of $F$, and put
$$
 f=t^{-v}F\in V_R.
$$
At least one coefficient of $f$ is a unit, hence $f(0)\ne0$. Define
$\delta\in\{0,1\}$ by $v\equiv\delta\pmod2$ and put
$\lambda=t^{(\delta-v)/2}$. Then $\lambda\in K^\times$ and
$$
 (\lambda z)^2=t^{\delta-v}F=t^\delta f.
$$
Consequently $w=\lambda z$ gives the displayed integral algebra and property
(1). This operation is only a scalar change in the cover coordinate, not a
base change or a different quadratic twist over $K$.

The two original involutions send $z$ to $-z$ and act respectively by
$\operatorname{id}_Y$ and $\tau$. Since $\lambda$ is a scalar in $K$, the same
formulas hold for $w$ on the generic cover. They preserve $t^\delta f$ because
$f$ is $\tau$-invariant, and extend regularly to the displayed integral
algebra. Their composition and inverse relations persist on the generic and
integral models, proving (2).

For a finite flat double cover with square root $L$, relative duality and
adjunction give
$$
 \omega_{\mathfrak C^\sharp/R}
 \simeq\pi^*(\omega_{Y_R/R}\otimes L).
$$
Here $\omega_{Y_R/R}=\mathcal O_{Y_R}(-2,-2)$ and
$L=\mathcal O_{Y_R}(2,2)$, so the pullback is trivial. This is the same formula
used fibrewise in the accepted direct projective construction; no SNC claim is
being made. Assertion (4) is immediate from substituting $t=0$. $\square$

## The exact missing lemma for this actual representative

Let $(f,\delta)$ be the data produced by Theorem 1. What the double-cover
method still requires is the following single statement.

> **(ARC-SEMISTABLE)** For this actual $R$-model $\mathfrak C^\sharp$, there is
> a proper birational model $\mathfrak X\to R$, isomorphic over $K$ to the
> accepted resolved family, such that $\mathfrak X$ is regular, its central
> fibre is reduced SNC, its relative canonical is trivial, both actual
> involutions are regular, and there is an invariant relatively big/nef
> effective positive multiple/section change of $B_\kappa$ whose central
> divisor contains no component, double curve or triple point, retaining the
> effective closure of $E_K$.

Such a model would automatically have exact $N_0$ by property (1), and would
be Type II by the accepted monodromy certificate. Theorem 1 supplies no part
of ARC-SEMISTABLE beyond the generic identification and a $K$-trivial starting
cover. In particular:

* The theorem does not determine $(f(0),\delta)$ from the period selection.
* When $\delta=1$, the natural central cover itself already fails reducedness.
* When $\delta=0$, no general argument supplied here makes its central cover
  regular or reduced SNC, resolves the horizontal one-node section
  simultaneously, or extends the two actions to a chosen crepant resolution.
* It does not produce an adapted section or transport $E_K$ through such a
  resolution.

Accordingly, the explicit double-cover direction ends with this actual
arc-specific missing lemma, not with a model and not with a purported
nonexistence theorem. Any further construction must work with this normalized
$f$ (or prove a different integral representative is isomorphic over the same
$K$) and verify ARC-SEMISTABLE directly.
