# Terminology, notation, and standard background {#sec-terminology}

## General conventions {#sec-general-conventions}

The ground field is $\bC$.
In this chapter, @{term:def:lattice/lattices} are @{term:def:free-module/free} abelian @{term:def:group/groups} of finite @{term:def:rank-of-free-module/rank} equipped with a @{term:def:polarization/nondegenerate} @{term:def:form-axioms/symmetric} bilinear form.
The K3 @{term:def:lattice/lattice} is $L_{K3}=II_{3,19}\cong U^3\oplus E_8^2$, where $E_8$ is @{term:def:definiteness/negative-definite}.
If $M$ is a @{term:def:lattice/lattice}, then $M(n)$ denotes the same abelian @{term:def:group/group} with its bilinear form multiplied by $n$.
For a @{term:not:reflection-groups-sign-convention} $M$, $O^+(M)$ @{term:def:group-orbit/preserves} a chosen component of its @{term:not:reflection-groups-sign-convention/positive-cone}. For @{term:def:signature} $(2,n)$, it @{term:def:group-orbit/preserves} a chosen component of the space of oriented positive two-planes, equivalently the type-IV @{term:def:hsd-period-domain/domain} $\bD(M)$ below.

For an @{term:def:even-lattice} $M$, its @{term:def:metric-dual/discriminant-group} and @{term:def:discquad} are $A_M=M^*/M$ and $q_M:A_M\too \bQ/2\bZ$.

A @{term:def:primitive-embedding} is an embedding whose @{term:def:kernel-cokernel/cokernel} is @{term:def:torsion-free-module/torsion-free}.
The classification and gluing theory of @{term:def:even-lattice/even} $2$-elementary @{term:def:lattice/lattices} are used in the sense of Nikulin [@Nik80].

## Surface singularities and covers {#sec-surface-terminology}

A rational double point or ADE singularity is a Du Val surface singularity.
An $A_1$-singularity is analytically $\{xy-z^2=0\}\subset\bA^3$.

The [cyclic]{.other-sense} quotient singularity

$$
\frac{1}{4}(1,1)
  =\bA^2_{u,v}/\mu_4,
\qquad
\zeta\cdot(u,v)=(\zeta u,\zeta v),
$$

has quotient @{term:def:group/group} of order $4$ and [canonical]{.other-sense} @{term:def:index} $2$.
Its [canonical]{.other-sense} index-one cover is the $A_1$-singularity $\bA^2/\{\pm1\}$.
The index-one map $\bA^2/\{\pm1\}\to\bA^2/\mu_4$ has residual @{term:def:endomorphism-monoid/involution} $(u,v)\mapsto(iu,iv)$; on $A_1=\{ac-b^2=0\}$ with $(a,b,c)=(u^2,uv,v^2)$ this is $(a,b,c)\mapsto(-a,-b,-c)$, fixing the vertex and acting freely elsewhere. It is étale away from the vertex.
The smooth plane is instead the total space of the degree-$4$ quotient $\bA^2\to\bA^2/\mu_4$. Its fixed locus is the origin.

A normal surface is $R_1$ and $S_2$.
In particular, the $\frac{1}{4}(1,1)$-singularity is normal.
Nonnormal surfaces can occur at the KSBA boundary through conductor self-gluings.

The terms index-one cover, reflexive power, deminormal, semi-log-canonical, and divisorially log @{term:def:mmp-singularities/terminal} are used in the standard MMP sense [@KM98; @Kol23a; @Stacks].
In particular, an slc pair is tested by requiring the normalized pair with conductor to be log @{term:def:mmp-singularities/canonical}, not klt.

## K3, Enriques, and Coble terminology {#sec-surface-classes}

A @{term:def:k3-surface/k3-surface} is a @{term:def:smooth-projective-surface} $X$ with $K_X\sim0$ and $H^1(X,\mathcal O_X)=0$.
An @{term:def:enriques-surface} is a @{term:def:smooth-projective-surface} $Z$ with $2K_Z\sim0$, $K_Z\not\sim0$, and $q(Z)=0$; see [@CD89; @CDL25].

::: {.definition #def:singular-coble title="singular Coble quotient" defines="singular Coble quotient"}
A @{term:def:singular-coble} is a normal rational surface $V^\sharp$ obtained as the quotient of a @{term:def:k3-surface/k3-surface} $X^\sharp$ with one $A_1$-singularity by a nonsymplectic @{term:def:endomorphism-monoid/involution} that fixes the singular point and is otherwise @{term:def:free-module/free} in codimension one.
The quotient has one singularity of type $\frac{1}{4}(1,1)$.
:::

::: {.definition #def:resolved-coble title="resolved Coble surface" defines="resolved Coble surface; w-v|$\wV$"}
The @{term:def:resolved-coble} (@def:coble-surface) $\wV$ is the @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} of $V^\sharp$.
It is a smooth rational surface satisfying

$$
|-K_{\wV}|=\varnothing,
\qquad
|-2K_{\wV}|\ne\varnothing
$$

on the classical one-node locus.
:::

The smooth one-boundary Coble class and the classical locus are distinct: in the terminology of @rmk:coble-class-smooth-antinbicanonical, the latter consists of those surfaces admitting a plane presentation by ten distinct nodes. That additional condition is not part of the preceding singular-quotient definition.
On the specified one-node locus, the curve $C$ of @sec-anti-bicanonical is the entire unique anti-bicanonical divisor of $\wV$, so $\mu^*(2K_{V^\sharp})=2K_{\wV}+C\sim0$. The singular quotient is therefore numerically $K$-trivial, with $2K_{V^\sharp}\sim0$ by @thm:coble-log-enriques-resolution.

## Polarizations {#sec-polarization-terminology}

A quasipolarization is a @{term:def:nef-cone/nef} and big line bundle.
A @{term:def:numerical-polarization/polarization} is @{term:def:ample-line-bundle}.
In the Coble setting, the natural class on $\wV$ is @{term:def:orthogonal-complement/orthogonal} to the anti-bicanonical $(-4)$-curve and is therefore not @{term:def:ample-line-bundle}.
It becomes @{term:def:ample-line-bundle} after contracting the [complete]{.other-sense} null locus.

## Period domains and Heegner divisors {#sec-period-terminology}

For a @{term:def:lattice/lattice} $T$ of @{term:def:signature} $(2,n)$, a connected type-IV @{term:def:hsd-period-domain/domain} is

$$
\bD(T)
 =\Bqty{
 [\omega]\in\bP(T\otimes_\ZZ\bC)
 : (\omega,\omega)=0,
   (\omega,\overline\omega)>0
 }^{+}.
$$

If $\Gamma\subset O^+(T)$ is @{term:def:hsd-arithmetic-subgroup/arithmetic}, the quotient $\Gamma\backslash\bD(T)$ is a quasi-projective @{term:def:hsd-orthogonal-modular-form/orthogonal} modular variety.
For a negative vector $r\in T$, the @{term:def:codomain-of-a-map/image} of $\bD(T)\intersect r^\perp$ is a Heegner divisor or arrangement divisor.
See [@BB66; @Loo02] for the compactification theory and [@Nik80; @Nam85] for the relevant @{term:def:enriques-lattice} geometry.

A @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} line in $T$ determines a zero-dimensional Baily--Borel @{term:def:hsd-boundary-component}, called a $0$-cusp. A @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} plane determines a one-dimensional @{term:def:hsd-boundary-component}, called a $1$-cusp. The @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:group-orbit/orbit}, not merely the rational @{term:def:isotropic-subspace}, is part of the cusp datum.

## Reflection theory {#sec-reflection-terminology}

Let $M$ be @{term:def:definiteness/hyperbolic}.
For a negative vector $r\in M$, the @{term:def:reflection-in-a-vector/reflection} is

$$
w_r(x)=x-\frac{2(x,r)}{r^2}r.
$$

The vector $r$ is a root if $w_r\in O(M)$. For @{term:def:saturation/primitive} $r$, this is equivalent to $2\divisibility(r)\in r^2\bZ$: primitivity makes $\bQ r\cap M=\bZ r$, so the displayed @{term:def:reflection-in-a-vector/reflection} is integral exactly when $2(x,r)/r^2$ is an integer for every $x\in M$.

A Coxeter chamber is a fundamental chamber for a @{term:def:reflection/reflection-group} acting on the @{term:not:reflection-groups-sign-convention/positive-cone}.
Its codimension-one @{term:not:coxeter-polytope-faces/walls} are perpendicular to simple roots.
A @{term:def:parabolic-subdiagram} determines an @{term:def:isotropic-subspace/isotropic} ray and hence a Type II direction.
An @{term:def:elliptic-subdiagram} determines a Type III @{term:def:closed-cone/cone}.
The terminology and algorithms are those of Vinberg [@Vin72; @Vin75].

## Degenerations and integral-affine structures {#sec-degeneration-terminology}

A @{term:def:kulikov-model} is a @{term:def:kulikov-model/semistable} $K$-trivial model of a degeneration of @{term:def:k3-surface/k3-surfaces} (see [@Kul77; @PP81]).
Type II degenerations have @{term:def:dual-complex} a segment; Type III degenerations have @{term:def:dual-complex} a $2$-sphere.
Type III @{term:def:dual-complex/dual-complexes} carry [canonical]{.other-sense} integral-affine structures with singularities [@Eng18; @EF21; @GHK15a].

A @{term:def:coble-divisor-model} is a Kulikov or @{term:def:dlt-model} carrying a @{term:def:nef-cone/nef} extension of the distinguished divisor.
Its integral-affine @{term:def:numerical-polarization/polarization} is a weighted balanced graph on the @{term:def:dual-complex} (see [@ABE22; @AE22]).
A visible curve is a curve class [represented]{.other-sense} by a @{term:def:free-category/path} joining affine singularities with @{term:def:calculus-horizontal-section/parallel} monodromy.
Collapsing such a @{term:def:free-category/path} can merge two $I_1$ affine singularities into an $I_2$ singularity.

## KSBA and semitoroidal compactifications {#sec-compactification-terminology}

A KSBA @{term:def:ksba-compactification/stable-pair} $(X,B)$ is a @{term:def:projective-variety/projective} deminormal pair such that $(X,B)$ is slc and $K_X+B$ is @{term:def:ample-line-bundle} and $\bQ$-Cartier [@Kol23a].
For small-coefficient polarized @{term:def:index-of-calabi-yau-pair/calabi-yau-pairs}, boundedness and independence of sufficiently small $\epsilon$ are used in the form of [@KX20; @Bir23].

A @{term:def:toroidal-compactification} is defined by compatible rational polyhedral fans at the @{term:def:hsd-boundary-component/rational-boundary-components}.
A @{term:def:semitoroidal-compactification} is defined by compatible @{term:def:semitoroidal-compactification/semifans}; @{term:def:closed-cone/cones} may have infinitely many rational generators [@Loo02; @AE23].
A @{term:def:generalized-coxeter-semifan/generalized-coxeter-semifan} is obtained from a Coxeter fan by removing the @{term:not:coxeter-polytope-faces/walls} generated entirely by roots that do not occur in the stable-pair combinatorics [@AET23; @AEGS25].
