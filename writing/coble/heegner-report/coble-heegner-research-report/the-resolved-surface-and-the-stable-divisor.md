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

Hence $L$ is not ample on $\wV$.
On a general one-node member it is nef and big and its only null curve is $C$.
After contracting the full $L$-null configuration, its descent is ample.
:::

::: {.proof}

Against the fixed curve: $\psi^*L=H$ and $\psi^*C=2E$, so $2\,L\cdot C=\psi^*L\cdot\psi^*C=H\cdot(2E)=2\,H\cdot E=0$, whence $L\cdot C=0$; and $H^2 = (\psi^*L)^2 = \deg\psi\cdot L^2 = 2\,L^2$ (pullback (@def:pullback-square) by a finite morphism of degree (@def:graded-object) (@def:numerical-polarization) $\deg\psi$ scales squares by $\deg\psi$, and here $H^2 = 4$), so $L^2 = H^2/\deg\psi = 2$, using that $\psi$ has degree $2$, being the quotient by the involution $\iota_{\Co}$.

Not ample: an ample class meets every curve positively, and $L\cdot C=0$ with $C$ a curve.

Nef and big on a general one-node member: nef means $L\cdot D\geq0$ for every curve $D$, which holds because $L$ is pulled back from a polarization (@def:numerical-polarization) by the construction of $H=\pi^*\OO_Y(1,1)$ and $H^2=4>0$ makes it big.
That $C$ is the only null curve is the content of the one-node computation and is where the hypothesis "general" is spent: the null curves of $L$ are the curves contracted by the linear system, and on the general member those are exactly the fibres over the node.

Ampleness after contraction: a nef and big class whose null curves are all contracted is ample on the contraction, by the Nakai--Moishezon criterion applied to the pullback.
:::

The final sentence must be interpreted with care on intersections with other Heegner divisors: additional curves can become $L$-trivial.

## The anti-bicanonical curve {#sec-anti-bicanonical}

Riemann--Hurwitz for the double cover $\psi$ gives

\[
K_{\wX}
 =\psi^*\left(K_{\wV}+\frac12C\right).
\]

Since $K_{\wX}\sim0$ and $\wV$ is rational, $C\sim-2K_{\wV}$.

Moreover, $2C^2=(2E)^2=-8$ and $C^2=-4$.

::: {.proposition #prop:antibicanonical-system title="anti-bicanonical system on the one-node locus"}
For the resolved one-node Coble surface (@def:coble-surface),

\[
|-K_{\wV}|=\varnothing,
\qquad
|-2K_{\wV}|=\{C\}.
\]
:::

::: {.proof}
If $D\in|-2K_{\wV}|$, then $\psi^*D\in|2E|$.
Since $E^2=-2$, every effective divisor linearly equivalent to $2E$ contains $E$; iterating gives $|2E|=\{2E\}$.
Thus $D=C$.
If $D\in|-K_{\wV}|$, then $\psi^*D\in|E|=\{E\}$.
The pullback of a divisor (@def:pullback-of-divisor) from the quotient has even (@def:even-bilinear-form) multiplicity along a branch component, so this is impossible.

If the invariant branch curve has ordinary nodes at $k$ distinct fixed points, the same argument gives $|-2K_{\wV}| =\{C_1+\cdots+C_k\}$, where the $C_i$ are disjoint rational $(-4)$-curves.
Thus $n=1$ on the generic Heegner divisor but not on its higher-codimension multiple-node loci.
:::

## The del Pezzo ramification divisor {#sec-ramification-divisor}

Let $\wR\subset\wX$ be the strict transform of the fixed curve of $\iota_{\mathrm{dP}}$.
At the node, the total ramification divisor contains the exceptional curve with multiplicity one, and $\wR+E\sim2H$.

Let $R_{\wV}$ be the quotient divisor on $\wV$.
Then $\psi^*R_{\wV}=\wR$.

::: {.proposition #prop:ramification-numerics title="ramification class and numerical invariants"}
One has

\[
R_{\wV}\sim2L+K_{\wV},
\]

and

\[
R_{\wV}^2=7,
\qquad
R_{\wV}\cdot C=2,
\qquad
K_{\wV}\cdot R_{\wV}=-1,
\qquad
p_a(R_{\wV})=4.
\]
:::

::: {.proof}
Pulling back $2L+K_{\wV}$ gives $2H-E=\wR$, and $R_{\wV}=\psi_*\wR$ is the divisor on $\wV$ whose pullback (@def:pullback-square) is that class.

For the self-intersection, $H=\pi^*\OO_Y(1,1)$ and $H\cdot E=0$ because $E$ is the exceptional curve of the minimal resolution (@def:minimal-resolution-of-surface-singularity) of the $A_1$ point, hence contracts to a point of $Y$, so $\pi_*E=0$ and $H\cdot E=\OO_Y(1,1)\cdot\pi_*E=0$.
So
$$
\wR^2=(2H-E)^2=4H^2-4\,H\cdot E+E^2=4\cdot4-0+E^2 .
$$
And $E^2=-2$ because $E$ is the exceptional curve of a minimal resolution of a node, so the calculation is $\wR^2=16-0-2=14$.
Then $R_{\wV}^2=\wR^2/\deg\psi=14/2=7$, because $\psi$ is $2$-to-$1$ and self-intersections of divisors pulled back along a finite map of degree (@def:graded-object) $d$ scale by $d$.

For the remaining numbers: $C=\psi(E)$ has pullback $2E$, so $C^2=(2E)^2/2=4\cdot(-2)/2=-4$, consistent with $C=-2K_{\wV}$; and $R_{\wV}\cdot C=\wR\cdot\psi^*C/2=\wR\cdot2E/2=(2H-E)\cdot E=-E^2=2$.
Adjunction on $C\cong\PP^1$ then gives $K_{\wV}\cdot C=-2-C^2=-2+4=2$, consistent with $C=-2K_{\wV}$; and since $C=-2K_{\wV}$ the canonical class against $R_{\wV}$ is
$$
K_{\wV}\cdot R_{\wV}=-\tfrac12\,C\cdot R_{\wV}=-\tfrac12\cdot2=-1 .
$$
Adjunction for $R_{\wV}$ gives
$$
2p_a(R_{\wV})-2=R_{\wV}^2+K_{\wV}\cdot R_{\wV}=7-1=6,
\qquad\text{so } p_a(R_{\wV})=4.
$$

The divisor $R_{\wV}$ is not the anti-bicanonical curve $C$.
It is the divisor relevant to the KSBA polarization (@def:numerical-polarization).
:::

::: {.corollary #cor:resolved-coble-canonical-not-torsion title="The canonical class of $\wV$ is not torsion"}
The canonical class $K_{\wV}$ is not a torsion class in $\Pic(\wV)$.
:::

::: {.proof}
By @prop:ramification-numerics, $K_{\wV}\cdot R_{\wV}=-1$.
A torsion class is numerically trivial, so its intersection number with every divisor is $0$.
:::

## Contraction to the singular Coble surface {#sec-canonical-contraction}

Let $\mu:\wV\too V^\sharp$ contract $C$.
The discrepancy formula is

\[
K_{\wV}
 =\mu^*K_{V^\sharp}-\frac12C.
\]

Consequently $2K_{V^\sharp}\sim0$, with exact global canonical index two. This uses contraction of the entire anti-bicanonical curve $C$, not merely the local $1/4(1,1)$ type. In particular $\wV$ is a terminal Coble surface whose full boundary is $\mu$-exceptional; contracting only part of a boundary in general gives a different canonical class relation.

Let $R^\sharp=\mu_*R_{\wV}$.
Then

\[
\mu^*R^\sharp
 =R_{\wV}+\frac12C
 =2L.
\]

It follows that $(R^\sharp)^2=8$.

Locally, $R^\sharp$ is the image of the union of the coordinate axes $(uv=0)$ in the quotient singularity $\frac{1}{4}(1,1)$.
Its local class is $2$ in $\operatorname{Cl}(\frac{1}{4}(1,1))\cong\bZ/4$, so it is $\bQ$-Cartier of index $2$.

::: {.definition #def:open-stable-coble-pair title="open stable Coble pair" defines="open degree-$2$ stable Coble pair"}
An open degree-$2$ stable Coble pair is

\[
(V^\sharp,\epsilon R^\sharp),
\qquad
0<\epsilon\ll1,
\]

where $V^\sharp$ is the singular canonical contraction and $R^\sharp$ is the divisorial ramification of the descended del Pezzo involution.
:::

The log-crepant pullback is

\[
\mu^*(K_{V^\sharp}+\epsilon R^\sharp)
 =K_{\wV}
  +\frac{1+\epsilon}{2}C
  +\epsilon R_{\wV}.
\]

For a general member, $C+R_{\wV}$ is simple normal crossing and the coefficients are less than one when $0<\epsilon<1$.
Thus the resolved pair is klt, and so is the singular pair.
If the descent of $L$ is ample, then $K_{V^\sharp}+\epsilon R^\sharp$ is ample.
