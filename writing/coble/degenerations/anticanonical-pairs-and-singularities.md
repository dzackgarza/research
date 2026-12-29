# Anticanonical pairs, charge, and MMP singularities

## Anticanonical pairs and their charge

::: {.definition #def:anticanonical-pair defines="anticanonical pair; length of an anticanonical pair; labeled anticanonical pair; anticanonical-pairs|anticanonical pairs; length; labeled; boundary component; boundary components; anticanonical-pairs-2|Anticanonical Pairs" title="Anticanonical pairs"}

An @{term:def:anticanonical-pair} $(V, D)$ consists of a smooth rational surface $V$ and a divisor $D\in\abs{-K_V}$ that is a reduced cycle of rational curves $D = \sum_{i=1}^r D_i$, with $i$ taken mod $r$, together with an @{term:def:free-module-orientation/orientation} of $D$.
For $r\geq 2$, each $D_i$ is a smooth rational curve, and $D_i$ meets $D_{i\pm1}$ transversally.
For $r = 1$, $D = D_1$ is an @{term:def:irreducible-closed-subset/irreducible} @{term:def:nodal-enriques-surface/nodal} curve.
The integer $r = r(D)$ is the @{term:def:anticanonical-pair/length} of $D$.
The pair is @{term:def:anticanonical-pair/labeled} if the components of $D$ are indexed as above [@Fri15, Sec. 1].
:::

::: {.definition #def:charge defines="charge; q-v-d|$Q(V,D)$; charges|charges" title="Charge of an anticanonical pair"}

Let $V$ be a smooth surface and let $D$ be a reduced effective cycle of rational curves on $V$, with $r(D)$ @{term:def:irreducible-closed-subset/irreducible} components.
The @{term:def:charge} of $(V, D)$ is
$$
Q(V, D) \definedas 12 - D^2 - r(D)
$$
[@FM83, Def. 3.1; @Fri15, Def. 1.1].
If $D = \Sum_{j=1}^{r} D_j$ is a cycle of $r\geq2$ smooth rational curves meeting transversally, then $D^2 = \Sum_j D_j^2 + 2r$, and so
$$
Q(V, D) = 12 - \Sum_j \qty{ D_j^2 + 3 }
.
$$
:::

::: {.proposition #prop:charge-under-blowup title="Charge under blowup"}

Let $(V, D)$ be an @{term:def:anticanonical-pair} whose divisor $D$ is a cycle of rational curves.

- Corner blowups, at nodes of $D$ (points where two components of $D$ meet), preserve the @{term:def:charge}.

- Interior blowups, at smooth points of $D$ (points lying on a single component of $D$), increase the @{term:def:charge} by $1$

[@Fri15, Lem. 2.2(iii)].
Moreover, $Q(V, D)\geq0$, and $Q(V, D) = 0$ if and only if $(V, D)$ is toric [@Fri15, Lem. 2.7].
:::

::: {.proof}
If $\pi$ is the blowup with exceptional curve $E$, the new boundary is $\pi^*D-E$ in both cases.
At a corner it contains $E$ in addition to the @{term:def:strict-transform}, and at a smooth point it is just the @{term:def:strict-transform}.
Its square is $D^2-1$, while its @{term:def:anticanonical-pair/length} increases by one at a corner and stays fixed otherwise.
Substitution in @def:charge gives the two changes.
The nonnegativity and characterization of equality for a rational anticanonical cycle are [@Fri15, Lemma 2.7].
:::

::: {.definition #def:toric-model-anticanonical title="Toric models of anticanonical pairs" defines="toric model; toric-models|toric models; initial-toric-models|Toric models"}

A @{term:def:toric-model-anticanonical} of an @{term:def:anticanonical-pair} $(V,D)$ is a diagram of pairs
$$
(V,D) \longleftarrow (V',D') \longrightarrow (\bar V,\bar D),
$$
where $(\bar V,\bar D)$ is a smooth toric surface with its toric boundary, $V'\to V$ is a sequence of corner blowups at nodes of $D$, and $V'\to\bar V$ is the contraction of the exceptional curves of a sequence of interior blowups at smooth points of the boundary. The boundary on the corner blowup is the reduced @{term:def:codomain-of-a-map/inverse-image}; on an interior blowup it is the @{term:def:strict-transform} (see [@AE22, §6.1]).

The diagram gives a birational map $V\dashrightarrow\bar V$ through their common model $V'$. The intermediate $V'$ need not be toric: its map to the toric surface contracts curves created by interior blowups.
:::

::: {.theorem #thm:anticanonical-toric-model title="Existence of toric models"}

Every @{term:def:anticanonical-pair} admits a @{term:def:toric-model-anticanonical} as in @def:toric-model-anticanonical [@AE22, §6.1].
:::

::: {.proof}

This is [@AE22, Lem. 6.3], which is [@GHK15, Prop. 1.3].
:::

::: {#fig-anticanonical-interior-blowups .figure}
\input{tikz/dissertation/NontoricBlowups.tikz}

Nine interior blowups of the toric boundary of $\PP^1\times\PP^1$; the exceptional curves are drawn on the right.
:::

::: {.proposition #prop:charge-counts-interior-blowups title="Charge counts interior blowups"}

For any @{term:def:toric-model-anticanonical} of $(V,D)$, the number of interior blowups is $Q(V,D)$.
:::

::: {.proof}

The toric pair $(\bar V,\bar D)$ has @{term:def:charge} $0$ by @prop:charge-under-blowup. Each interior blowup raises @{term:def:charge} by $1$, and each corner blowup [preserves]{.other-sense} it. Thus the @{term:def:charge} of $(V',D')$ is the number of interior blowups and equals the @{term:def:charge} of $(V,D)$ [@AE22, §6.1].
:::

::: {.example #ex:nine-interior-blowups title="Nine interior blowups of $\PP^1\times\PP^1$"}

Let $D$ be the four toric boundary curves on $\PP^1\times\PP^1$. Blow up nine distinct smooth points of $D$, away from its nodes, and let $D'$ be its @{term:def:strict-transform}. The pair $(V',D')$ is anticanonical and has @{term:def:charge} $9$ by @prop:charge-counts-interior-blowups.
:::

::: {.theorem #thm:friedman-miranda-charge title="Friedman--Miranda charge theorem"}

Let $\mcx \to (C, 0)$ be a Type III Kulikov degeneration of $K3$ surfaces with central @{term:def:base-scheme/fiber}
$$
\mcx_0 = \Union_{i=1}^n V_i
.
$$
Let $\tilde V_i$ be the normalization of $V_i$, and let $\tilde D_i$ be the @{term:def:codomain-of-a-map/inverse-image} in $\tilde V_i$ of the double curve of $\mcx_0$ on $V_i$, so that each $(\tilde V_i, \tilde D_i)$ is an @{term:def:anticanonical-pair}.
Then the sum of the @{term:def:charge/charges} of all components is exactly $24$:
$$
\Sum_{i=1}^n Q(\tilde V_i, \tilde D_i) = 24
$$
[@FM83, Prop. 3.7].
:::

::: {.proof}
Noether's formula on the rational surface $\tilde V_i$ gives $e(\tilde V_i)=12-\tilde D_i^2$.
A cycle of $r$ rational curves has Euler [characteristic]{.other-sense} $2r-r=r$, also for an @{term:def:irreducible-closed-subset/irreducible} @{term:def:nodal-curve/nodal} rational curve.
Thus $Q(\tilde V_i,\tilde D_i)=e(\tilde V_i\setminus\tilde D_i)$.
In a reduced normal crossing degeneration the nearby @{term:def:base-scheme/fibre} over a stratum where $j$ branches meet has local homotopy @{term:def:fiber-over-point/fibre} $(S^1)^{j-1}$.
Only the open component strata have nonzero Euler contribution.
The sum therefore equals the Euler [characteristic]{.other-sense} of the nearby @{term:def:k3-surface/k3-surface}, namely $24$ [@FM83, Proposition 3.7].
:::

## Singularities in the minimal model program

::: {.definition #def:discrepancy defines="discrepancy; a-e-x-d|$a(E, X, D)$; discrep-x-d|$\operatorname{discrep}(X, D)$" title="Discrepancies"}

Let $(X, D)$ be a normal pair with $K_X + D$ $\QQ$-Cartier, and let $f\colon Y \to X$ be a birational @{term:def:cells/morphism} from a normal variety $Y$.
The @{term:def:discrepancy} $a(E, X, D)$ of an $f$-exceptional prime divisor $E$ is defined by
$$
K_Y + D_Y = f^*(K_X + D) + \Sum_E a(E, X, D)\, E
,
$$
where $D_Y = f_*^{-1}D$ is the birational transform of $D$ [@KM98, Def. 2.25].
The @{term:def:discrepancy} of $(X, D)$ is
$$
\operatorname{discrep}(X, D) \definedas \inf_E \theset{a(E, X, D) \mid E \text{ is an exceptional divisor over } X}
$$
[@KM98, Def. 2.28].
:::

::: {.definition #def:mmp-singularities defines="terminal pair; canonical pair; kawamata-log-terminal-klt-pair|Kawamata log terminal (klt) pair; purely-log-terminal-plt-pair|purely log terminal (plt) pair; log-canonical-lc-pair|log canonical (lc) pair; canonical|canonical; kawamata-log-terminal-klt|Kawamata log terminal (klt); purely-log-terminal-plt|purely log terminal (plt); terminal; log-canonical-lc|log canonical (lc)" title="Singularities of pairs"}

With discrepancies as in @def:discrepancy, write $D = \Sum_i a_i D_i$ with distinct prime divisors $D_i$.
The pair $(X, D)$ is

- @{term:def:mmp-singularities/terminal} if $\operatorname{discrep}(X, D) > 0$;

- @{term:def:mmp-singularities/canonical} if $\operatorname{discrep}(X, D) \geq 0$;

- @{term:def:mmp-singularities/kawamata-log-terminal-klt} if $\operatorname{discrep}(X, D) > -1$ and $\lfloor D\rfloor\leq0$;

- @{term:def:mmp-singularities/purely-log-terminal-plt} if $\operatorname{discrep}(X, D) > -1$;

- @{term:def:mmp-singularities/log-canonical-lc} if $\operatorname{discrep}(X, D) \geq -1$

[@KM98, Def. 2.34].
:::

::: {.definition #def:divisorial-log-terminal title="Divisorial log terminal pairs" defines="divisorial log terminal (dlt) pair; divisorial-log-terminal|divisorial log terminal"}

Let $X$ be a normal variety and let $D = \Sum_i a_i D_i$ be a sum of distinct prime divisors with $0\leq a_i\leq1$, such that $m(K_X + D)$ is Cartier for some $m > 0$.
The pair $(X, D)$ is @{term:def:divisorial-log-terminal/divisorial-log-terminal} (dlt)* if there is a @{term:def:closed-subset} $Z\subset X$ such that:

1. $X\sm Z$ is smooth and $D|_{X\sm Z}$ is an snc divisor;

2. if $f\colon Y\to X$ is birational and $E\subset Y$ is an @{term:def:irreducible-closed-subset/irreducible} divisor with $\operatorname{center}_X E\subset Z$, then $a(E, X, D) > -1$

[@KM98, Def. 2.37].
:::

::: {.definition #def:demi-normal-slc defines="demi-normal scheme; semi-log-canonical-slc-pair|semi-log canonical (slc) pair; demi-normal|demi-normal; semi-log-canonical-slc|semi-log canonical (slc)" title="Demi-normality and semi-log-canonicity"}

- A @{term:def:scheme-as-lrs/scheme} $X$ is @{term:def:demi-normal-slc/demi-normal} if it satisfies Serre's condition $S_2$ and each of its codimension-$1$ points is a @{term:def:regular-ternary-lattice/regular} point or a node [@Kol23a, Def. 11.10].

- Let $X$ be @{term:def:demi-normal-slc/demi-normal}, with normalization $\pi\colon\bar X\to X$ and conductors $\Sigma\subset X$ and $\bar\Sigma\subset\bar X$.
  Let $D$ be an effective $\RR$-divisor on $X$ whose support contains no @{term:def:irreducible-closed-subset/irreducible} component of $\Sigma$, and let $\bar D$ be the divisorial part of $\pi^{-1}(D)$.
  The pair $(X, D)$ is @{term:def:demi-normal-slc/semi-log-canonical-slc} if $K_X + D$ is $\RR$-Cartier and $(\bar X, \bar\Sigma + \bar D)$ is log @{term:def:mmp-singularities/canonical} (see [@Kol23a, Def. 11.11]).
:::
