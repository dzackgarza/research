# The resolved surface, the quasipolarization, and the stable divisor {#sec-surface-divisors}

## The resolved quotient diagram {#sec-resolved-diagram}

Let $\psi:\wX\too\wV$ be the quotient of the resolved K3 cover by $\iota_{\Co}$.
Let $E\subset\wX$ be the fixed exceptional curve and let $C:=\psi(E)\subset\wV$.

Then $\psi^*C=2E$.

Let $H=\pi^*\mathcal O_Y(1,1)$ on $\wX$.
The class $H$ satisfies $H^2=4$ and $H\cdot E=0$.

With the natural descent linearization, there is a class $L\in\Pic(\wV)$ such that $\psi^*L=H$.

::: {.proposition #prop:quasipolarization title="degree-$2$ quasipolarization"}
The class $L$ satisfies $L^2=2$ and $L\cdot C=0$.

Hence $L$ is not @{term:def:ample-line-bundle} on $\wV$.
On a general one-node member it is @{term:def:nef-cone/nef} and big and its only null curve is $C$.
After contracting the full $L$-null configuration, its descent is @{term:def:ample-line-bundle}.
:::

::: {.proof proves="prop:quasipolarization"}

The projection formula gives
$$
2L^2=H^2=4,\qquad
2L\cdot C=H\cdot2E=0.
$$
Thus $L^2=2$, while $L\cdot C=0$ excludes ampleness.

The class $H$ is @{term:def:nef-cone/nef} because it is pulled back from $\mathcal O_Y(1,1)$, and nefness descends through the finite surjection $\psi$. Hence $L$ is @{term:def:nef-cone/nef}; its positive square makes it big. On a general one-node member, the @{term:def:cells/morphism} $\wX\to Y$ contracts only $E$, so the only $L$-null curve is $C$. The descent of $L$ to its contraction has positive square and positive @{term:def:degree-line-bundle-curve/degree} on every curve, hence is @{term:def:ample-line-bundle} by Nakai--Moishezon.
:::

At intersections with other Heegner divisors, additional curves can become $L$-trivial.

## The anti-bicanonical curve {#sec-anti-bicanonical}

Riemann--Hurwitz for the double cover $\psi$ gives

$$
K_{\wX}
 =\psi^*\qty{K_{\wV}+\frac12C}.
$$

Since $K_{\wX}\sim0$ and $\wV$ is rational, $C\sim-2K_{\wV}$.

Moreover, $2C^2=(2E)^2=-8$ and $C^2=-4$.

::: {.proposition #prop:antibicanonical-system title="anti-bicanonical system on the one-node locus"}
For the resolved one-node @{term:def:coble-surface},

$$
|-K_{\wV}|=\varnothing,
\qquad
|-2K_{\wV}|=\{C\}.
$$
:::

::: {.proof proves="prop:antibicanonical-system"}
If $D\in|-2K_{\wV}|$, then $\psi^*D\in|2E|$.
Since $E^2=-2$, every effective divisor linearly equivalent to $2E$ contains $E$; iterating gives $|2E|=\{2E\}$.
Thus $D=C$.
If $D\in|-K_{\wV}|$, then $\psi^*D\in|E|=\{E\}$.
The @{term:def:pullback-of-divisor} from the quotient has [even]{.other-sense} multiplicity along a branch component, so this is impossible.

If the invariant branch curve has @{term:def:nodal-curve/ordinary-nodes} at $k$ distinct fixed points, the same argument gives $|-2K_{\wV}| =\{C_1+\cdots+C_k\}$, where the $C_i$ are disjoint rational $(-4)$-curves.
Thus $n=1$ on the generic Heegner divisor but not on its higher-codimension multiple-node loci.
:::

## The del Pezzo ramification divisor {#sec-ramification-divisor}

Let $\wR\subset\wX$ be the @{term:def:strict-transform} of the fixed curve of $\iota_{\mathrm{dP}}$.
At the node, the total ramification divisor contains the exceptional curve with multiplicity one, and $\wR+E\sim2H$.

Let $R_{\wV}$ be the quotient divisor on $\wV$.
Then $\psi^*R_{\wV}=\wR$.

::: {.proposition #prop:ramification-numerics title="ramification class and numerical invariants"}
One has

$$
R_{\wV}\sim2L+K_{\wV},
$$

and

$$
R_{\wV}^2=7,
\qquad
R_{\wV}\cdot C=2,
\qquad
K_{\wV}\cdot R_{\wV}=-1,
\qquad
p_a(R_{\wV})=4.
$$
:::

::: {.proof proves="prop:ramification-numerics"}
Riemann--Hurwitz gives $\psi^*K_{\wV}\sim-E$, so
$$
\psi^*(2L+K_{\wV})\sim2H-E\sim\wR=\psi^*R_{\wV}.
$$
@{term:def:pullback-of-divisor/initial-pullback} on $\Pic(\wV)$ is @{term:def:injective-map/injective}: its @{term:def:kernel-cokernel} is killed by the degree-two @{term:not:lattice-basic-invariants}, and the Picard @{term:def:group/group} of the smooth rational surface $\wV$ is @{term:def:torsion-free-module/torsion-free}. Thus $R_{\wV}\sim2L+K_{\wV}$. The pushforward identity is $\psi_*\wR=2R_{\wV}$.

Using $H^2=4$, $H\cdot E=0$, $E^2=-2$ and $C\sim-2K_{\wV}$ gives
$$
R_{\wV}^2=\frac{(2H-E)^2}{2}=7,\qquad
R_{\wV}\cdot C=(2H-E)\cdot E=2,\qquad
K_{\wV}\cdot R_{\wV}=-1.
$$
@{term:not:divisor-adjunction/initial-adjunction} then yields
$$
2p_a(R_{\wV})-2=R_{\wV}^2+K_{\wV}\cdot R_{\wV}=6.
$$
:::

::: {.corollary #cor:resolved-coble-canonical-not-torsion title="The canonical class of $\wV$ is not torsion"}
The @{term:def:canonical-bundle/canonical-class} $K_{\wV}$ is not a @{term:def:torsion-module/torsion} class in $\Pic(\wV)$.
:::

::: {.proof proves="cor:resolved-coble-canonical-not-torsion"}
By @prop:ramification-numerics, $K_{\wV}\cdot R_{\wV}=-1$.
A @{term:def:torsion-module/torsion} class is numerically trivial, so its @{term:def:intersection-number-divisor-curve/intersection-number} with every divisor is $0$.
:::

## Contraction to the singular Coble surface {#sec-canonical-contraction}

Let $\mu:\wV\too V^\sharp$ contract $C$.
The @{term:def:discrepancy} formula is

$$
K_{\wV}
 =\mu^*K_{V^\sharp}-\frac12C.
$$

Consequently $2K_{V^\sharp}\sim0$, with [exact]{.other-sense} global [canonical]{.other-sense} @{term:def:index} two. This uses contraction of the entire anti-bicanonical curve $C$, not merely the local $1/4(1,1)$ type. In particular $\wV$ is a @{term:def:terminal-coble-surface} whose full boundary is $\mu$-exceptional; contracting only part of a boundary in general gives a different @{term:def:canonical-bundle/canonical-class} relation.

Let $R^\sharp=\mu_*R_{\wV}$.
Then

$$
\mu^*R^\sharp
 =R_{\wV}+\frac12C
 =2L.
$$

It follows that $(R^\sharp)^2=8$.

Locally, $R^\sharp$ is the @{term:def:codomain-of-a-map/image} of the union of the coordinate axes $(uv=0)$ in the quotient singularity $\frac{1}{4}(1,1)$.
Its local class is $2$ in $\operatorname{Cl}(\frac{1}{4}(1,1))\cong\bZ/4$, so it is $\bQ$-Cartier of @{term:def:index} $2$.

::: {.definition #def:open-stable-coble-pair title="open stable Coble pair" defines="open degree-$2$ stable Coble pair"}
An @{term:def:open-stable-coble-pair} is

$$
(V^\sharp,\epsilon R^\sharp),
\qquad
0<\epsilon\ll1,
$$

where $V^\sharp$ is the singular [canonical]{.other-sense} contraction and $R^\sharp$ is the divisorial ramification of the descended del Pezzo @{term:def:endomorphism-monoid/involution}.
:::

The log-crepant @{term:def:pullback-of-divisor/pullback} is

$$
\mu^*(K_{V^\sharp}+\epsilon R^\sharp)
 =K_{\wV}
  +\frac{1+\epsilon}{2}C
  +\epsilon R_{\wV}.
$$

For a general member, $C+R_{\wV}$ is simple normal crossing and the coefficients are less than one when $0<\epsilon<1$.
Thus the resolved pair is klt, and so is the singular pair.
If the descent of $L$ is @{term:def:ample-line-bundle}, then $K_{V^\sharp}+\epsilon R^\sharp$ is @{term:def:ample-line-bundle}.
