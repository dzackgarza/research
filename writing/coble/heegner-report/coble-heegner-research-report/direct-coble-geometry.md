# Direct Coble geometry from invariant $(4,4)$ curves {#sec-projective-coble}

## The invariant linear system {#sec-invariant-system}

Put $Y=\PP^1\times\PP^1$ and take the @{term:def:endomorphism-monoid/involution} $\tau(x,y)=(-x,-y)$ in affine coordinates. Its fixed points are the four pairs in $\{0,\infty\}^2$.

The vector space $H^0\qty{Y,\mathcal O_Y(4,4)}^\tau$ has @{term:def:based-module} the monomials whose two affine [exponents]{.other-sense} have [even]{.other-sense} sum.
It has dimension $13$, so its projectivization is $\bP^{12}$.

Fix a $\tau$-fixed point $p\in Y$.
Choose local coordinates $(x,y)$ centered at $p$.
An invariant local equation has the form

$$
f(x,y)
 =a_{00}+a_{20}x^2+a_{11}xy+a_{02}y^2
  +\text{terms of degree at least }4.
$$

There are no linear terms.

::: {.lemma #lem:node-condition title="node condition"}
The curve $B=(f=0)$ has an @{term:def:nodal-curve} at $p$ if and only if $a_{00}=0$ and $a_{11}^2-4a_{20}a_{02}\ne0$.
:::

::: {.proof proves="lem:node-condition"}
The first condition says that $p\in B$.
Invariance kills the linear part.
The second condition says that the quadratic tangent [cone]{.other-sense} is @{term:def:polarization/nondegenerate}.
This is the analytic criterion for an [ordinary]{.other-sense} plane node.
:::

## Toric interpretation {#sec-coble-toric-model}

Let $Q$ be the square polytope of $\mathcal O_Y(4,4)$.
The quotient $W=Y/\tau$ is the toric surface defined by the same rational polygon but with character @{term:def:toric-lattice} $\bZ^2_{\mathrm{ev}} =\{(a,b)\in\bZ^2:a+b\in2\bZ\}$.

The invariant monomials are precisely the @{term:def:lattice/lattice} points of $Q$ in this @{term:def:even-lattice/even} sublattice.
If $P$ is the pyramid over $Q$ with apex corresponding to $z^2$, the K3 hypersurface is defined in the toric threefold $V_P$.
The quotient by the sign @{term:def:endomorphism-monoid/involution} uses the character @{term:def:toric-lattice}

$$
\bZ^3_{\mathrm{ev}}
 =\{(a,b,c)\in\bZ^3:a+b+c\in2\bZ\}.
$$

Passing through a chosen torus-fixed point is the vanishing of the coefficient of the corresponding vertex monomial.
The nondegeneracy of the quadratic part is the local node condition of @lem:node-condition.

## The nodal K3 cover and the Coble quotient {#sec-cover-quotient}

Let $X^\sharp=\{z^2=f(x,y)\}\too Y$.

Then $X^\sharp$ has an $A_1$-singularity over $p$.
The @{term:def:endomorphism-monoid/involutions}

$$
\iota_{\mathrm{dP}}(x,y,z)=(x,y,-z),
\qquad
\iota_{\Co}(x,y,z)=(-x,-y,-z)
$$

commute.
The first is the del Pezzo deck @{term:def:endomorphism-monoid/involution}.
The second fixes the $A_1$-point.

::: {.proposition #prop:local-quarter title="local Coble quotient"}
The quotient $X^\sharp/\iota_{\Co}$ has a singularity of type $\frac{1}{4}(1,1)$ at the @{term:def:codomain-of-a-map/image} of the node.
:::

::: {.proof proves="prop:local-quarter"}

The node of the branch curve lifts to an $A_1$ singularity of the double cover, so
$$
X^\sharp_{\mathrm{an}}\cong\{xy-z^2=0\}\subseteq\bC^3
$$
at the preimage of the node.
The map $\bA^2_{u,v}\to\{xy-z^2=0\}$, $(u,v)\mapsto(u^2,v^2,uv)$, is surjective with @{term:def:injective-map/fibres} the @{term:def:group-orbit/orbits} of $(u,v)\mapsto(-u,-v)$, so $\{xy-z^2=0\}\cong\bA^2_{u,v}/\{\pm1\}$.

The @{term:def:endomorphism-monoid/involution} $\iota_{\Co}$ acts by $(x,y,z)\mapsto(-x,-y,-z)$ on the node $\{xy=z^2\}$.
Its two lifts to $\bA^2_{u,v}$ are $(u,v)\mapsto(iu,iv)$ and $(u,v)\mapsto(-iu,-iv)$. They differ by the @{term:def:kernel-cokernel} $\{\pm1\}$, and both send $(u^2,v^2,uv)$ to $(-u^2,-v^2,-uv)$.

Composing the two quotients gives $\bA^2/\mu_4$ acting by $(u,v)\mapsto(\zeta u,\zeta v)$ for $\zeta^4=1$, which is the [cyclic]{.other-sense} quotient singularity $\frac14(1,1)$.
So the quotient has a $\frac14(1,1)$ point at the @{term:def:codomain-of-a-map/image} of the node, and that is the only singular point arising from the node because the action is @{term:def:free-group-action/free} away from the origin of $\bA^2$.
:::

## Equivariant smoothing {#sec-equivariant-smoothing}

Start with an invariant branch curve whose only singularity is an @{term:def:nodal-curve} at $p$ and which avoids the other three fixed points. Vary the coefficient $a_{00}$ in a one-parameter family near $0$.
For $a_{00}\ne0$, the branch curve avoids the fixed point $p$, the K3 cover is smooth near the corresponding @{term:def:base-scheme/fiber}, and the @{term:def:endomorphism-monoid/involution} $\iota_{\Co}$ has no fixed point over $p$.
If the branch curve avoids all four $\tau$-fixed points, then the same fixed-point calculation shows that $\iota_{\Co}$ is fixed-point [free]{.other-sense}.
Its quotient is an @{term:def:enriques-surface}.

::: {.proposition #prop:explicit-smoothing title="explicit Coble-to-Enriques smoothing"}
The invariant $(4,4)$ family obtained by varying $a_{00}$ gives an explicit equivariant smoothing of the @{term:def:singular-coble} to Enriques quotients.
:::

::: {.proof proves="prop:explicit-smoothing"}

By @prop:local-quarter the singular quotient is $\bA^2/\mu_4$ of type $\frac14(1,1)$ at the @{term:def:codomain-of-a-map/image} of the node, and the smoothing is the family obtained by restoring the constant term killed there.
The @{term:def:polarization/nondegenerate} quadratic part gives a smoothing of the node when $a_{00}\ne0$ is sufficiently small. Smoothness away from $p$ and avoidance of the other three fixed points are open conditions, so after shrinking the parameter neighbourhood the branch curve is smooth and avoids all four fixed points for every nonzero parameter. The K3 cover $X$ is then smooth and $\iota_{\Co}$ acts freely. For the étale quotient $\pi:X\to S$, the identity $\pi^*K_S=K_X\sim0$ and the @{term:not:lattice-basic-invariants} give $2K_S\sim0$. Trace [splits]{.other-sense} $H^1(S,\OO_S)$ into $H^1(X,\OO_X)=0$, so $q(S)=0$. Moreover $H^0(S,K_S)=H^0(X,K_X)^{\iota_\Co}=0$, since the @{term:def:endomorphism-monoid/involution} is nonsymplectic. Thus $K_S\not\sim0$, and $S$ is Enriques.
The double-cover algebra is @{term:def:finite-locally-free-module/locally-free} of @{term:def:finite-locally-free-module/rank} two over the fixed smooth quotient surface, hence @{term:def:flat-morphism/flat} over the parameter disc. The @{term:def:endomorphism-monoid/involution} acts over that disc. Its invariant algebra is a direct summand by the Reynolds operator $\frac12(1+\iota_{\Co})$, so the quotient family is @{term:def:flat-morphism/flat} as well. Its central @{term:def:base-scheme/fibre} is the singular quotient of @prop:local-quarter and its nonzero @{term:def:base-scheme/fibres} are the Enriques quotients just identified.
:::

## Computations {#sec-computational-record}

### Explicit invariant branch curve {#sec-explicit-curve}

::: {.example #ex:one-node-branch-curve title="an invariant $(4,4)$ curve with one node"}
On the affine chart $x_0=y_0=1$ of $Y$, let

$$
\begin{aligned}
f(x,y)={}&29x^4y^4+23x^4y^2+19x^4
 +17x^3y^3+13x^3y\\
&+11x^2y^4+7x^2y^2+x^2
 +5xy^3+xy+3y^4+2y^2.
\end{aligned}
$$

Each monomial of $f$ has [exponents]{.other-sense} at most $4$ in each variable and [even]{.other-sense} total @{term:def:degree-of-polynomial/degree}, so $f$ is a $\tau$-invariant section of $\mathcal O_Y(4,4)$.
The constant term of $f$ is $0$, and its quadratic part $x^2+xy+2y^2$ has discriminant $1-8=-7\ne0$.
So by @lem:node-condition the curve $B=(f=0)$ has an @{term:def:nodal-curve} at the $\tau$-fixed point $p=(0,0)$.

On the chart $(x,y)$ the ideal $(f,\partial_xf,\partial_yf)$ has reduced lexicographic Gröbner [basis]{.other-sense} $\{x,y\}$.
On each of the other three standard affine charts of $Y=\bP^1\times\bP^1$, the ideal of the dehomogenized equation and its two partial derivatives has Gröbner [basis]{.other-sense} $\{1\}$.
So $p$ is the only singular point of $B$.

Smoothness away from $p$ is a Zariski-open condition on the @{term:def:irreducible-closed-subset/irreducible} @{term:def:linear-system-divisors/linear-system} of invariant curves through $p$, and $B$ satisfies it.
So a general invariant curve with an @{term:def:nodal-curve} at $p$ is smooth away from $p$.
:::
