# The KSBA moduli space and the two target theorems {#sec-ksba-targets}

## The open KSBA moduli functor {#sec-open-ksba}

Let $\mathfrak M_{\Co,2}^{\circ}$ denote the @{term:def:codomain-of-a-map/image} of $\mathfrak S_2$ in the KSBA stack of pairs after forgetting the auxiliary @{term:def:endomorphism-monoid/involution} and @{term:def:numerical-polarization/polarization} class, on the component under consideration. Determine this @{term:def:codomain-of-a-map/image} as part of @prob:cover-singular-equivalence; it is not asserted to retain all the original data. Define $\overline{\mathfrak M}_{\Co,2}\uksba$ as its reduced closure with the fixed coefficient, volume and other numerical invariants of those pairs.

Define the relative divisor $R^\sharp$ as the divisorial fixed locus of the descended del Pezzo @{term:def:endomorphism-monoid/involution}.

## Autonomous target theorem {#sec-autonomous-target}

::: {.problem #prob:autonomous-theorem title="Target theorem A: autonomous Coble compactification"}

Research: [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671).

For the specified direct degree-two functor, determine its open @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} and prove a coarse @{term:def:period-map/period} @{term:def:isomorphism-of-objects/isomorphism} with the quotient of that @{term:def:codomain-of-a-map/image} by its universal @{term:def:geometric-monodromy}. Determine the corresponding stack presentation separately, retaining or rigidifying the stated inertia and resolving the chamber ambiguity. The @{term:def:group/group} cannot be defined as the denominator that makes the desired [comparison]{.other-sense} work.

Construct the direct @{term:def:ksba-compactification/ksba-compactification} and prove that its normalization is the @{term:def:semitoroidal-compactification} for the explicit direct Coble @{term:def:semitoroidal-compactification/semifans}. Determine all cusps, @{term:def:group-orbit/stabilizer} chambers, Type II and Type III @{term:def:ksba-compactification/stable} component pairs and their gluing, and the fan-versus-semifan loci. Prove the geometric realization and completeness of the boundary classification.

[Complete]{.other-sense} the original unpolarized objective as well: construct the compactification and moduli interpretation of @qst:coble-unpolarized-compactification and prove its relationship to the degree-two and plane-presentation constructions.
:::


::: {.theorem #thm:direct-period-misses-root-walls title="no period of the direct construction lies on a root divisor of $T_\Co$"}
Let $X$ be a @{term:def:projective-variety/projective} @{term:def:k3-surface/k3-surface}, $\iota$ a nonsymplectic @{term:def:endomorphism-monoid/involution} of $X$, $h$ an @{term:def:ample-line-bundle/ample-class} fixed by $\iota^*$, and $T\subset H^2(X,\ZZ)$ the $(-1)$-eigenspace of $\iota^*$.
Then $T\intersect\Pic(X)$ contains no class of square $-2$.

Consequently at every member $b$ of the direct one-node construction (@prop:one-node-family), with its Coble @{term:def:endomorphism-monoid/involution} $\widehat\iota_{\Co,b}$, its @{term:def:invariant_coinvariant_lattices/invariant-lattice} $S_{\Co,b}$, its anti-invariant @{term:def:lattice/lattice} $T_{\Co,b}=S_{\Co,b}^{\perp}$ and $A_b=2H_b-\alpha_b$, the @{term:def:lattice/lattice} $T_{\Co,b}\intersect\Pic(\widehat X_b)$ contains no class of square $-2$.
Equivalently, the @{term:def:period-map/period} of $\widehat X_b$ is @{term:def:orthogonal-complement/orthogonal} to no $(-2)$-vector of $T_{\Co,b}$: the @{term:def:codomain-of-a-map/image} of the direct @{term:def:period-map/period-map} is disjoint from the $(-2)$-Heegner divisor of $T_\Co$.
:::

::: {.proof}
Let $\delta\in T\intersect\Pic(X)$ with $\delta^2=-2$.

The @{term:def:ample-line-bundle/ample-class} is @{term:def:orthogonal-complement/orthogonal} to $\delta$.
The action $\iota^*$ is an isometry fixing $h$ and negating $\delta$, so
$$h\cdot\delta=(\iota^*h)\cdot(\iota^*\delta)=-h\cdot\delta,$$
an equality in $\ZZ$, hence $h\cdot\delta=0$.
At a member, $A_b$ is fixed by $\widehat\iota_{\Co,b}$, because $H_b$ and $\alpha_b$ are fixed by both @{term:def:endomorphism-monoid/involutions} of the tuple (@sec-labeled-lattice-data, and @prop:tuple-of-the-construction for the members of the construction).
So $A_b\in S_{\Co,b}$, which is @{term:def:orthogonal-complement/orthogonal} to $T_{\Co,b}$: these are the two eigenspaces of an isometry, and for $s\in S_{\Co,b}$ and $t\in T_{\Co,b}$ one has $s\cdot t=(\widehat\iota_{\Co,b}^*s)\cdot(\widehat\iota_{\Co,b}^*t)=-s\cdot t$.
And $A_b$ is @{term:def:ample-line-bundle}: $2H_b-\alpha_b=\widehat\pi_b^*(-K_{\widehat Y})$ with $-K_{\widehat Y}$ @{term:def:ample-line-bundle} and $\widehat\pi_b$ finite (@prop:one-node-period-image).

*The class is effective up to sign.*
Riemann–Roch on a @{term:def:k3-surface/k3-surface} reads [@AN06, display (11)]
$$l(\delta)+l(-\delta)=h^1(\delta)+\tfrac12\delta^2+2\ge\tfrac12\delta^2+2=1,$$
so one of $\pm\delta$ is effective.
The same step is stated as a necessary condition on the @{term:def:period-map/period} of a polarized @{term:def:k3-surface/k3-surface} in [@Nik80], and it is the observation of [@DK13] that the @{term:def:period-map/period-point} of a marked @{term:def:k3-surface/k3-surface} lies on the $(-2)$-Heegner divisor of the complement @{term:def:lattice/lattice} exactly when the @{term:def:codomain-of-a-map/image} of a $(-2)$-vector is an effective class @{term:def:orthogonal-complement/orthogonal} to every class of the polarized @{term:def:lattice/lattice}.

*The contradiction.*
Let $D\ne0$ be an effective divisor whose class is $\pm\delta$, so that $h\cdot D=0$.
An @{term:def:ample-line-bundle/ample-class} meets every curve positively, this being the Nakai--Moishezon criterion in the form used in [@AN06], where ampleness is decided by $A^2>0$ and $A\cdot C>0$ for every curve $C$; it therefore meets every nonzero effective divisor positively.
So $h\cdot D>0$, a contradiction.

From algebraicity to the @{term:def:period-map/period}.
A class of $T_{\Co,b}$ is @{term:def:orthogonal-complement/orthogonal} to the @{term:def:period-map/period} $\omega_b$ exactly when it lies in $H^{1,1}(\widehat X_b)$, and on a @{term:def:k3-surface/k3-surface} the integral classes of type $(1,1)$ are exactly the classes of divisors; this is the [equivalence]{.other-sense} by which [@DK13] reads membership of the @{term:def:period-map/period-point} in a Heegner divisor as the existence of the corresponding class in $\Pic$.
So no $(-2)$-vector of $T_{\Co,b}$ is @{term:def:orthogonal-complement/orthogonal} to $\omega_b$.
:::

::: {.remark #rmk:where-the-argument-stops-and-what-it-leaves-to-the-discriminant-form title="Root effectivity and the additional ample-class obstruction"}
The Riemann--Roch argument above excludes all roots of $T_\Co$ and says nothing by itself about square $-4$ classes, which can be ineffective in both signs. The additional excluded divisors are determined by @thm:B24: project all roots of the full K3 @{term:def:lattice/lattice} @{term:def:orthogonal-complement/orthogonal} to the actual @{term:def:ample-line-bundle/ample-class} $A=2H-\alpha$ through the fixed @{term:def:saturation/primitive} gluing. This gives precisely the square-$-4$ vectors whose half-classes belong to the explicitly defined $121$-element subset $\mathcal B$ of $\{q_T=1\}$. The full level set has $496$ elements. The bound on projected @{term:not:lattice-basic-invariants/norms} follows from the negative definiteness of $A^\perp$ on the invariant side; a finite search without that reduction would not prove completeness.
:::

The @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} of the auxiliary one-node cover-tuple stack is $O/\Gamma_{\mathrm{lab}}$ (@thm:B24; @thm:B25). The memberwise chamber subgroup varies with the member. Its [comparison]{.other-sense} with the intrinsic degree-two stack identifies the @{term:def:codomain-of-a-map/image} on complex geometric points and recovers the one-node auxiliary data and automorphisms (@thm:direct-projective-essential-image; @prop:second-involution-fibre); the family [comparison]{.other-sense} is @thm:unmarked-essential-image-and-two-fibres under its marking-cover hypotheses. The unpolarized classical Coble @{term:def:period-map/period} description is [@DK13, Proposition 3.2], with universal cover monodromy @thm:gamma-co-is-the-stack-monodromy. The direct [image]{.other-sense} omits classical @{term:def:period-map/periods} by @cor:direct-classical-coverage-fails. The relative contracted-pair, divisor and broader presentation [comparisons]{.other-sense} are @prob:cover-singular-equivalence and @prob:B21.

The whole root arrangement is excluded, while the actual split-fibre member in @thm:direct-period-meets-minus-four realizes a square-$-4$ hyperplane outside the excluded $121$-class set. Thus the excluded arrangement is a proper, nonempty part of the negative Heegner arrangement.

::: {.remark #rmk:coble-discriminant-levels title="Discriminant values, divided vectors and the 121 excluded classes"}
For $q_L([x])=x^2\bmod2\ZZ$, the numbers of classes at the four possible values are

| @{term:def:lattice/lattice} | $q=0$ | $q=\frac12$ | $q=1$ | $q=\frac32$ |
|:--|--:|--:|--:|--:|
| $S_\Co=I_{1,10}(2)$ | $528$ | $496$ | $496$ | $528$ |
| $T_\Co=I_{2,9}(2)$ | $528$ | $528$ | $496$ | $496$ |

These counts follow directly from parity vectors: a vector with $p$ [odd]{.other-sense} positive coordinates and $q$ [odd]{.other-sense} negative coordinates has value $(p-q)/2\bmod2$. Equivalently, reduce $(1+z)(1+z^3)^{10}$ and $(1+z)^2(1+z^3)^9$ modulo $z^4-1$ and read the coefficients of $1,z,z^2,z^3$. The explicit count $120+240+136=496$ at value one is proved in @thm:B24.

The integral vector and its divided @{term:def:lattice-discriminant-class/discriminant-class} must be distinguished. For a @{term:def:saturation/primitive} $v\in T_\Co$, @{term:def:lattice-divisibility/divisibility} is two and $q_T([v/2])=v^2/4\bmod2$; hence squares $-2,-4,-6,-8$ give values $\frac32,1,\frac12,0$, respectively. The class $[v]$ itself is zero. The $121$ classes in @thm:B24 are the @{term:def:codomain-of-a-map/images} of the $242$ roots of $A^{\perp I_{1,10}}=E_8(-1)\perp Q$, modulo sign, under the specified @{term:def:saturation/primitive} gluing. They are a proper subset of the $496$ value-one classes. Their geometric exclusion and the absence of further excluded divisors are proved by the ample-class reconstruction, not by identifying $121$ with a [complete]{.other-sense} discriminant level.
:::

::: {.theorem #thm:direct-period-meets-minus-four title="the direct period image meets a $(-4)$-Heegner divisor"}
Let $b_\star$ be the one-node member of @prop:one-node-family exhibited in @thm:chamber-clause-fails, whose branch curve is bitangent to the two ruling @{term:def:base-scheme/fibres} $\set{x=1}$ and $\set{x=-1}$.
Then $T_{\Co,b_\star}\intersect\Pic(\widehat X_{b_\star})$ contains a @{term:def:saturation/primitive} class of square $-4$, and the @{term:def:period-map/period} of $b_\star$ lies on the $(-4)$-Heegner divisor of $T_\Co$ that this class defines.
Together with @thm:direct-period-misses-root-walls this says that the excluded locus of the direct @{term:def:period-map/period-map} is a proper, nonempty subarrangement of the negative Heegner arrangement of $T_\Co$: it contains every $(-2)$-divisor and does not contain this $(-4)$-divisor.
:::

::: {.proof}
The two [split]{.other-sense} @{term:def:base-scheme/fibres}.
At $b_\star$ the restrictions of the branch curve to the two ruling @{term:def:base-scheme/fibres} are
$$f_\star(1,y)=(y-3)^2(y-1)^2,\qquad f_\star(-1,y)=(y+1)^2(y+3)^2,$$
so each @{term:def:base-scheme/fibre} meets the branch curve in two points of multiplicity two and nowhere else away from the node's own @{term:def:base-scheme/fibre} $x=0$ (@thm:chamber-clause-fails, and its record `computations/reports/coble_a21_chamber_fails-run.txt`, which prints these two factorisations and $\gcd(q,q')=x^2-1$ for the $x$-discriminant).
Over such a @{term:def:injective-map/fibre} $F$ the covering surface is $z^2=\prod_i(y-a_i)^2$, which is the union of the two curves $z=\pm\prod_i(y-a_i)$: two smooth rational curves meeting in the two points $y=a_i$, so $\widehat\pi_b^{-1}(F)=D_+ + D_-$ with $D_+\cdot D_- = 2$.
Each component is rational, so $D_\pm^2 = 2p_a-2 = -2$ by the genus formula [@AN06, display (10)].

The @{term:def:endomorphism-monoid/involution} exchanges the two @{term:def:base-scheme/fibres}.
$\widehat\iota_{\Co,b_\star}$ covers $\tau$ (@prop:tuple-of-the-construction), and $\tau$ carries $\set{x=c}$ to $\set{x=-c}$; the point $p=(0,0)$ lies on neither of the @{term:def:base-scheme/fibres} $c=\pm1$, so on them $\tau$ acts as on $Y$.
Hence $\widehat\iota_{\Co,b_\star}$ maps the two components over $x=1$ bijectively onto the two components over $x=-1$.
Write $D_{1,\pm}$ for the components over $x=1$ and put $D_{-1,\pm}\definedas\widehat\iota_{\Co,b_\star}(D_{1,\pm})$.

*The class.*
$v\definedas D_{1,+}-D_{-1,+}$ is nonzero, and
$$\widehat\iota_{\Co,b_\star}v=D_{-1,+}-D_{1,+}=-v,$$
so $v\in T_{\Co,b_\star}$, and it is the class of a difference of curves, so $v\in\Pic(\widehat X_{b_\star})$.
The two ruling @{term:def:base-scheme/fibres} are disjoint, so $D_{1,+}\cdot D_{-1,+}=0$, and with $D_{1,+}^2=D_{-1,+}^2=-2$ the class has
$$v^2=-2-2-2\cdot0=-4.$$
It is @{term:def:saturation/primitive}: $v=2w$ with $w\in T_{\Co,b_\star}$ would give $w^2=-1$, and $T_\Co$ is @{term:def:even-lattice/even} (@prop:coble-transcendental).
So the @{term:def:period-map/period} of $b_\star$ is @{term:def:orthogonal-complement/orthogonal} to a @{term:def:saturation/primitive} class of square $-4$ of $T_{\Co,b_\star}$, that is, it lies on the corresponding $(-4)$-Heegner divisor of $T_\Co$; that divisor is not one of the root divisors of @thm:direct-period-misses-root-walls, which are the divisors of classes of square $-2$.
:::

::: {.remark #rmk:what-this-fixes-in-the-complement-and-what-it-leaves title="The exact arrangement and the split-fibre member"}
The actual member $b_\star$ meets the square-$-4$ hyperplane just constructed and meets no root hyperplane. Theorem @thm:B24 determines the [complete]{.other-sense} excluded arrangement: the root hyperplanes and exactly the square-$-4$ hyperplanes with half-class in $\mathcal B$. Consequently the half-class of this @{term:def:saturation/primitive} square-$-4$ vector is outside $\mathcal B$; the integral class $[v]$ is zero but the relevant half-class $[v/2]$ is not. The [comparison]{.other-sense} of the auxiliary one-node functor with the intrinsic surface and contracted-pair functors is @prob:cover-singular-equivalence.
:::

The four cusp @{term:def:lattice/lattices} are isometric to $I_{1,8}(2)$, by the invariants in `computations/reports/coble_671-four-cusps-run.txt` and [@Nik80, Thm. 3.6.2]. Their integral cusp @{term:def:codomain-of-a-map/images}, @{term:def:hsd-arithmetic-subgroup/arithmetic} @{term:def:reflection-in-a-vector/reflection} chambers and chamber symmetries are given by @lem:cusp-image-is-finite, @thm:coble-four-arithmetic-cusp-groups and @prop:coble-recorded-facets-are-arithmetic-chambers. These depend on the transported discriminant decomposition and the integral unipotent @{term:def:kernel-cokernel}. Identifying their @{term:not:coxeter-polytope-faces/walls} with effective curves, the direct relevance marking and @{term:def:ksba-compactification/stable} contractions requires the degeneration models of @sec-coble-dlt and the [comparison]{.other-sense} in @warn:coble-marking.

## Heegner comparison target {#sec-heegner-target}

Let $\discriminant_\alpha$ be the $(-2)$-Heegner divisor in the degree-$2$ Enriques @{term:def:hsd-period-domain/period} quotient, defined using a fixed embedded root.

::: {.problem #prob:comparison-theorem title="Target theorem B: the Enriques Heegner comparison"}

Research: [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671).

Identify the actual direct degree-two @{term:def:period-map/period} @{term:def:codomain-of-a-map/image} with the corresponding geometric open locus in the normalization of the Enriques Heegner divisor $\discriminant_\alpha$. The full @{term:def:hsd-arithmetic-subgroup/arithmetic} normalization and the smooth geometric open are distinct (@lem:d2-degree-two-base). Prove all of the following [comparisons]{.other-sense} on their specified [domains]{.other-sense}.

1. Identify the universal @{term:def:geometric-monodromy} of the direct functor and compare it with the restricted Enriques @{term:def:group-orbit/stabilizer}. The chamber-free @{term:def:hsd-arithmetic-subgroup/arithmetic} equality is @cor:four-groups-decided; the memberwise chamber-inclusive equality fails at the member of @thm:chamber-subscript-image. Determine the actual geometric consequence without changing either definition.
2. Construct the maps to $\mathcal F_{\mathrm{En}}$, $\mathcal F_{\mathrm{En},2}$, $\mathcal F_{(2,2,0)}$ and $\mathcal F_4$ with their necessary added structure, and prove that the @{term:def:period-map/period} diagram @{term:def:commutative-diagram/commutes}.
3. Prove that the direct @{term:def:projective-variety/projective} construction and the Heegner specialization yield the compared geometric objects in families, on exactly the loci where this holds.
4. Identify the direct integral cusps, their @{term:def:group-orbit/stabilizers} and chambers with the corresponding Enriques and K3 data.
5. Compare the actual relative @{term:def:ksba-compactification/stable} divisor with the AEGS ramification divisor $R_Z$, including its extension and contraction in degeneration.
6. Identify the normalization of the direct KSBA closure with the normalized Heegner closure in the AEGS compactification. Determine separately any stronger claim about the closure before normalization, boundary identifications or decorated-root separation.

The sixth assertion uses the @{term:def:hsd-arithmetic-subgroup/arithmetic} restriction theorem @thm:coble-semitoroidal-normalized-closure together with the family, divisor and stable-limit [comparisons]{.other-sense}.
:::
