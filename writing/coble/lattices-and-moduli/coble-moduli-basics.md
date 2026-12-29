# Moduli

::: {.proposition #prop:coble-from-nodal-enriques-cover title="The resolved quotient of the specified nodal Enriques cover"}

Work over $\CC$. Suppose a degeneration of the K3 cover of an @{term:def:enriques-surface} has a normal central @{term:def:k3-surface/k3-surface} with exactly one $A_1$ point, and its @{term:def:endomorphism-monoid/involution} is [regular]{.other-sense}, nonsymplectic and @{term:def:free-group-action/free} away from that point. Require the local quotient action of @prop:coble-quarter-singularity; thus the quotient $Z$ has exactly one $\frac14(1,1)$ point and is otherwise smooth. If $\mu:S\to Z$ is its @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} and $C$ its exceptional curve, then $S$ is a smooth rational surface with
$$
C\simeq\PP^1,\quad C^2=-4,\quad
\mathcal O_S(C)\simeq\omega_S^{-2},\quad
|-K_S|=\varnothing,\quad |-2K_S|=\{C\}.
$$
It is a one-boundary @{term:def:coble-surface} in the specified wider sense. A presentation as the blow-up of ten distinct nodes of a plane sextic requires the additional classical-locus condition (@thm:coble-classical-substack-is-open-dense-and-proper).
:::

::: {.proof}
The local quotient has the single $(-4)$ exceptional curve by @prop:coble-quarter-singularity. Its [canonical]{.other-sense} @{term:def:rational-log-enriques/index} is two. The nonsymplectic quotient has $2K_Z\sim0$, and its @{term:def:discrepancy} formula is
$K_S=\mu^*K_Z-\tfrac12C$; consequently $2K_S+C\sim0$.
The K3 central surface has $H^1(\mathcal O)=0$, and the trace splitting for the finite quotient gives $H^1(Z,\mathcal O_Z)=0$. The quotient singularity is rational, so $H^1(S,\mathcal O_S)=0$. Since $2K_S\sim-C$ and $C\ne0$ is effective, $K_S$ has negative intersection with an @{term:def:ample-line-bundle/ample-class} and no positive multiple has a section. The classification of @{term:def:smooth-projective-surface/smooth-projective-surfaces} of Kodaira dimension $-\infty$ with irregularity zero gives that $S$ is rational [@Bea96, Chapter III].

Any effective divisor linearly equivalent to $C$ must contain $C$, since its intersection with $C$ is $-4$; the residual effective divisor is linearly trivial and hence zero. Thus $|-2K_S|=\{C\}$. If $-K_S$ were effective, doubling it would give the reduced divisor $C$, which is impossible.
:::

::: {.proposition #prop:coble-k3-cover-degenerates-enriques-cover title="The canonical K3 cover and its role in an Enriques specialization"}

Let $S$ be a smooth rational one-boundary @{term:def:coble-surface} with smooth $C\in|-2K_S|$. The double cover defined by
$$
X=\operatorname{Spec}_S(\mathcal O_S\oplus\omega_S),
$$
with multiplication $\omega_S^{\otimes2}\to\mathcal O_S$ given by $C$, is a smooth @{term:def:k3-surface/k3-surface} branched along the full divisor $C$. The relative double-cover algebra, including its square root and descent @{term:def:isomorphism-of-objects/isomorphisms}, is part of the family datum.

For the specified @{term:def:nodal-enriques-surface/nodal} Enriques specialization in @prop:coble-from-nodal-enriques-cover, this $X$ is the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of the central @{term:def:nodal-k3-surface/nodal} K3 cover. An @{term:def:enriques-surface/enriques-involution} [regular]{.other-sense} on the @{term:def:nodal-curve/nodal} model need not extend regularly to every simultaneous resolution or @{term:def:kulikov-model} (see [@AEGS25, Remark 4.11]).
:::

::: {.proof}
The double cover is smooth because its branch divisor is smooth. The double-cover @{term:def:canonical-bundle/canonical} formula gives $K_X=\pi^*(K_S-K_S)=0$. Its direct [image]{.other-sense} is $\pi_*\mathcal O_X=\mathcal O_S\oplus\omega_S$, so $H^1(X,\mathcal O_X)=0$ by rationality of $S$ and Serre duality. The branched cover is connected; hence it is K3. Over the complement of $C$ it agrees with the [canonical]{.other-sense} cover of the quotient $Z$ above, and the local resolution of the $A_1\to\frac14(1,1)$ cover identifies its smooth extension with the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of the @{term:def:nodal-k3-surface} (@prop:coble-quarter-singularity).
:::

::: {.question #qst:coble-degenerations-flower-pot title="Flower-pot models, nodal Enriques specializations, and degenerations of Coble pairs"}


Research: [research#669](https://github.com/dzackgarza/research/issues/669), [research#740](https://github.com/dzackgarza/research/issues/740).

Compare the given @{term:def:nodal-enriques-surface/nodal} Enriques specialization above with the weakly @{term:def:projective-variety/projective} flower-pot models of @def:flower-pot-degeneration and [@Mor81, Example 1.6 and Corollary 6.2]. Determine the precise correspondence, including finite @{term:def:base-scheme/base-changes}, equivariant birational modifications, the resolved @{term:def:flower-pot-degeneration/pot} $S$, attached @{term:def:flower-pot-degeneration/flowers}/@{term:def:stalk/stalks}, their double curves, and the contraction to $Z$. Prove the necessary and sufficient hypotheses and the converse realization statement for the intended Coble family functor.

In [@AEGS25, Remark 4.12], Morrison's flower-pot case (i b) is Type I with a klt singularity. The @{term:def:dual-complex} of a Type III K3 @{term:def:kulikov-model} is a @{term:def:path-connectedness/sphere} (@def:kulikov-types); the disc and $\mathbb{RP}^2$ in [@AEGS25, Remarks 4.10--4.12] are quotient @{term:def:dual-complex/dual-complexes}, determined by the specified @{term:def:endomorphism-monoid/involution}.

For degenerations of the direct Coble pairs, construct and classify the actual equivariant @{term:def:kulikov-model/kulikov-models}, quotient dlt @{term:def:flower-pot-degeneration/pot} components, @{term:def:stalk/stalk} assemblies and @{term:def:ksba-compactification/stable} contractions, with their divisors, conductors and gluing. Determine the quotient topology from the actual action, and prove how these models specialize from the Enriques construction. See also @qst:coble-dlt-models-pot-geometry.
:::
