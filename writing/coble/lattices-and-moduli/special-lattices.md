# K3 and Enriques lattice applications {#sec-k3-enriques-lattices}

## The Enriques lattice in geometry

::: {.proposition #prop:enriques-numerical-lattice title="The numerical lattice of an Enriques surface"}

Let $Z$ be a complex @{term:def:enriques-surface}.
Then
$$
\Num(Z) = \NS(Z)/\mathrm{Tors} = \NS(Z)/(K_Z) \cong U\oplus E_8 = E_{10}
,
$$
the @{term:def:enriques-lattice} of @def:enriques-lattice, which is @{term:def:even-bilinear-form/even} and unimodular of @{term:def:rank-of-free-module/rank} $10$ and @{term:def:signature} $(1,9)$.
The first Chern class gives an isometry $\Num(Z)\cong H^2(Z;\ZZ)/\mathrm{Tors}$ [@CDL25, Prop. 1.5.1 and its proof].
A marking of $Z$ is an isometry $\Num(Z)\to E_{10}$ [@CDL25, Def. 5.3.5].
:::

::: {.proof proves="prop:enriques-numerical-lattice"}
By @prop:enriques-cohomology the Chern class identifies $\Pic(Z)$ with integral second cohomology, so $\Pic^0(Z)=0$.
The nonzero class of $K_Z$ has order two and thus generates the entire @{term:def:torsion-module/torsion} subgroup.
@{term:def:torsion-module/initial-torsion} pairs trivially, and on the @{term:def:free-group-action/free} quotient the pairing is unimodular.
Since every integral class comes from a divisor, this says precisely that the @{term:def:two-witnesses} for numerical [equivalence]{.other-sense} is the @{term:def:torsion-module/torsion} subgroup.
The same proposition identifies the induced pairing with $U\oplus E_8$.
Choosing such an isometry is the marking of [@CDL25, Definition 5.3.5].
:::
