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
