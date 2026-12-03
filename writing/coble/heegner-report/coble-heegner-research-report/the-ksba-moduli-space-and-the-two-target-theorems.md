# The KSBA moduli space and the two target theorems {#sec-ksba-targets}

## The open KSBA moduli functor {#sec-open-ksba}

Let $\mathfrak M_{\Co,2}^{\circ}$ denote the image of $\mathfrak S_2$ in the KSBA stack of pairs after forgetting the auxiliary involution and polarization class, on the component under consideration. Determine this image as part of @prob:cover-singular-equivalence; it is not asserted to retain all the original data. Define $\overline{\mathfrak M}_{\Co,2}\uksba$ as its reduced closure with the fixed coefficient, volume and other numerical invariants of those pairs. Distinguish this stable-pair image from both $\mathfrak S_2$ and its cover presentation.

The divisor $R^\sharp$ must be defined universally as the divisorial fixed locus of the descended del Pezzo involution.
Choosing a divisor separately on each fiber does not define a moduli problem.

## Autonomous target theorem {#sec-autonomous-target}

::: {.problem #prob:autonomous-theorem title="Target theorem A: autonomous Coble compactification"}

Research: [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671).

For the specified direct degree-two functor, determine its open period image and prove a coarse period isomorphism with the quotient of that image by its universal geometric monodromy group. Determine the corresponding stack presentation separately, retaining or rigidifying the stated inertia and resolving the chamber ambiguity. The group cannot be defined as the denominator that makes the desired comparison work.

Construct the direct KSBA compactification and prove that its normalization is the semitoroidal compactification for the explicit direct Coble semifans. Determine all cusps, stabilizer chambers, Type II and Type III stable component pairs and their gluing, and the fan-versus-semifan loci. Prove the geometric realization and completeness of the boundary classification.

Complete the original unpolarized objective as well: construct the compactification and moduli interpretation of @qst:coble-unpolarized-compactification and prove its relationship to the degree-two and plane-presentation constructions. A theorem for one chosen polarization does not by itself supply this last assertion. Research#671 owns these complete targets.
:::

This theorem is logically independent of the Enriques Heegner comparison.
It requires direct analogues of the entire AEGS proof architecture.

::: {.theorem #thm:direct-period-misses-root-walls title="no period of the direct construction lies on a root divisor of $T_\Co$"}
Let $X$ be a projective K3 surface, $\iota$ a nonsymplectic involution of $X$, $h$ an ample class fixed by $\iota^*$, and $T\subset H^2(X,\ZZ)$ the $(-1)$-eigenspace of $\iota^*$.
Then $T\intersect\Pic(X)$ contains no class of square $-2$.

Consequently at every member $b$ of the direct one-node construction (@prop:one-node-family), with its Coble involution $\widehat\iota_{\Co,b}$, its invariant lattice $S_{\Co,b}$, its anti-invariant lattice $T_{\Co,b}=S_{\Co,b}^{\perp}$ and $A_b=2H_b-\alpha_b$, the lattice $T_{\Co,b}\intersect\Pic(\widehat X_b)$ contains no class of square $-2$.
Equivalently, the period of $\widehat X_b$ is orthogonal to no $(-2)$-vector of $T_{\Co,b}$: the image of the direct period map (@def:period-map) is disjoint from the $(-2)$-Heegner divisor of $T_\Co$.
:::

::: {.proof}
Let $\delta\in T\intersect\Pic(X)$ with $\delta^2=-2$.

*The ample class is orthogonal to $\delta$.*
The action $\iota^*$ is an isometry fixing $h$ and negating $\delta$, so
$$h\cdot\delta=(\iota^*h)\cdot(\iota^*\delta)=-h\cdot\delta,$$
an equality in $\ZZ$, hence $h\cdot\delta=0$.
At a member, $A_b$ is fixed by $\widehat\iota_{\Co,b}$, because $H_b$ and $\alpha_b$ are fixed by both involutions of the tuple (@sec-labeled-lattice-data, and @prop:tuple-of-the-construction for the members of the construction).
So $A_b\in S_{\Co,b}$, which is orthogonal to $T_{\Co,b}$: these are the two eigenspaces of an isometry, and for $s\in S_{\Co,b}$ and $t\in T_{\Co,b}$ one has $s\cdot t=(\widehat\iota_{\Co,b}^*s)\cdot(\widehat\iota_{\Co,b}^*t)=-s\cdot t$.
And $A_b$ is ample: $2H_b-\alpha_b=\widehat\pi_b^*(-K_{\widehat Y})$ with $-K_{\widehat Y}$ ample and $\widehat\pi_b$ finite (@prop:one-node-period-image).

*The class is effective up to sign.*
Riemann–Roch on a K3 surface reads [@AN06, display (11)]
$$l(\delta)+l(-\delta)=h^1(\delta)+\tfrac12\delta^2+2\ge\tfrac12\delta^2+2=1,$$
so one of $\pm\delta$ is effective.
The same step is stated as a necessary condition on the period of a polarized K3 surface in [@Nik80], and it is the observation of [@DK13] that the period point of a marked K3 surface lies on the $(-2)$-Heegner divisor of the complement lattice exactly when the image of a $(-2)$-vector is an effective class orthogonal to every class of the polarized lattice.

*The contradiction.*
Let $D\ne0$ be an effective divisor whose class is $\pm\delta$, so that $h\cdot D=0$.
An ample class meets every curve positively, this being the Nakai--Moishezon criterion in the form used in [@AN06], where ampleness is decided by $A^2>0$ and $A\cdot C>0$ for every curve $C$; it therefore meets every nonzero effective divisor positively.
So $h\cdot D>0$, a contradiction.

*From algebraicity to the period.*
A class of $T_{\Co,b}$ is orthogonal to the period $\omega_b$ exactly when it lies in $H^{1,1}(\widehat X_b)$, and on a K3 surface the integral classes of type $(1,1)$ are exactly the classes of divisors; this is the equivalence by which [@DK13] reads membership of the period point in a Heegner divisor as the existence of the corresponding class in $\Pic$.
So no $(-2)$-vector of $T_{\Co,b}$ is orthogonal to $\omega_b$.
:::

::: {.remark #rmk:where-the-argument-stops-and-what-it-leaves-to-the-discriminant-form title="Root effectivity and the additional ample-class obstruction"}
The Riemann--Roch argument above excludes all roots of $T_\Co$ and says nothing by itself about square $-4$ classes, which can be ineffective in both signs. The additional excluded divisors are determined by @thm:B24: project all roots of the full K3 lattice orthogonal to the actual ample class $A=2H-\alpha$ through the fixed primitive gluing. This gives precisely the square-$-4$ vectors whose half-classes belong to the explicitly defined $121$-element subset $\mathcal B$ of $\{q_T=1\}$. The full level set has $496$ elements. The bound on projected norms follows from the negative definiteness of $A^\perp$ on the invariant side; a finite search without that reduction would not prove completeness.
:::

**What this proves for @prob:autonomous-theorem.** The exact period image of the actual auxiliary one-node cover-tuple stack is now @thm:B24, and its universal denominator is the chamber-free $\Gamma_{\mathrm{lab}}$ of @thm:B25. The memberwise chamber subgroup is a different, varying group. The unpolarized classical Coble period description is [@DK13, Proposition 3.2], with its independently proved universal cover monodromy @thm:gamma-co-is-the-stack-monodromy. The comparison of these actual functors to the intrinsic degree-two stack gives its essential image on complex geometric points and the injectivity on isomorphism classes (@thm:direct-projective-essential-image), the second-involution data on a fixed object (@prop:second-involution-fibre) and the classical noncoverage (@cor:direct-classical-coverage-fails); the family-level comparison, the automorphism sheaves and the comparison of contracted-pair and relative-divisor data remain @prob:cover-singular-equivalence and @prob:B21.

The whole root arrangement is excluded, while the actual split-fibre member in @thm:direct-period-meets-minus-four realizes a square-$-4$ hyperplane outside the excluded $121$-class set. Thus the excluded arrangement is a proper, nonempty part of the negative Heegner arrangement. The remaining autonomous compactification and stable-boundary assertions retain their full scope in research#661 and research#671.

::: {.remark #rmk:coble-discriminant-levels title="Discriminant values, divided vectors and the 121 excluded classes"}
For $q_L([x])=x^2\bmod2\ZZ$, the numbers of classes at the four possible values are

| lattice | $q=0$ | $q=\frac12$ | $q=1$ | $q=\frac32$ |
|:--|--:|--:|--:|--:|
| $S_\Co=I_{1,10}(2)$ | $528$ | $496$ | $496$ | $528$ |
| $T_\Co=I_{2,9}(2)$ | $528$ | $528$ | $496$ | $496$ |

These counts follow directly from parity vectors: a vector with $p$ odd positive coordinates and $q$ odd negative coordinates has value $(p-q)/2\bmod2$. Equivalently, reduce $(1+z)(1+z^3)^{10}$ and $(1+z)^2(1+z^3)^9$ modulo $z^4-1$ and read the coefficients of $1,z,z^2,z^3$. The explicit count $120+240+136=496$ at value one is proved in @thm:B24.

The integral vector and its divided discriminant class must be distinguished. For a primitive $v\in T_\Co$, divisibility is two and $q_T([v/2])=v^2/4\bmod2$; hence squares $-2,-4,-6,-8$ give values $\frac32,1,\frac12,0$, respectively. The class $[v]$ itself is zero. The $121$ classes in @thm:B24 are the images of the $242$ roots of $A^{\perp I_{1,10}}=E_8(-1)\perp Q$, modulo sign, under the specified primitive gluing. They are a proper subset of the $496$ value-one classes. Their geometric exclusion and the absence of further excluded divisors are proved by the ample-class reconstruction, not by identifying $121$ with a complete discriminant level.
:::

::: {.theorem #thm:direct-period-meets-minus-four title="the direct period image meets a $(-4)$-Heegner divisor"}
Let $b_\star$ be the one-node member of @prop:one-node-family exhibited in @thm:chamber-clause-fails, whose branch curve is bitangent to the two ruling fibres $\set{x=1}$ and $\set{x=-1}$.
Then $T_{\Co,b_\star}\intersect\Pic(\widehat X_{b_\star})$ contains a primitive class of square $-4$, and the period of $b_\star$ lies on the $(-4)$-Heegner divisor of $T_\Co$ that this class defines.
Together with @thm:direct-period-misses-root-walls this says that the excluded locus of the direct period map (@def:period-map) is a proper, nonempty subarrangement of the negative Heegner arrangement of $T_\Co$: it contains every $(-2)$-divisor and does not contain this $(-4)$-divisor.
:::

::: {.proof}
*The two split fibres.*
At $b_\star$ the restrictions of the branch curve to the two ruling fibres are
$$f_\star(1,y)=(y-3)^2(y-1)^2,\qquad f_\star(-1,y)=(y+1)^2(y+3)^2,$$
so each fibre meets the branch curve in two points of multiplicity two and nowhere else away from the node's own fibre $x=0$ (@thm:chamber-clause-fails, and its record `computations/reports/coble_a21_chamber_fails-run.txt`, which prints these two factorisations and $\gcd(q,q')=x^2-1$ for the $x$-discriminant).
Over such a fibre $F$ the covering surface is $z^2=\prod_i(y-a_i)^2$, which is the union of the two curves $z=\pm\prod_i(y-a_i)$: two smooth rational curves meeting in the two points $y=a_i$, so $\widehat\pi_b^{-1}(F)=D_+ + D_-$ with $D_+\cdot D_- = 2$.
Each component is rational, so $D_\pm^2 = 2p_a-2 = -2$ by the genus formula [@AN06, display (10)].

*The involution exchanges the two fibres.*
$\widehat\iota_{\Co,b_\star}$ covers $\tau$ (@prop:tuple-of-the-construction), and $\tau$ carries $\set{x=c}$ to $\set{x=-c}$; the point $p=(0,0)$ lies on neither of the fibres $c=\pm1$, so on them $\tau$ acts as on $Y$.
Hence $\widehat\iota_{\Co,b_\star}$ maps the two components over $x=1$ bijectively onto the two components over $x=-1$.
Write $D_{1,\pm}$ for the components over $x=1$ and put $D_{-1,\pm}\definedas\widehat\iota_{\Co,b_\star}(D_{1,\pm})$.

*The class.*
$v\definedas D_{1,+}-D_{-1,+}$ is nonzero, and
$$\widehat\iota_{\Co,b_\star}v=D_{-1,+}-D_{1,+}=-v,$$
so $v\in T_{\Co,b_\star}$, and it is the class of a difference of curves, so $v\in\Pic(\widehat X_{b_\star})$.
The two ruling fibres are disjoint, so $D_{1,+}\cdot D_{-1,+}=0$, and with $D_{1,+}^2=D_{-1,+}^2=-2$ the class has
$$v^2=-2-2-2\cdot0=-4.$$
It is primitive: $v=2w$ with $w\in T_{\Co,b_\star}$ would give $w^2=-1$, and $T_\Co$ is even (@prop:coble-transcendental).
So the period of $b_\star$ is orthogonal to a primitive class of square $-4$ of $T_{\Co,b_\star}$, that is, it lies on the corresponding $(-4)$-Heegner divisor of $T_\Co$; that divisor is not one of the root divisors of @thm:direct-period-misses-root-walls, which are the divisors of classes of square $-2$.
:::

::: {.remark #rmk:what-this-fixes-in-the-complement-and-what-it-leaves title="The exact arrangement and the split-fibre member"}
The actual member $b_\star$ meets the square-$-4$ hyperplane just constructed and meets no root hyperplane. Theorem @thm:B24 determines the complete excluded arrangement: the root hyperplanes and exactly the square-$-4$ hyperplanes with half-class in $\mathcal B$. Consequently the half-class of this primitive square-$-4$ vector is outside $\mathcal B$; the integral class $[v]$ is zero but the relevant half-class $[v/2]$ is not. This reconciles the actual included divisor with the excluded $121$ classes without conflating integral and divided vectors. The comparison of the auxiliary one-node functor with the intrinsic surface and contracted-pair functors remains the separate research#665/#666 problem.
:::

**Clauses two and three are not established, so this problem is not settled, and this page claims no more than @tbl-status-ledger records.**
What clause three has is a computation of the cusps and of one cusp lattice at all four of them — $I_{1,8}(2)$, at the four public representatives (`computations/reports/coble_671-four-cusps-run.txt`, which also states that the identification rests on the computed invariants and [@Nik80, Thm. 3.6.2] and not on a library call).
The actual integral cusp images, full arithmetic reflection chambers and chamber symmetries are @lem:cusp-image-is-finite, @thm:coble-four-arithmetic-cusp-groups and @prop:coble-recorded-facets-are-arithmetic-chambers. They use the whole transported discriminant decomposition and the integral unipotent kernel; transporting one characteristic class is insufficient. The remaining work matches these walls with actual effective curves, the direct relevance marking and the stable contractions of a genuine Coble degeneration (@warn:coble-marking). Arithmetic finite volume and the restricted Enriques semifan do not supply that geometric comparison.
Clause two, the semitoroidal identification of the normalized KSBA closure, waits on the direct dlt and stable-model theorem of @sec-coble-dlt, marked open, and on those diagrams.

## Heegner comparison target {#sec-heegner-target}

Let $\discriminant_\alpha$ be the $(-2)$-Heegner divisor in the degree-$2$ Enriques period quotient, defined using a fixed embedded root.

::: {.problem #prob:comparison-theorem title="Target theorem B: the Enriques Heegner comparison"}

Research: [research#650](https://github.com/dzackgarza/research/issues/650), [research#671](https://github.com/dzackgarza/research/issues/671).

Identify the actual direct degree-two period image with the corresponding geometric open locus in the normalization of the Enriques Heegner divisor $\discriminant_\alpha$. The full arithmetic normalization and the smooth geometric open are distinct (@lem:d2-degree-two-base). Prove all of the following comparisons on their specified domains.

1. Identify the universal geometric monodromy group of the direct functor and compare it with the restricted Enriques stabilizer. The chamber-free arithmetic equality is @cor:four-groups-decided; the memberwise chamber-inclusive equality fails at the member of @thm:chamber-subscript-image. Determine the actual geometric consequence without changing either definition.
2. Construct the maps to $\mathcal F_{\mathrm{En}}$, $\mathcal F_{\mathrm{En},2}$, $\mathcal F_{(2,2,0)}$ and $\mathcal F_4$ with their necessary added structure, and prove that the period diagram commutes.
3. Prove that the direct projective construction and the Heegner specialization yield the compared geometric objects in families, on exactly the loci where this holds.
4. Identify the direct integral cusps, their stabilizers and chambers with the corresponding Enriques and K3 data.
5. Compare the actual relative stable divisor with the AEGS ramification divisor $R_Z$, including its extension and contraction in degeneration.
6. Identify the normalization of the direct KSBA closure with the normalized Heegner closure in the AEGS compactification. Determine separately any stronger claim about the closure before normalization, boundary identifications or decorated-root separation.

The arithmetic restriction theorem @thm:coble-semitoroidal-normalized-closure is an input to the sixth assertion. It is not a replacement for the family, divisor and stable-limit comparisons. Research#650 and #671 own this comparison with Target A.
:::
