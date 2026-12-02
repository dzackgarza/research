# The KSBA moduli space and the two target theorems {#sec-ksba-targets}

## The open KSBA moduli functor {#sec-open-ksba}

Let $\mathfrak M_{\Co,2}^{\circ}$ denote the image of $\mathfrak S_2$ in the KSBA stack of pairs after forgetting the auxiliary involution and polarization class, on the component under consideration. Determine this image as part of @prob:cover-singular-equivalence; it is not asserted to retain all the original data. Define $\overline{\mathfrak M}_{\Co,2}\uksba$ as its reduced closure with the fixed coefficient, volume and other numerical invariants of those pairs. Distinguish this stable-pair image from both $\mathfrak S_2$ and its cover presentation.

The divisor $R^\sharp$ must be defined universally as the divisorial fixed locus of the descended del Pezzo involution.
Choosing a divisor separately on each fiber does not define a moduli problem.

## Autonomous target theorem {#sec-autonomous-target}

::: {.problem #prob:autonomous-theorem title="Target theorem A: autonomous Coble compactification"}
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

::: {.remark #rmk:where-the-argument-stops-and-what-it-leaves-to-the-discriminant-form title="where the argument stops, and what it leaves to the discriminant form"}
The positivity in the effectivity step is exactly the hypothesis $\delta^2\ge-2$: for a class of square $-4$ the same display reads $l(\delta)+l(-\delta)=h^1(\delta)$, which is not positive, and $\delta$ and $-\delta$ may both be ineffective.
So the argument excludes the root divisors of $T_\Co$ and no others.
The divisors of the classes of square $-4$ and below are not reached by Riemann--Roch; the ones the image misses are those of the level set $\set{q_{T_\Co}=1}$ recorded in @thm:B24, part 2.
:::

**What this fixes in @prob:autonomous-theorem.**
The first clause of that problem asks the direct open period map to identify the moduli space with $\Gamma_{\Co,2}^{\mathrm{dir}}\backslash\bD_{\Co}^{\circ}$ for an explicit hyperplane complement, and to transfer that identification to the normalization of the KSBA closure.
What is settled below is the shape of that complement and the published status of the open identification.

The unpolarized form of the open identification is published: [@DK13, Prop. 3.2] identifies the moduli space $\mcm_\Co$ of classical Coble surfaces with an open subset of $\bD(N)/\Orth(N)$, where $N=\langle2\rangle\oplus E(2)$ with $E=U\oplus E_8$ [@DK13, (3.6)], and that $N$ is $T_\Co$ by @prop:coble-transcendental.
Two qualifications belong with it.
The unpolarized arithmetic quotient is $F^{\mathrm{un}}_\Co=\bD(T_\Co)/\Orth(T_\Co)$, using the chosen-component convention of @def:type-iv-period-domain. The actual unpolarized cover-stack monodromy is $\Orth^+(T_\Co)$ (@thm:gamma-co-is-the-stack-monodromy). For the separate one-node cover-tuple stack, @thm:B25 gives the four-label positive subgroup. Its sign occurs both as deck inertia and as transport in the scalar-twist family (@thm:sign-is-isotropy; @thm:no-loop-carries-the-sign). Passing between these geometric moduli problems requires their specified forgetting and comparison maps.
And the Coble surfaces of [@DK13, §3] are the blowups of ten nodes of an irreducible plane sextic, so the proposition covers the unpolarized Coble moduli space and not the labeled tuple of @sec-labeled-lattice-data.

The complement is not empty and contains the whole root arrangement: @thm:direct-period-misses-root-walls.
So the clause cannot be read with an empty complement, and every $(-2)$-Heegner divisor of $T_\Co$ lies in the excluded locus.
The excluded divisors beyond the root arrangement are decided in one direction and not in the other: at least one $(-4)$-Heegner divisor is met, at the member $b_\star$ of @thm:direct-period-meets-minus-four, so the excluded locus is a proper subarrangement of the negative arrangement and not the whole of it; and the record of @thm:B24, part 2, is that the $121$ classes it counts on the invariant side are carried by the gluing into the level set $\set{q_{T_\Co}=1}$ and carry divisors the image misses, at the exploratory tier that record declares.
That level set is not the record's: it has $496$ classes, computed exactly (@rmk:coble-discriminant-levels), so $121$ is a subset of it and not the set.

::: {.remark #rmk:coble-discriminant-levels title="the level sets of the discriminant forms of $S_\Co$ and $T_\Co$, exactly"}
The discriminant form $q_L(x)=v^2\bmod 2\bZ$ of a $2$-elementary lattice takes four values, and at the models of [@DK13, §3] and @prop:coble-transcendental the numbers of the $2048$ classes at each are

| lattice | $q=0$ | $q=\tfrac12$ | $q=1$ | $q=\tfrac32$ |
|:--|--:|--:|--:|--:|
| $S_\Co=\langle2\rangle\oplus\langle-2\rangle^{\oplus10}$ | $528$ | $496$ | $496$ | $528$ |
| $T_\Co=\langle2\rangle\oplus U(2)\oplus E_8(2)$ | $528$ | $528$ | $496$ | $496$ |

computed exactly in `computations/reports/coble_671-discriminant-levels.py`, transcript `-run.txt`, where the second row is checked against the negation of the first, $q_{T_\Co}=-q_{S_\Co}$ [@DK13].
The level-$0$ entry of $T_\Co$ is $528=527+1$: the $527$ nonzero singular classes of @thm:coble-zero-cusp-count(2), with the zero class.

Two readings follow.
First, a class containing a vector of square $n$ satisfies $q_L(z)\equiv n\pmod{2\bZ}$, because $q_L$ is $v^2$ on a lift: classes containing vectors of square $-2$ and of square $-4$ both sit at level $0$, and a class at level $1$ contains lifts of odd square only.
Second, the level set $\set{q_{T_\Co}=1}$ therefore has $496$ classes, and the $121$ of @thm:B24, part 2 is a count on the invariant side singled out by that record's own condition; in the normalization above the record's two clauses for it, that its classes carry a $(-4)$-vector and that they sit at $q_S=-1$, cannot both hold, since an even square is level $0$. So the $121$ is quoted as a number in the record's convention, at the tier the record declares, and not as the level set.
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

::: {.remark #rmk:what-this-fixes-in-the-complement-and-what-it-leaves title="what this fixes in the complement, and what it leaves"}
The image meets this $(-4)$-divisor, and by @thm:direct-period-misses-root-walls it meets no $(-2)$-divisor.
So two readings of the first clause of @prob:autonomous-theorem are excluded: the complement being empty, and the complement being the whole negative arrangement.
What stays open is which $(-4)$-divisors are met.
This one is, its class being the trivial class of $A_{T_\Co}$, and the $121$ classes of @thm:B24, part 2 are recorded there as met by none; the two statements concern different classes and are compatible.
Separating them class by class is the content of that record, and no part of it is decided here.
:::

**Clauses two and three are not established, so this problem is not settled, and this page claims no more than @tbl-status-ledger records.**
What clause three has is a computation of the cusps and of one cusp lattice at all four of them — $I_{1,8}(2)$, at the four public representatives (`computations/reports/coble_671-four-cusps-run.txt`, which also states that the identification rests on the computed invariants and [@Nik80, Thm. 3.6.2] and not on a library call).
The remaining cusp work is to transport the discriminant-class stabilizer criterion to the four published representatives and to determine the geometric relevance marking. The criterion itself is proved in @lem:cusp-image-is-the-stabilizer-of-a-class: the required lift can act as the identity on the $U(2)$ discriminant block, so no additional lifting theorem from [@Wal62] is needed (@rmk:the-lifting-theory-the-earlier-form-of-this-section-said-was-needed). The resulting integral stabilizer images and full chambers must be matched with the curves and stable contractions; the relevance marking is needed to read the fan-versus-semifan behavior at a Coble cusp (@warn:coble-marking).
Clause two, the semitoroidal identification of the normalized KSBA closure, waits on the direct dlt and stable-model theorem of @sec-coble-dlt, marked open, and on those diagrams.

## Heegner comparison target {#sec-heegner-target}

Let $\discriminant_\alpha$ be the $(-2)$-Heegner divisor in the degree-$2$ Enriques period quotient, defined using a fixed embedded root.

::: {.problem #prob:comparison-theorem title="Target theorem B: the Enriques Heegner comparison"}
Identify the actual direct degree-two period image with the corresponding geometric open locus in the normalization of the Enriques Heegner divisor $\discriminant_\alpha$. The full arithmetic normalization and the smooth geometric open are distinct (@lem:d2-degree-two-base). Prove all of the following comparisons on their specified domains.

1. Identify the universal geometric monodromy group of the direct functor and compare it with the restricted Enriques stabilizer. The chamber-free arithmetic equality is @cor:four-groups-decided; the memberwise chamber-inclusive equality fails at the member of @thm:chamber-subscript-image. Determine the actual geometric consequence without changing either definition.
2. Construct the maps to $\mathcal F_{\mathrm{En}}$, $\mathcal F_{\mathrm{En},2}$, $\mathcal F_{(2,2,0)}$ and $\mathcal F_4$ with their necessary added structure, and prove that the period diagram commutes.
3. Prove that the direct projective construction and the Heegner specialization yield the compared geometric objects in families, on exactly the loci where this holds.
4. Identify the direct integral cusps, their stabilizers and chambers with the corresponding Enriques and K3 data.
5. Compare the actual relative stable divisor with the AEGS ramification divisor $R_Z$, including its extension and contraction in degeneration.
6. Identify the normalization of the direct KSBA closure with the normalized Heegner closure in the AEGS compactification. Determine separately any stronger claim about the closure before normalization, boundary identifications or decorated-root separation.

The arithmetic restriction theorem @thm:coble-semitoroidal-normalized-closure is an input to the sixth assertion. It is not a replacement for the family, divisor and stable-limit comparisons. Research#650 and #671 own this comparison with Target A.
:::
