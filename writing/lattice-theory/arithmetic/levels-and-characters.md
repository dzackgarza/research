# Levels, modularity, and discriminant characters {#sec-lattice-levels-characters}

::: {.definition #def:lattice-level title="Arithmetic level" defines="quadratic level; bilinear denominator; n-q-l|$N_q(L)$; n-b-l|$N_b(L)$"}

Let $L$ be a @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattice}.
Its @{term:def:lattice-level} is
$$
N_q(L)
\definedas
\min\theset{
N>0
\st
N\,\beta_{L_\bQ}(x,x)\in2\bZ
\text{ for every }x\in L^\#
}.
$$
Equivalently, after choosing an ordered @{term:def:based-module} with Gram matrix $G_L$, the matrix $N_q(L)G_L^{-1}$ is integral and its diagonal entries lie in $2\bZ$.
For @{term:def:even-lattice/even} $L$, this is the level used in the theory of theta series [@Han13; @SSP99].
Its @{term:def:lattice-level/bilinear-denominator} is the @{term:def:exponent-of-abelian-group/exponent} of the finite @{term:def:group/group} $L^\#/L$,
$$
N_b(L)\definedas\exp(L^\#/L),
$$
and
$$
N_q(L)\in\theset{N_b(L),\,2N_b(L)}.
$$
:::

::: {.definition #def:modular-lattice-global title="$N$-modular lattices" defines="$N$-modular lattice; n--modular|$N$-modular"}

Let $L$ be a @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattice} and $N>0$.
The @{term:def:lattice/lattice} is @{term:def:modular-lattice-global/n--modular} when there exists an isometry
$$
\phi\colon L^\#(N)\isoto L.
$$
Equivalently, the rational quadratic space $L_\bQ$ admits a similarity of multiplier $N$ carrying the @{term:def:metric-dual/dual-lattice} onto $L$ [@Que95].
For $N=1$ this is unimodularity.
:::

::: {.definition #def:lattice-bad-primes title="Bad primes of an integral lattice" defines="bad prime; l-b-f-p|$L_{\bF_p}$; bad-primes|bad primes; sigma-l|$\Sigma_L$"}

For a @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattice} $L$, define the set @{term:def:lattice-bad-primes/sigma-l} of @{term:def:lattice-bad-primes/bad-primes} by
$$
\Sigma_L
\definedas
\theset{p\text{ prime}\st p\mid2\disc{L}}.
$$
For every [odd]{.other-sense} prime $p\notin\Sigma_L$, the reduction
$$
L_{\bF_p}\definedas L\tensor_\bZ\bF_p
$$
is @{term:def:polarization/nondegenerate}.
:::

::: {.definition #def:lattice-discriminant-character title="The discriminant quadratic character" defines="discriminant quadratic character; delta-l|$\Delta_L$; chi-l|$\chi_L$; d-l|$d_L$"}

Let $L$ be a @{term:def:polarization/nondegenerate} integral @{term:def:lattice/lattice} of @{term:def:rank-of-free-module/rank} $2m$.
Set
$$
\Delta_L\definedas(-1)^m\disc{L}.
$$
Let @{term:def:lattice-discriminant-character/d-l} be the fundamental discriminant of $\bQ(\sqrt{\Delta_L})$, with $d_L=1$ when $\Delta_L$ is a square.
Define
$$
\chi_L\colon(\bZ/|d_L|\bZ)^\times\too\theset{\pm1},
\qquad
\chi_L(a)\definedas\qty{\frac{d_L}{a}},
$$
using the Kronecker symbol.
:::

::: {.proposition #prop:discriminant-character-finite-field title="Finite-field characterization"}

Let $p$ be an [odd]{.other-sense} prime with
$$
p\nmid2\disc{L}.
$$
Then $L_{\bF_p}$ is a @{term:def:polarization/nondegenerate} quadratic space of dimension $2m$, and
$$
\chi_L(p)=1
$$
exactly when
$$
L_{\bF_p}\isoto H^{\perp m}
$$
is @{term:def:split-form/split} (see [@CS10, Ch. 15]).
:::

::: {.proof}

The space $H^{\perp m}$ has discriminant $(-1)^m$, and @{term:def:polarization/nondegenerate} quadratic spaces over $\bF_p$ are classified by dimension and discriminant [@Ser73, Ch. IV §1.7, Prop. 5].
So $L_{\bF_p}$ is @{term:def:split-short-exact-sequence/split} exactly when $\Delta_L$ is a square modulo $p$.
The quotient $\Delta_L/d_L$ is a rational square and $p\nmid d_L$, so this holds exactly when $\qty{\frac{d_L}{p}}=1$, that is, when $\chi_L(p)=1$.
:::

## Theta series

::: {.proposition #prop:positive-lattice-theta-modularity title="Theta series of an even positive-definite lattice"}

Let $L$ be an @{term:def:even-lattice/even} positive-definite @{term:def:lattice/lattice} of @{term:def:rank-of-free-module/rank} $2m$ and quadratic
level (@def:lattice-level) $N=N_q(L)$. Its theta series is
$$
\Theta_L(\tau)
\definedas
\sum_{x\in L}e^{\pi i\tau\beta(x,x)}
=\sum_{n\geq0}r_L(n)q^n,
\qquad
r_L(n)=\#\theset{x\in L\st\beta(x,x)=2n},
\quad q=e^{2\pi i\tau}.
$$
It is a holomorphic modular form of weight $m$ on $\Gamma_0(N)$
with discriminant character $\chi_L$ of
@def:lattice-discriminant-character [@Han13, section on theta series].
The positive-definiteness assumption makes each coefficient finite.
For an @{term:def:definiteness/indefinite} @{term:def:lattice/lattice}, this unregularized series does not define
the same holomorphic modular form.
:::

::: {.proof}
Set $Q(x)=\beta(x,x)/2$.
Evenness makes $Q$ integer-valued, and @def:lattice-level gives exactly the least $N$ for which $NQ$ is integral on the @{term:def:metric-dual/dual-lattice}.
The @{term:def:definiteness/positive-definite} ellipsoids $Q(x)\leq n$ are compact, hence contain finitely many @{term:def:lattice/lattice} points.
Gaussian decay gives locally uniform convergence on the upper half-plane.
Apply Hanke's [Corollary 2.3.2](https://swc-math.github.io/aws/2009/09HankeNotes.pdf#page=29) to $Q$.
The [even]{.other-sense} @{term:def:rank-of-free-module/rank} $2m$ gives weight $m$ and trivial multiplier.
The character of the signed determinant $(-1)^m\det(\beta)$ is induced by the fundamental discriminant $d_L$, giving $\chi_L$ on the units modulo $N$.
For an @{term:def:definiteness/indefinite} form the negative @{term:def:closed-cone/cone} contains a rational vector and hence a nonzero @{term:def:lattice/lattice} vector $v$.
Along the multiples of $v$ the summands grow in absolute value, so the series fails to converge.
:::
