---
unit: research-program
status: conjectural
tags:
  - halphen
  - rational-elliptic
  - git
  - ksba
notes: |-
  Provenance: the research statement, section "Future Work / Halphen and rational elliptic surfaces".
---

# Moduli of index 2 Halphen and rational elliptic surfaces {#sec-halphen-index-2-moduli-program}


## Definitions and known moduli

::: {#def:halphen-surface-index .definition title="Index, Halphen pencil, Halphen surface" defines="rational elliptic surface; rational genus-one surface; Halphen index; rational-elliptic-surfaces|rational elliptic surfaces; halphen-pencil-of-index-m|Halphen pencil of index $m$; halphen-surface-of-index-m|Halphen surface of index $m$; index; initial-index|Index"}

A @{term:def:halphen-surface-index/rational-genus-one-surface} is a smooth @{term:def:projective-variety/projective} rational surface $Y$ with a @{term:def:relatively-minimal-fibration} $\pi: Y\to\PP^1$ whose generic [fiber]{.other-sense} is a smooth geometrically integral curve of genus one. The term @{term:def:halphen-surface-index} is also used here without requiring a section; a section makes the fibration Jacobian.
Its @{term:def:halphen-surface-index/index} is the [minimal]{.other-sense} $m$ with $\pi$ given by $|-mK_Y|$.
A @{term:def:halphen-surface-index/halphen-pencil-of-index-m} is the plane pencil associated with such a fibration by a blowdown to $\PP^2$: its members have @{term:def:degree-of-plane-pencil/degree} $3m$ and nine, possibly infinitely near, @{term:def:base-point-linear-system/base-points} of multiplicity $m$ [@MZ21, §1]. Its resolved @{term:def:halphen-surface-index/rational-genus-one-surface} is a @{term:def:halphen-surface-index/halphen-surface-of-index-m}. The minimality of $m$ is part of the @{term:def:halphen-surface-index/index} condition.
:::

::: {.definition #def:halphen-index-two-family title="Families of index-two Halphen fibrations" defines="index-two Halphen family; h-2|$\mathcal H_2$"}

Over a @{term:def:calculus-integrable/complex-scheme} $B$, an @term:def:halphen-index-two-family is a diagram of algebraic spaces $Y\xrightarrow{\pi}P\to B$ with $Y\to B$ smooth and proper, $P\to B$ a smooth proper family of genus-zero curves, and $\pi$ a @{term:def:flat-morphism/flat} proper @{term:def:cells/morphism} whose @{term:def:base-scheme/geometric-fibres} over $B$ are @{term:def:relatively-minimal-fibration/relatively-minimal} Halphen fibrations of @{term:def:halphen-surface-index/index} two. An @{term:def:isomorphism-of-objects/isomorphism} consists of @{term:def:isomorphism-of-objects/isomorphisms} of $Y$ and $P$ commuting with $\pi$. These groupoids, with @{term:def:pullback-square}, define $\mathcal H_2$ on the fppf site. A coordinate on $P$, section of $\pi$, plane model, and multisection are separate extra data.
:::

::: {.definition #def:halphen-chosen-fibre-family title="A specified fibre of type $I_k$" defines="Halphen family with a chosen $I_k$ fibre; h-2-k-fib|$\mathcal H_{2,k}^{\mathrm{fib}}$"}

For $0\leq k\leq9$, a @term:def:halphen-chosen-fibre-family is $(Y\xrightarrow{\pi}P\to B,t)$ with $Y\to P\to B$ an @term:def:halphen-index-two-family and $t:B\to P$ a section such that $F=\pi^{-1}(t(B))$ is a relative effective Cartier divisor whose @{term:def:base-scheme/geometric-fibres} are simple @{term:def:base-scheme/fibres} of Kodaira type $I_k$. Its stack is $\mathcal H_{2,k}^{\mathrm{fib}}$. Here $I_0$ means a smooth genus-one @{term:def:base-scheme/fibre}; for $k>0$ the notation is that of @sec-kodaira-fibres-monodromy. @{term:def:isomorphism-of-objects/initial-isomorphisms} preserve $t$, but no ordering of the components of $F$ is chosen. For $k>0$, let $\mathcal H_{2,k}\subset\mathcal H_2$ instead denote the @{term:def:subcategory} in groupoids consisting of families whose @{term:def:base-scheme/geometric-fibres} each have at least one simple $I_k$ @{term:def:base-scheme/fibre}, without selecting it; put $\mathcal H_{2,0}=\mathcal H_2$. Forgetting $t$ defines $\mathcal H_{2,k}^{\mathrm{fib}}\to\mathcal H_{2,k}$.
:::

::: {.definition #def:halphen-polarized-family title="A chosen polarization on a Halphen family" defines="polarized Halphen family"}

Fix a Hilbert polynomial $P_L$. A @term:def:halphen-polarized-family is an object of one of the preceding family problems with a @{term:def:ample-line-bundle/relatively-ample} line bundle $L$ on $Y$ of Hilbert polynomial $P_L$ on every @{term:def:base-scheme/geometric-fibre}; an @{term:def:isomorphism-of-objects/isomorphism} includes an @{term:def:isomorphism-of-objects/isomorphism} of $L$. Its relative-Picard-class version instead retains a section $\ell\in\operatorname{Pic}_{Y/B}(B)$ whose geometric values are @{term:def:ample-line-bundle} of the specified type. Forgetting $L$, or $\ell$, recovers the indicated unpolarized problem. Numerical and Picard classes on individual rational @{term:def:base-scheme/fibres} agree as in @prop:coble-relative-picard-cohomology, while a relative class need not have a global line-bundle representative.
:::

::: {.definition #def:halphen-marked-res title="The marking in Miranda--Zanardini's moduli space" defines="marked rational elliptic surface of index two; marked rational elliptic surface; Marked rational elliptic surfaces"}

Start with a smooth index-two Halphen surface $Y$ (@def:halphen-surface-index) and a chosen smooth rational bisection $\theta$. In the published definition of Miranda--Zanardini [@MZ21, §1, p. 2 of the accepted manuscript], the @term:def:halphen-marked-res is the pair $(\bar Y,\theta)$ obtained by contracting the @{term:def:base-scheme/fibre} components disjoint from $\theta$; $\bar Y$ has only rational double points and $\theta$ is @{term:def:ample-line-bundle/relatively-ample}. The marking is the curve, not a Picard-lattice marking or an ordering of @{term:def:base-scheme/fibre} components. The smooth pair $(Y,\theta)$ is a separate family problem. The published Theorem 1.1 uses the contracted object.
:::

::: {.proposition #prop:known-halphen-moduli title="Moduli of rational elliptic surfaces of index $1$ and $2$"}

1. @{term:def:halphen-marked-res/marked-rational-elliptic-surfaces} of @{term:def:halphen-surface-index/index} $1$ (@def:halphen-surface-index) depend on $8$ parameters. Plane cubic pencil presentations are parametrized by an open subset of the $16$-dimensional Grassmannian $\Gr(2,10)$ before quotienting by @{term:def:projective-variety/projective} changes of coordinates.
   Marked @{term:def:halphen-surface-index/rational-elliptic-surfaces} of @{term:def:halphen-surface-index/index} at least $2$ depend on $9$ parameters; the additional parameter is the choice of the multiple @{term:def:base-scheme/fiber} (@def:multiple-fibre) [@MZ21, §1].

2. A rational Weierstrass fibration $X\to\PP^1$ is defined by a pair of forms $(A,B)$, up to the action of $k^*\times\SL(V_1)$.
   The point of the GIT quotient of [@Mir81, §4] [represented]{.other-sense} by $(A,B)$ is [stable]{.other-sense} if and only if $X$ has a smooth generic @{term:def:base-scheme/fibre} and the associated [elliptic]{.other-sense} surface has only reduced @{term:def:base-scheme/fibres} (see [@Mir81, Thm. 6.2]).
   The [stable]{.other-sense} locus $W_1$ is a coarse moduli space for [stable]{.other-sense} rational Weierstrass fibrations, and the GIT quotient of [@Mir81, §4] is a compactification $\overline W_1$ of it [@Mir81, Thm. 7.2 and §7].

3. Miranda--Zanardini construct a moduli space for the contracted marked pairs $(\bar Y,\theta)$ of @{term:def:halphen-surface-index/index} $2$ in @def:halphen-marked-res as a noncomplete toric variety of dimension $9$, the quotient of an affine toric variety by an action of $\mathbb G_m$. Their Theorem 2.3 gives a correspondence of geometric @{term:def:isomorphism-of-objects/isomorphism} classes with the specified $(4,3)$ branch curves, not a relative stack @{term:def:equivalence-of-objects} or a simultaneous resolution [@MZ21, Thm. 2.3].
   It has compactifications that are @{term:def:complete-toric-variety/complete-toric-varieties}, the quotients of $\mathbb A^{12}$ by actions of $\mathbb G_m^3$ [@MZ21, Thm. 1.1].

4. Let $V = H^0(\PP^2,\mathcal O_{\PP^2}(1))$.
   A Halphen pencil of @{term:def:halphen-surface-index/index} $2$ is a point of $\Gr(2, S^6V^*)$, and [@Zan23, Thms. 1.4--1.6] give the criteria for its stability and semistability under $\SL(V)$ by the types of the singular @{term:def:base-scheme/fibers} of its @{term:def:halphen-surface-index}.
:::

::: {.proof}
A pencil of plane cubics is a two-plane in the ten-dimensional space of cubics.
This gives $2(10-2)=16$ dimensions before dividing by $\PGL_3$ of dimension eight.
A general pencil has finite @{term:def:group-orbit/stabilizer}, since its nine @{term:def:base-point-linear-system/base-points} include a @{term:def:projective-action/projective} frame.
In higher @{term:def:halphen-surface-index/index} one chooses the @{term:def:base-scheme/fibre} supporting the @{term:def:multiple-fibre} and a @{term:def:torsion-module/torsion} datum of fixed order, the latter a finite choice [@MZ21, §1 and Theorem 1.1].

In the Weierstrass presentation the changes of scale and [base]{.other-sense} coordinates give the stated action.
The reduced-fibre criterion is [@Mir81, Theorem 6.2].
The universal property on the [stable]{.other-sense} locus follows from [@Mir81, Theorem 7.2], and taking its closure in the @{term:def:projective-action/projective} quotient gives the indicated compactification.
For @{term:def:halphen-surface-index/index} two apply [@MZ21, Theorem 2.3] to the contracted marked model, then [@MZ21, Theorem 1.1] to the toric quotient.
The dimension of the compactifications is $12-3=9$.
Finally an index-two pencil is spanned by two sextics, hence defines the stated Grassmannian point.
The stability criteria for this action are [@Zan23, Theorems 1.4–1.6].
:::

## The lattice matching

::: {.definition #def:halphen-double-cover-family title="A chosen double cover and its simultaneous resolution" defines="Halphen double-cover family; k-h-2-k|$\mathcal K_{H,2,k}$"}

A @term:def:halphen-double-cover-family over an object $(Y\to P\to B,t)$ of $\mathcal H_{2,k}^{\mathrm{fib}}$, with $F=\pi^{-1}(t(B))$, retains a line bundle $A$, an @{term:def:isomorphism-of-objects/isomorphism} $\varphi:A^{\otimes2}\simeq\mathcal O_Y(F)$, and a simultaneous @{term:def:minimal-resolution-of-surface-singularity/minimal-resolution} $X\to X_0$, where
$$
X_0=\operatorname{Spec}_Y\qty{\mathcal O_Y\oplus A^{-1}}
$$
has multiplication determined by the section cutting out $F$ and $\varphi$. Require $X\to B$ to be a smooth K3 family and retain the lifted deck @{term:def:endomorphism-monoid/involution}. The stack of these data is denoted $\mathcal K_{H,2,k}$. @{term:def:isomorphism-of-objects/initial-isomorphisms} preserve the diagram, the root data, the resolution, and the @{term:def:endomorphism-monoid/involution}. The map $X\to Y$ is the composite of the resolution $X\to X_0$ and the finite double cover $X_0\to Y$.
:::

::: {.proposition #prop:halphen-k3-lattices title="The $2$-elementary lattices of Halphen K3 surfaces"}

Let $X$ be a complex @{term:def:k3-surface/k3-surface} with a nonsymplectic @{term:def:endomorphism-monoid/involution} $\iota$ whose @{term:def:invariant_coinvariant_lattices/invariant-lattice} is the entire $2$-elementary Picard @{term:def:lattice/lattice} $S$, and let $Y \definedas X/\iota$.

1. If $S = \HalphenInvariants$, then $Y$ is a Halphen surface of @{term:def:halphen-surface-index/index} two (@def:halphen-surface-index), and the fixed locus $X^\iota$ is a smooth [elliptic]{.other-sense} @{term:def:base-scheme/fibre}. The quotient map is branched along the corresponding simple @{term:def:base-scheme/fibre} of $Y$ and is unramified over its unique @{term:def:multiple-fibre} (see [@AE22, Thm. 4.1(3)]).

2. If $S = (10+k,\, 12-k,\, \delta)$ with $1\leq k\leq 9$, then $X$ has the genus-one fibration with an $I_{2k}$ @{term:def:base-scheme/fibre} described in [@AE22, §4C]; contracting the $(-1)$-curves in the special @{term:def:base-scheme/fibre} of $Y$ gives a rational index-two Halphen surface with an $I_k$ @{term:def:base-scheme/fibre}. The phrase "@{term:def:halphen-surface-index/index} $2$ Halphen @{term:def:k3-surface/k3-surface}" in that [source]{.other-sense} refers to this K3 fibration.
:::

::: {.proof}
For $(10,10,1)$ the nonsymplectic fixed-locus formula gives one genus-one curve and no rational curves.
In the Halphen case of [@AE22, Theorem 4.1(3)] this is the ramification @{term:def:base-scheme/fibre}.
Its @{term:def:codomain-of-a-map/image} is simple, so the distinct double @{term:def:base-scheme/fibre} is unramified.

For the other triples the @{term:def:lattice/lattice} construction in [@AE22, §4C] replaces the @{term:def:hyperbolic-plane/hyperbolic} summand of the Jacobian model by $U(2)$.
The @{term:def:isotropic-subspace/isotropic} direction gives the genus-one pencil without section.
On its $I_{2k}$ @{term:def:base-scheme/fibre} the fixed rational curves alternate with the other components.
The latter descend to the exceptional curves in the quotient, and their contraction leaves the $k$-cycle of the $I_k$ @{term:def:base-scheme/fibre}, with the @{term:def:nodal-curve/nodal} convention for $k=1$.
This is the index-two quotient pencil of that construction.
:::

The @{term:def:lattice/lattices} of @prop:halphen-k3-lattices(2) are the rows with $n = 1, \dots, 9$ of the Coble @{term:def:lattice/lattice} table (@sec-coble-lattice-table), both rows with $n = 8$ included.
The remaining row is $n = 10$, the @{term:def:lattice/lattice} $(20,2,1)$.

## The program

::: {#qst:halphen-index-2-period-domains .question title="Period domains and KSBA compactifications for $M_{H,2,k}$"}

Construct the moduli spaces $M_{H,2,k}$ of the Halphen surface problem $\mathcal H_{2,k}$, compare them with the @{term:def:hsd-period-domain/period} spaces furnished by the K3 construction, and construct stable-pair compactifications whose normalizations admit a semitoroidal description. Specify the pair divisor and the data on which it depends; compare every enhancement with $\mathcal H_{2,k}$ after forgetting it. The full @{term:def:codomain-of-a-map/target} includes the geometric Coble--Halphen correspondence, the Baily--Borel boundary and incidence, and the dlt and integral-affine descriptions of all @{term:def:ksba-compactification/stable} limits. The obstruction below excludes a functorial big divisor on the indicated unmarked locus, so a compactification of an enhanced problem must come with its actual [comparison]{.other-sense} to this @{term:def:codomain-of-a-map/target}.
:::

::: {.question #qst:halphen-family-period-comparison title="Halphen surfaces, branch fibres, K3 covers, and Coble quotients"}


Research: [research#874](https://github.com/dzackgarza/research/issues/874), [research#872](https://github.com/dzackgarza/research/issues/872).

Construct and compare the @{term:def:cells/morphisms}
$$
\mathcal K_{H,2,k}\longrightarrow\mathcal H_{2,k}^{\mathrm{fib}}
\longrightarrow\mathcal H_{2,k}
\longrightarrow\mathcal H_2
$$
and the quotient-and-contraction correspondence with @{term:def:terminal-coble-surface/terminal} Coble families. Compare these family constructions with the branched covers of [@Kim20, §3.1] and the quotients and contractions of [@AE22, §4C]. Determine the extra choices, inertia, and @{term:def:base-scheme/geometric-fibres} of each map, including multiple eligible @{term:def:base-scheme/fibres}, bisections, contractions, square-root data, and simultaneous resolutions. Establish the branch construction and existence of simultaneous resolutions over a given @{term:def:base-scheme/base}, and their behavior under @{term:def:base-scheme/base-change}. Determine the locus on which the @{term:def:period-map/period} has each proposed @{term:def:lattice/lattice} type. For $k=8$, determine which objects yield each of the two coparities in @tbl-coble-lattices and compare the two loci.

For each selected lattice-polarized component of $\mathcal K_{H,2,k}$, determine the open @{term:def:hsd-period-domain/period-domain}, universal monodromy, @{term:def:arithmetic-group}, and [exact]{.other-sense} Torelli statement, distinguishing the cover from its Halphen quotient. Compare the @{term:def:codomain-of-a-map/image} and any normalization with the coarse space $M_{H,2,k}$ when it exists. Compare also the smooth bisection-marked pairs $(Y,\theta)$ with the contracted marked moduli space of @prop:known-halphen-moduli(3), by relative contraction and simultaneous resolution, and with the plane-pencil GIT space of item (4). Their retained data differ from those of $\mathcal H_{2,k}$.
:::

::: {.question #qst:halphen-cusps-and-stable-models title="Cusp incidence and the geometric compactification theorem"}


Research: [research#874](https://github.com/dzackgarza/research/issues/874), [research#872](https://github.com/dzackgarza/research/issues/872).

After @qst:halphen-family-period-comparison fixes the moduli problem and its @{term:def:group/group}, classify @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, planes, and flags in its @{term:def:period-map/period} @{term:def:lattice/lattice}, with integral representatives, @{term:def:group-orbit/stabilizers}, and all boundary incidences. For every line $I$, compute $I^\perp/I$ and the appropriate @{term:def:reflection-in-a-vector/reflection} chamber or @{term:def:semitoroidal-compactification/semifan}.

Construct an effective relative pair divisor on the specified polarized or marked family, establish the hypotheses for recognizability on its K3 cover, and determine its descent to the Halphen model. Use the integral-affine, Symington-surgery, Kulikov, and dlt constructions of [@AE22, §§6--8] to compute @{term:def:ksba-compactification/stable} limits and the regions of monodromy invariants with constant @{term:def:ksba-compactification/stable} combinatorial type. Prove the claimed normalized KSBA/semitoroidal [comparison]{.other-sense}, including compatibility at one-dimensional cusps, and compare it with the existing toric and plane-pencil compactifications.
:::

::: {#qst:halphen-multiple-fiber-divisor .question title="A divisor constructed from the multiple fiber"}


Research: [research#874](https://github.com/dzackgarza/research/issues/874), [research#872](https://github.com/dzackgarza/research/issues/872).

A Halphen surface of @{term:def:halphen-surface-index/index} $m\geq 2$ has a unique multiple @{term:def:base-scheme/fiber} of multiplicity $m$ [@MZ21, §1].
Can that @{term:def:base-scheme/fiber}, together with a suitable [canonical]{.other-sense} @{term:def:base-scheme/horizontal} divisor,
be used to construct a @{term:def:recognizable-divisor/recognizable} @{term:def:numerical-polarization/polarizing} divisor $R$ on a specified family problem? On a polarized or bisection-marked enhancement, determine which relative divisor is part of the data and which, if any, is canonically constructed from it. On the unmarked positive-Mordell--Weil-rank locus, the required functorial divisor is obstructed by @prop:halphen-translation-polarization-obstruction.

For an enhancement retaining a plane model or @{term:def:base-scheme/horizontal} multisection, construct the divisor from those data and prove recognizability. If a coarse-space construction is used, determine its relation to the unmarked family problem and its @{term:def:hsd-period-domain/period} space. On the extremal locus, determine whether a functorial @{term:def:numerical-polarization/polarizing} divisor exists and construct it when possible.
:::

Write $F$ for the @{term:def:base-scheme/fiber} class of the Halphen fibration, so that
$F=-mK_Y$ and $F^2=0$. Every divisor supported on @{term:def:base-scheme/fibers} has @{term:def:degree-line-bundle-curve/degree}
zero on the generic @{term:def:base-scheme/fiber}. Hence $K_Y+\epsilon R$ has @{term:def:degree-line-bundle-curve/degree} zero
there when $R$ is vertical, and cannot be big: a big divisor has a
multiple whose @{term:def:complete-linear-system} defines a birational rational
map, which cannot be constant on the generic @{term:def:base-scheme/fiber}. A line bundle of
nonpositive @{term:def:degree-line-bundle-curve/degree} on a smooth @{term:def:projective-action/projective} integral curve has at most
one independent global section. This obstruction is stronger than
the failure of the multiple @{term:def:base-scheme/fiber} itself to be big.

::: {.proposition #prop:halphen-translation-polarization-obstruction title="Mordell--Weil translation obstruction to an unmarked polarization"}

Let $Y$ be a complex Halphen surface of @{term:def:halphen-surface-index/index} $m$, with @{term:def:relatively-minimal-fibration/relatively-minimal} genus-one fibration $f:Y\to\PP^1$ and @{term:def:base-scheme/fiber} class $F$.
Set $K=\mathbb C(\PP^1)$, $C=Y_\eta$ and
$J=\operatorname{Pic}^0_{C/K}$. If $J(K)$ has positive @{term:def:rank-of-free-module/rank}, then:

1. Every effective divisor with finite @{term:def:group-orbit/orbit} under
   $\operatorname{Aut}_{\PP^1}(Y)$ is vertical.
2. Every integral divisor class of finite @{term:def:group-orbit/orbit} under this @{term:def:group/group}
   has intersection zero with $F$. No big rational divisor class
   has finite @{term:def:group-orbit/orbit}.
3. The same statements hold after marking any finite collection of
   @{term:def:base-scheme/fibers}, including the multiple @{term:def:base-scheme/fiber}, and their components.
   They also hold for a functorial @{term:def:numerical-polarization/polarization} on a finite
   @{term:def:representable-morphism/representable} marking cover of the unmarked moduli stack.
:::

::: {.proof}
The Mordell--Weil @{term:def:group/group} $J(K)$ acts on its genus-one torsor $C$ by
translations. Relative minimality extends each translation uniquely
to an automorphism over the @{term:def:base-scheme/base} (see [@DM22, §1.1, p. 2]).
Choose a nontorsion point $a\in J(K)$. Over an algebraic closure of
$K$, choose an origin on $C$ to identify it with $J$.

If an effective divisor $R$ has finite @{term:def:group-orbit/orbit}, some power $t_{na}$
($n>0$) of translation fixes $R$. A @{term:def:base-scheme/horizontal} component of $R$
would give a nonempty finite support on the geometric generic
@{term:def:base-scheme/fiber}. The induced permutation of this support would have finite
order, giving a fixed point of a translation by a nonzero multiple
of $a$. A translation has a fixed point only when its translating
point is zero, a contradiction.

If a line bundle $\mathcal O_Y(D)$ has finite @{term:def:group-orbit/orbit}, choose $n>0$
with $t_{na}^*\mathcal O_Y(D)\simeq\mathcal O_Y(D)$. Represent its
restriction to the geometric generic @{term:def:base-scheme/fiber} by $\sum_i d_i[P_i]$.
Its @{term:def:degree-of-finite-morphism/degree} is $d=\sum_i d_i=D\cdot F$. @{term:def:pullback-of-divisor/initial-pullback} replaces $P_i$ by
$P_i-na$, so the difference of the two divisor classes corresponds
to $-dna$ in the degree-zero Picard @{term:def:group/group}, by the degree-and-sum
criterion [@Sil09, III, Cor. 3.5, p. 63]. Thus $dna=0$, forcing
$d=0$. On the rational surface, numerical [equivalence]{.other-sense} of integral
divisor classes is equality in the Picard @{term:def:group/group}: the total-transform
@{term:def:based-module} for the blowup of the nine basepoints has intersection form
$\operatorname{diag}(1,-1^9)$. Clearing denominators proves the
rational-class assertion. A big class has positive @{term:def:degree-line-bundle-curve/degree} on the
generic @{term:def:base-scheme/fiber} by the birational-map argument above.

All translations fix the @{term:def:base-scheme/base} pointwise. The induced permutation of
the finite sets of marked @{term:def:base-scheme/fiber} components has finite order, so a
positive power of $t_a$ @{term:def:group-orbit/preserves} all the markings and is still
nontorsion. For a finite @{term:def:representable-morphism/representable} cover of the stack, the
automorphisms of an object act on the finite set of geometric
points of the @{term:def:base-scheme/fiber} of the cover. The @{term:def:codomain-of-a-map/image} of the @{term:def:group-orbit/stabilizer} of a
lift is the @{term:def:group-orbit/stabilizer} of its @{term:def:injective-map/fiber} point and has finite @{term:def:index}.
It therefore contains a positive power of $t_a$. Functorial divisor
classes are fixed by that @{term:def:group-orbit/stabilizer}, so the same @{term:def:degree-line-bundle-curve/degree} argument
applies.
:::

The locus on which this obstruction applies is determined by the
@{term:def:base-scheme/fiber} configuration. Write $b_v$ for the number of distinct
@{term:def:irreducible-closed-subset/irreducible} components of the @{term:def:base-scheme/fiber} at $v$. Dolgachev--Martin [@DM22, Lemma 5.1, p. 20] identify $J(K)$ with $E_8/T$, where $T$ is generated by the
@{term:def:base-scheme/fiber} components modulo the reduced @{term:def:base-scheme/fiber} class in
$(-K_Y)^\perp/\mathbb Z(-K_Y)$. Each reducible @{term:def:base-scheme/fiber} contributes a
root @{term:def:lattice/lattice} of @{term:def:rank-of-free-module/rank} $b_v-1$ (the intersection form has precisely
the @{term:def:base-scheme/fiber} relation); distinct @{term:def:base-scheme/fibers} are @{term:def:orthogonal-complement/orthogonal} in this
@{term:def:definiteness/negative-definite} quotient. Thus
$$
\operatorname{rk} J(K)=8-\sum_v(b_v-1).
$$
Their §2.2, p. 9, identifies the zero-rank case with extremality.
If one @{term:def:base-scheme/fiber} has type $I_k$ and all other @{term:def:base-scheme/fibers} have @{term:def:irreducible-closed-subset/irreducible}
support, the @{term:def:rank-of-free-module/rank} is $9-k$, so the obstruction applies for
$1\leq k\leq8$. Additional reducible @{term:def:base-scheme/fibers} must be included in
the sum. For $k=9$ in this configuration the @{term:def:rank-of-free-module/rank} is zero, and
this argument does not decide existence of a [canonical]{.other-sense} @{term:def:numerical-polarization/polarization}.
General @{term:def:unnodal-coble-point-set/unnodal} Halphen surfaces of @{term:def:halphen-surface-index/index} two have no reducible
@{term:def:base-scheme/fibers} and @{term:def:rank-of-free-module/rank} eight; see [@CD12, Prop. 2.5, Rem. 2.9 and
Thm. 2.10] (published pp. 871--873).

::: {.corollary #cor:halphen-double-base-change-polarization-obstruction title="The obstruction on the double-base-change K3 cover"}

Suppose $X$ is the smooth @{term:def:relatively-minimal-fibration/relatively-minimal} K3 model of a connected
double @{term:def:base-scheme/base-change} of a Halphen fibration as in
@prop:halphen-translation-polarization-obstruction. No big class on
$X$ has finite @{term:def:group-orbit/orbit} under automorphisms preserving the fibration
and commuting with the deck @{term:def:endomorphism-monoid/involution}.
:::

::: {.proof}
Over the quadratic function-field extension, $a$ remains
nontorsion, and the translation by its @{term:def:base-scheme/base-change} extends to
the @{term:def:relatively-minimal-fibration/relatively-minimal} @{term:def:regular-scheme/regular} model. Uniqueness of the [minimal]{.other-sense}
@{term:def:regular-scheme/regular} model for a smooth curve of genus one gives this
extension [@Liu10, Theorem 9.3.21 and Corollary 9.3.24]. On the generic @{term:def:base-scheme/fiber} the translation
@{term:def:commutative-diagram/commutes} with the deck action because it is defined over $K$;
hence their extensions commute. The degree-and-sum argument of
@prop:halphen-translation-polarization-obstruction applies to
the base-changed generic @{term:def:base-scheme/fiber}. Numerical and linear [equivalence]{.other-sense}
agree for integral line bundles on a @{term:def:k3-surface/k3-surface}: if a numerically
trivial line bundle is not trivial, neither it nor its inverse
can have a nonzero section (an effective nonzero divisor has
positive intersection with an @{term:def:ample-line-bundle} divisor), whereas
Riemann--Roch and Serre duality give
$h^0(L)+h^0(L^{-1})\geq\chi(L)=2$.
Thus the finite-orbit claim holds for numerical classes as well.
A big class has positive generic-fiber @{term:def:degree-of-finite-morphism/degree}.
:::

Consequently the proposed functorially chosen @{term:def:numerical-polarization/polarizing} divisor in
@qst:halphen-multiple-fiber-divisor does not exist on the
nonextremal locus if it is required to be functorial for the
unmarked surface (or for the indicated finite marking covers).
For any invariant effective boundary $R$, the class
$K_Y+\epsilon R$ has zero @{term:def:base-scheme/fiber} @{term:def:degree-line-bundle-curve/degree}, so this fails already on
the smooth locus, before constructing a [stable]{.other-sense} degeneration.
The double-base-change K3 model satisfies the same obstruction by
@cor:halphen-double-base-change-polarization-obstruction.

## The program for $S = \HalphenInvariants$

Let $S \definedas \HalphenInvariants$ and let
$T=S^{\perp\lkt}$ for a chosen @{term:def:primitive-embedding}.

::: {.remark #rmk:halphen-smooth-branch-dimension title="The smooth branch fibre is additional moduli data"}

Here $\rank S=10$, so the K3 @{term:def:hsd-period-domain/period-domain} has dimension $20-\rank S=10$ by @prop:type-iv-dimension. The space of smooth marked pairs $(Y,\theta)$ in @prop:known-halphen-moduli(3) has dimension nine. The cover construction of @prop:halphen-k3-lattices(1) retains a smooth branch @{term:def:base-scheme/fibre}. The maps forgetting this @{term:def:base-scheme/fibre} and the bisection belong to @qst:halphen-family-period-comparison, with $k=0$ on the cover side.
:::

1. Identify the family problem parametrized by the chosen component of $\mathcal K_{H,2,0}$ and its relation to $\mathcal H_2$, including the branch @{term:def:base-scheme/fibre} and the [comparison]{.other-sense} with the smooth marked pairs of @def:halphen-marked-res.
2. Determine its universal monodromy and @{term:def:period-map/period} open set. Only then specify $F_S=\bD(T)/\Gamma$ and distinguish the @{term:def:hsd-arithmetic-subgroup/arithmetic} quotient from that open moduli space.
3. Classify $\Gamma$-orbits of @{term:def:saturation/primitive} @{term:def:isotropic-subspace/isotropic} lines, planes, and flags, determine every @{term:def:group-orbit/stabilizer} and incidence, and compute $I^\perp/I$ and its @{term:def:reflection-in-a-vector/reflection} decomposition at each zero-cusp.
4. Construct the @{term:def:numerical-polarization/polarizing} pair data on the chosen family problem and resolve @qst:halphen-multiple-fiber-divisor with the scope of the translation obstruction stated above.
5. Construct the @{term:def:dlt-model/dlt-models} and polarized integral-affine structures and determine all @{term:def:ksba-compactification/stable} limits using [@AE22, §§6--8].
6. Prove the normalized KSBA/semitoroidal [comparison]{.other-sense} and its compatibility with the forgetful and Coble--Halphen maps, as required in @qst:halphen-cusps-and-stable-models.

Related: [Coble families research program](#sec-coble-families-research-program), @{term:def:nodal-enriques-surface/nodal} Enriques moduli program (@sec-nodal-enriques-moduli-program), [computational toolchain and recipe](#sec-computational-toolchain-and-recipe).
