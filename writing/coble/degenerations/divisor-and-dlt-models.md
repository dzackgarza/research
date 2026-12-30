# Divisor models and dlt degenerations {#sec-divisor-dlt-models}

## Divisor models

::: {.definition #def:coble-divisor-model title="Divisor model" defines="divisor model; divisor-models|divisor models; initial-divisor-models|Divisor models"}

Let $\mcx^*\to C^*=C\setminus\{0\}$ be a family of smooth @{term:def:k3-surface/k3-surfaces}, let $L^*$ be a relatively big and @{term:def:nef-cone/nef} line bundle on
$\mcx^*$, and let $\mcr^*\in|L^*|$ have no vertical components.
A @{term:def:coble-divisor-model} is a Kulikov extension $\mcx\to(C,0)$ together
with a relatively @{term:def:nef-cone/nef} line bundle $L$ extending $L^*$ and an
extension $\mcr\in|L|$ of $\mcr^*$ such that $\mcr_0$ contains no
stratum of $\mcx_0$ [@AE23, Definitions 3.10--3.11].
:::

The last condition excludes a component, double curve, or triple point
as a stratum contained in $\mcr_0$; it permits proper intersections
with double curves. In Type III, restriction gives the associated
@term:def:integral-affine-divisor by taking
$L_i=L|_{V_i}$ on a component $V_i$, and taking the weight
$n_{ij}=L_i\cdot D_{ij}$ [@ABE22, Definition 5.19]. Quotients by the
[regular]{.other-sense} @{term:def:enriques-surface/enriques-involution} are the separate @{term:def:dlt-model/half-divisor-models} of
@def:dlt-model [@AEGS25, Definition 4.7].

## dlt models and involution pairs

::: {.definition #def:dlt-model title="dlt models and half-divisor models" defines="dlt model; half-divisor model; mcz|$\mcz$; mcz-mcr-mcz|$(\mcz,\mcr_{\mcz})$; half-divisor-models|half-divisor models; dlt-models|dlt models; initial-dlt-models|Dlt models"}

Let $\mcx \to (C,0)$, resp. $(\mcx,\mcr)\to(C,0)$, be a @{term:def:kulikov-model}, resp. a @{term:def:coble-divisor-model}, of Enriques @{term:def:k3-surface/k3-surfaces} on which the @{term:def:enriques-surface/enriques-involution} $\iota_\En$ is a [regular]{.other-sense} @{term:def:endomorphism-monoid/involution} of $\mcx$, resp. a [regular]{.other-sense} @{term:def:endomorphism-monoid/involution} that @{term:def:group-orbit/preserves} $\mcr$.
The @{term:def:dlt-model}, resp. the @{term:def:dlt-model/half-divisor-model}, is the quotient by the @{term:def:enriques-surface/enriques-involution}:
$$
\mcz \definedas \mcx/\iota_\En,
\qquad\text{resp.}\qquad
(\mcz, \mcr_{\mcz}) \definedas (\mcx, \mcr)/\iota_\En
$$
[@AEGS25, Def. 4.7].
:::

For a fixed Picard–Lefschetz transform $\lambda$, the construction of
[@AEGS25, Remark 4.11] establishes @{term:def:dlt-model/half-divisor-models} for generic
degenerations. On a nongeneric @{term:def:kulikov-model} the @{term:def:enriques-surface/enriques-involution} may
extend only birationally; this can happen already in Type I when the
central @{term:def:base-scheme/fiber} acquires a $(-2)$-curve. Contracting the $ADE$
configurations that form its indeterminacy locus makes the @{term:def:endomorphism-monoid/involution}
[regular]{.other-sense} on the resulting model. Its quotient is generally dlt rather
than a Kulikov-type normal crossings model.

::: {.definition #def:dlt-involution-pair title="Polarized involution pair" defines="$(K+D)$-trivial polarized involution pair; polarized involution pair; involution pair; involution pairs"}

A @{term:def:dlt-involution-pair} $(X,D,\iota)$ consists
of a normal @{term:def:projective-variety/projective} surface $X$, a reduced effective divisor $D$,
and an @{term:def:endomorphism-monoid/involution} preserving $D$, subject to three conditions:

1. $K_X+D$ is Cartier and linearly equivalent to zero.
2. The fixed locus consists of an @{term:def:ample-line-bundle} Cartier divisor $R$ and
   possibly isolated points.
3. $(X,D+\eps R)$ is log @{term:def:mmp-singularities/canonical} for $0<\eps\ll1$.

These are the conditions of [@AT17, Definition 2.1].
:::

For such a pair, put $\pi\colon X\to Y=X/\iota$, $C=\pi(D)$, and
$B=\pi(R)$. Then $(Y,C)$ is log del Pezzo of @{term:def:index} at most two,
$B\in|-2(K_Y+C)|$ is @{term:def:ample-line-bundle} Cartier, and the Hurwitz identity is
$$
K_X+D+\eps R
=\pi^*\qty{K_Y+C+\frac{1+\eps}{2}B}
$$
[@AT17, Lemma 2.3]. In the AEGS component construction this ramified
@{term:def:endomorphism-monoid/involution} is $\iota_{\mathrm{dP}}$. The second @{term:def:endomorphism-monoid/involution}
$\iota_\En$ gives the Enriques quotient used in @def:dlt-model;
its relation to the component covers is described in
[ADE and folded components](#sec-abcde-surfaces)
[@AEGS25, §6 and Proposition 6.1].

::: {.proposition #prop:enriques-quotient-dual-complex title="Dual complexes of Enriques quotients"}

Let $\mcx \to (C,0)$ be a @{term:def:kulikov-model} of Enriques @{term:def:k3-surface/k3-surfaces}, and assume that the @{term:def:enriques-surface/enriques-involution} of the general @{term:def:base-scheme/fiber} extends to an @{term:def:endomorphism-monoid/involution} $\iota_{\En,0}$ of the central @{term:def:base-scheme/fiber}.

1. If $0\in C$ maps to a $0$-cusp of $\overline{F}^{BB}_{(10,10,0)}$, then $\Gamma(\mcx_0)$ is a $2$-sphere.
   At the $0$-cusp $(10,10,0)_1$ the action of $\iota_{\En,0}$ on $\Gamma(\mcx_0)$ is an antipodal @{term:def:endomorphism-monoid/involution}, and the quotient is $\RP^2$.
   At the $0$-cusp $(10,8,0)_1$ the action is a hemispherical @{term:def:endomorphism-monoid/involution}, and the quotient is a disc $\Dc^2$.

2. In Type $\latII$, $\Gamma(\mcx_0)$ is a segment.
   At the cusp $(8,8,0)_0$ the @{term:def:endomorphism-monoid/involution} flips the segment, and at the cusp $(8,6,0)_0$ it fixes the segment

[@AEGS25, Sec. 3.2].

Let $(\mcz,\mcr_\mcz)\to(C,0)$ be a @{term:def:dlt-model/half-divisor-model} for $\fentwo$ for the @{term:def:coble-divisor-model/divisor-models} of [@AEGS25, Prop. 4.5].
In Type $\mathrm{III}$, $\Gamma(\mcz_0) = \RP^2$ at cusp $1$ and $\Gamma(\mcz_0) = \Dc^2$ at cusps $2$ to $5$.
In Type $\latII$, $\Gamma(\mcz_0)$ is a segment [@AEGS25, Prop. 4.8].
:::

::: {.proof proves="prop:enriques-quotient-dual-complex"}
The cusp and @{term:def:endomorphism-monoid/involution} classification in [@AEGS25, §3.2] gives the two @{term:def:path-connectedness/sphere} actions in Type III and the two actions on the interval in Type II.
The antipodal action identifies opposite points and hence gives the @{term:def:projective-morphism-of-schemes/projective} plane.
A @{term:def:reflection-in-a-vector/reflection} exchanging the hemispheres leaves a @{term:def:closed-subset/closed} hemisphere as @{term:def:fundamental-domain}, with the equator fixed, giving a disc.
For an interval both the identity and @{term:def:reflection-in-a-vector/reflection} have an interval as quotient.
For the indicated @{term:def:dlt-model/half-divisor-models} (see [@AEGS25, Proposition 4.8]) identifies these quotients with the @{term:def:dual-complex/dual-complexes} downstairs and assigns the antipodal case to cusp $1$ and the hemisphere case to cusps $2$ through $5$.
:::

## Integral affine data

::: {.theorem #thm:ia-data-verdict title="Combinatorial type and limiting periods"}

Consider the ramification divisor and the Enriques K3 degenerations
of [@AEGS25, §4.1]. The combinatorial data of their @{term:def:coble-divisor-model/divisor-models} can
be chosen constant for a fixed Picard--Lefschetz transformation. In
Type III these data are [represented]{.other-sense} by
$(\Gamma(\mcx_0),R_{\IA})$: the triangulated integral-affine @{term:def:singular-integral-affine-surface/sphere},
its component-pair deformation types, and the @{term:def:numerical-polarization/polarization} classes
under topological identifications. They determine the combinatorial
type of the KSBA @{term:def:ksba-compactification/stable} limit [@AE23, Theorem 8.11(5), Definition 8.12,
and Corollary 8.13].

The loci of monodromy invariants giving a fixed @{term:def:ksba-compactification/stable} combinatorial
type determine the @{term:def:semitoroidal-compactification/semifan}. @{term:def:closed-cone/initial-cones} [index]{.other-sense} boundary strata, with the
@{term:def:hsd-arithmetic-subgroup/arithmetic} identifications of the compactification; a stratum is a
moduli space, not the @{term:def:closed-cone/cone} itself [@AE23, §5C and Theorem 9.3;
@AEGS25, Theorem 5.9]. Fixing the Picard--Lefschetz transformation and
these combinatorial data does not determine the @{term:def:isomorphism-of-objects/isomorphism} class of
the @{term:def:ksba-compactification/stable} limit: nonuniqueness already occurs in Type II.
:::

::: {.proof proves="thm:ia-data-verdict"}

The constancy and determination of @{term:def:ksba-compactification/stable} combinatorial type are the
consequences of recognizability stated in [@AEGS25, §4.1], using
[@AE23, Theorem 8.11(5) and Corollary 8.13]. The @{term:def:semitoroidal-compactification/semifan} is recovered
from these loci by [@AE23, Theorem 9.3]. Its moduli strata retain
@{term:def:period-map/period} parameters: [@AE23, Theorem 9.12] describes the polarized ADE
component triples, and the component and [gluing data]{.other-sense} are recorded separately [@AE23, Remark 9.15].
The Enriques @{term:def:semitoroidal-compactification} is the normalization of the corresponding @{term:def:ksba-compactification/ksba-compactification} (see [@AEGS25, Theorem 5.9]).

For nonuniqueness, fix a one-dimensional Baily--Borel @{term:def:hsd-boundary-component}. Its [elliptic]{.other-sense} parameter has uncountably many $j$-values:
the component is a modular curve, and its map to the $j$-line is
nonconstant [@Ste91, §4.3.16--4.3.17]. The Enriques compactification
maps onto this @{term:def:hsd-boundary-component}, and its @{term:def:ksba-compactification/stable-pairs} recover the
[elliptic]{.other-sense} $j$-invariant [@AEGS25, proof of Theorem 5.9]. Consequently
there are @{term:def:ksba-compactification/stable} limits with uncountably many distinct recovered
$j$-values. These are limits of one-parameter degenerations, by the
construction of the stable-pair closure [@AEGS25, §5.3].

For each such value choose a degeneration and, after finite @{term:def:base-scheme/base-change}, a @{term:def:coble-divisor-model} and an identification of the integral
cohomology of its general K3 @{term:def:base-scheme/fiber} with the K3 @{term:def:lattice/lattice}. The
Picard--Lefschetz transformation is then an integral matrix on a
fixed finite-rank @{term:def:lattice/lattice}. There are only countably many such
matrices, since they form a subset of a finite Cartesian power of
$\bZ$. Thus one transformation occurs for at least two distinct
$j$-values. The constancy statement supplies @{term:def:coble-divisor-model/divisor-models} with the
same combinatorial data for those degenerations. Their @{term:def:ksba-compactification/stable} limits
are non-isomorphic because their recovered $j$-invariants differ.
This argument uses only transformations of actual degenerations;
it requires no assertion that every @{term:def:isotropic-subspace/isotropic} @{term:def:lattice/lattice} vector is
geometrically admissible.
:::

The construction of the central @{term:def:base-scheme/fiber} therefore includes its @{term:def:period-map/period}
and gluing parameters as well as its combinatorial data. For Type III
these gluings appear in [@AE22, Construction 6.15]; the corresponding
Type II geometry is described in [@AET23, §6F]. The relative Proj in
@prop:half-divisor-stable-limit is the final contraction of a
constructed @{term:def:dlt-model/half-divisor-model}. Determining that model uses the
[integral-affine construction](#sec-ias-degenerations) and its
component and [gluing data]{.other-sense} [@AEGS25, §4 and Corollary 4.9].

## Half-divisor models

::: {.proposition #prop:half-divisor-stable-limit title="Stable limits from half-divisor models"}

Let $\pi\colon(\mcz,\mcr_\mcz)\to(C,0)$ be a @{term:def:dlt-model/half-divisor-model} for $\fentwo$ for the @{term:def:coble-divisor-model/divisor-models} of [@AEGS25, Prop. 4.5].
Then the @{term:def:fiber-cofiber/fibers} of $\mcz$ have slc singularities, $K_\mcz + \eps\mcr_\mcz$ is relatively big and @{term:def:nef-cone/nef} over $C$, and $\mcr_\mcz$ contains no log @{term:def:mmp-singularities/canonical} centers [@AEGS25, Prop. 4.8].
The KSBA @{term:def:ksba-compactification/stable} limit of the degeneration $(\mcz^*, \eps\mcr_\mcz^*)\to C^*$ is
$$
\Proj_C \bigoplus_{n\geq0} \pi_*\OO_{\mcz}(n\mcr_\mcz)
$$
[@AEGS25, Cor. 4.9].
This @{term:def:ksba-compactification/stable} limit is a point of $\ksbacpt{\fentwo}$, whose points are the pairs $(Z, \eps R_Z)$ and their KSBA @{term:def:ksba-compactification/stable} limits [@AEGS25, Sec. 5.3].
These are pairs $(Z, \eps R_Z)$ with slc singularities and $K_Z\equiv 0$, in which $R_Z$ is an @{term:def:ample-line-bundle} $\QQ$-Cartier divisor [@AEGS25, Sec. 1].
:::

::: {.proof proves="prop:half-divisor-stable-limit"}
The @{term:def:coble-divisor-model/divisor-models} of [@AEGS25, Proposition 4.5] satisfy precisely the hypotheses of [@AEGS25, Proposition 4.8].
The latter gives the slc @{term:def:base-scheme/fibres}, the relative bigness and nefness and the avoidance of log @{term:def:mmp-singularities/canonical} centres.
Their relative log @{term:def:mmp-singularities/canonical} contraction is therefore the relative Proj in [@AEGS25, Corollary 4.9].
Replacing the section algebra by a positive Veronese to clear denominators leaves its Proj unchanged.
The resulting divisor is @{term:def:ample-line-bundle} on the contracted @{term:def:base-scheme/fibre}, and the pair is the @{term:def:ksba-compactification/stable} extension of the given punctured family.
It thus belongs to the closure defining $\ksbacpt{\fentwo}$.
:::
