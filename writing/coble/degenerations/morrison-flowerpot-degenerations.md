# Morrison's degenerations

::: {.definition #def:flower-pot-degeneration title="Flowers, stalks, pots and flower pot degenerations" defines="marked surface; flower of a flower pot degeneration; stalk of a flower pot degeneration; stalk assembly; pot of a flower pot degeneration; flower pot degeneration; flower-pot-degenerations|flower pot degenerations; flower; pot; flowers; pots; initial-pot|Pot; initial-stalk-assembly|Stalk assembly"}

A @{term:def:flower-pot-degeneration} $(V, D)$ is an algebraic surface $V$ with a reduced effective divisor $D\subset V$ with local normal crossings.

- A @{term:def:flower-pot-degeneration/flower} is a @{term:def:flower-pot-degeneration} $(\PP^2, C)$ with $C\subset\PP^2$ a conic.
- A @{term:def:stalk/stalk} is a @{term:def:flower-pot-degeneration} $(\FF_4, \sigma_0 + \sigma_\infty)$, where $\sigma_0$ and $\sigma_\infty$ are the $0$- and $\infty$-sections of the Hirzebruch surface $\FF_4$, of self-intersection $4$ and $-4$.
- A @{term:def:flower-pot-degeneration/stalk-assembly} of @{term:def:anticanonical-pair/length} $k$ is a @{term:def:flower-pot-degeneration/flower} joined to $k - 1$ @{term:def:stalk/stalks}.
- A @{term:def:flower-pot-degeneration/pot} is a rational surface $V$ marked by $D = \Sum C_\alpha$, with each $C_\alpha$ rational and $C_\alpha\cdot C_\beta = -4\delta_{\alpha\beta}$.
- A @{term:def:flower-pot-degeneration/flower-pot-degeneration} is a @{term:def:kulikov-model/semistable} degeneration $X\to\Delta$ such that $X_0$ consists of a @{term:def:flower-pot-degeneration/pot} meeting @{term:def:stalk/stalk} assemblies along its double curves.

[@Mor81, Ex. 1.6; @Sha81a, Appendix].
:::

::: {.proposition #prop:flower-pot-periods title="Periods of flower pot degenerations"}

Let $\Lambda$ be the $(-1)$-eigenlattice of the covering @{term:def:endomorphism-monoid/involution} on the second @{term:def:homology/homology} of the K3 cover of an @{term:def:enriques-surface}, and for $\lambda\in\Lambda$ with $\lambda^2 = -2$ let $H_\lambda\subset\Gamma\backslash D$ be the hypersurface of @{term:def:period-map/periods} of @{term:def:k3-surface/k3-surfaces} on which $\lambda$ is of type $(1,1)$.

1. Let $X\to\Delta$ be a @{term:def:flower-pot-degeneration/flower-pot-degeneration}, with @{term:def:period-map/period-map} $\Phi\colon\Delta^*\to\Gamma\backslash D$.
   If $\Phi$ extends to $\Phi\colon\Delta\to\Gamma\backslash D$, then $\Phi(0)\in H_\lambda$ for some $\lambda$ [@Mor81, Lemma 7.1].

2. Let $X\to\Delta$ be a weakly @{term:def:projective-variety/projective} @{term:def:flower-pot-degeneration/flower-pot-degeneration}.
   Then $2K_{\tilde X}\not\equiv 0$ for every @{term:def:kulikov-model/semistable} birational model $\tilde X$ of $X$ [@Mor81, Cor. 7.2].
:::

::: {.proof proves="prop:flower-pot-periods"}
In the normalized double cover after the possible quadratic @{term:def:base-scheme/base-change}, Morrison constructs a limiting root for each @{term:def:flower-pot-degeneration/flower} (see [@Mor81, Lemma 7.1]).
The two rulings of the lifted @{term:def:flower-pot-degeneration/flower} are exchanged, so their difference gives the anti-invariant sign.
The limiting class has square $-2$ and is algebraic on the limiting @{term:def:k3-surface/k3-surface}.
Consequently the extended @{term:def:period-map/period} lies on the corresponding hyperplane.

In the weakly @{term:def:projective-variety/projective} case a @{term:def:kulikov-model/semistable} model with numerically trivial twice-canonical divisor would have smooth Enriques central @{term:def:base-scheme/fibre}, by the zero-monodromy argument of [@Mor81, Corollary 7.2].
Its @{term:def:period-map/period} would extend with value in the smooth Enriques locus.
This contradicts the first assertion, since that locus omits the root @{term:not:hyperbolic-polytope-setting/mirrors} by @prop:enriques-period-domain.
:::

::: {.proposition #prop:morrison-dlt-correspondence title="Morrison's degenerations and dlt models"}

The cases (i a), (i b), (ii a), (ii b), (iii a) and (iii b) of the classification of @{term:def:kulikov-model/semistable} degenerations of @{term:def:enriques-surface/enriques-surfaces}&#32;[@Mor81, Cor. 6.2] correspond, respectively, to:

- Type $\latI$ degenerations;
- Type $\latI$ degenerations with a klt singularity;
- Type $\latII$ degenerations with @{term:def:enriques-surface/enriques-involution} flipping the segment;
- Type $\latII$ degenerations with @{term:def:enriques-surface/enriques-involution} fixing the segment;
- Type $\mathrm{III}$ degenerations with $\Gamma(Z_0) = \RP^2$ (cusp $1$);
- Type $\mathrm{III}$ degenerations with $\Gamma(Z_0) = \Dc^2$ (cusps $2$ to $5$).

Case (i b) is the @{term:def:flower-pot-degeneration/flower} @{term:def:flower-pot-degeneration/pot}.
The @{term:def:flower-pot-degeneration/flowers} and @{term:def:stalk/stalk} assemblies (@def:flower-pot-degeneration) are the @{term:def:kulikov-model/semistable} resolutions of the $S_2$-quotients of the $ADE$ singularities in the total space of the smoothing.
The @{term:def:flower-pot-degeneration/pots} are the components of the @{term:def:dlt-model/dlt-models} along which the @{term:def:flower-pot-degeneration/flower} and @{term:def:flower-pot-degeneration/stalk-assembly} are attached [@AEGS25, Rem. 4.12].
:::

::: {.proof proves="prop:morrison-dlt-correspondence"}
In [@AEGS25, Remark 4.12] the @{term:def:kulikov-model/semistable} resolution contracts the @{term:def:flower-pot-degeneration/flowers} and @{term:def:stalk/stalk} assemblies to the indicated quotient singularities, leaving the @{term:def:flower-pot-degeneration/pots} as the attaching components.
For a point as @{term:def:dual-complex}, the presence of the contracted @{term:def:flower-pot-degeneration/flower} separates the singular case (i b) from (i a).
For an interval the two alternatives are distinguished by whether the endpoints are exchanged or fixed.
For the @{term:def:path-connectedness/sphere}, @prop:enriques-quotient-dual-complex gives the @{term:def:projective-morphism-of-schemes/projective} plane for the @{term:def:free-group-action/free} antipodal action and the disc for the hemispherical action.
These are respectively the first and the remaining four Type III cusps, giving the listed correspondence with [@Mor81, Corollary 6.2].
:::
