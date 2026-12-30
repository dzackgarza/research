# Period quotients and Coble compactifications

::: {.theorem #thm:baily-borel-compactification title="The Baily--Borel compactification"}

Let $G$ be a connected semisimple $\QQ$-group with trivial center whose @{term:def:hsd-symmetric-space} $X = K\backslash G_\RR$ is a bounded [domain]{.other-sense}, and let $\Gamma$ be an @{term:def:arithmetic-group} (@def:group) of automorphisms of $X$.
Let $X^*$ be the union of the @{term:def:hsd-boundary-component/rational-boundary-components} of $X$ with the Satake topology, and let $V^* = X^*/\Gamma$ be the compactification of $V = X/\Gamma$.
Then $V^*$ is the disjoint union of finitely many quotients $V_i = F_i/\Gamma(F_i)$ of @{term:def:hsd-boundary-component/rational-boundary-components} $F_i$, with $F_0 = X$.
The space $V^*$ is an @{term:def:irreducible-closed-subset/irreducible} normal analytic space, in which each $V_i$ is a @{term:def:locally-closed-subset/locally-closed} analytic subspace [@BB66, 10.1, Thm. 10.4].
There are finitely many automorphic forms of one weight whose map $V^*\to\PP^N$ is an @{term:def:isomorphism-of-objects/isomorphism} onto a normally @{term:def:projective-variety/projective} @{term:def:closed-subvariety/subvariety} of $\PP^N$ [@BB66, Thm. 10.11].
:::

::: {.proof proves="thm:baily-borel-compactification"}
Apply [@BB66, §10.1] to $X$ and $\Gamma$, including $X$ itself among the @{term:def:hsd-boundary-component/rational-boundary-components}.
There are finitely many $\Gamma$-orbits of components.
Two points of the same representative $F_i$ become identified precisely under its @{term:def:group-orbit/stabilizer}, whose effective action on $F_i$ is $\Gamma(F_i)$.
This gives the stated disjoint union.
The extension sheaf of [@BB66, §10.2] gives this Satake space its normal @{term:def:irreducible-closed-subset/irreducible} analytic structure and the indicated @{term:def:locally-closed-subset/locally-closed} strata by [@BB66, Theorem 10.4].
The common-weight forms of [@BB66, Theorem 10.11] then identify this analytic space with their normally [projective]{.other-sense} @{term:def:codomain-of-a-map/image}.
:::

::: {#fig-baily-borel-schematic .figure}
\input{tikz/baily_borel_schematic.tikz}

The Baily--Borel compactification of $F_{2d} = D_{L_{2d}}/\Gamma_{L_{2d}}$.
:::

::: {#fig-coxeter-fan-cone .figure}
\input{tikz/hyperbolic_cone_fundamental_domain.tikz}

A fundamental polyhedron $P$ for the @{term:def:weyl-group} of a @{term:not:reflection-groups-sign-convention} acting on the @{term:not:reflection-groups-sign-convention/positive-cone} $\mcc$, together with its @{term:def:codomain-of-a-map/images} under the @{term:def:reflection-in-a-vector/reflections} in the @{term:not:coxeter-polytope-faces/walls} of $P$; the Coxeter fan is the resulting decomposition of $\mcc$.
Such a polyhedron is computed by Vinberg's algorithm [@Vin75, §1.4].
:::

The two compactifications enter @conj:coble-ksba-semitoroidal-morphism.

## Acknowledgements
I would like to thank my advisor Valery Alexeev for his guidance and support throughout this project.
I thank Luca Schaffler and Philip Engel for many useful discussions.
I would also like to gratefully acknowledge financial support from the Office of the Graduate School of the University of Georgia and the Research and Training [Group]{.other-sense} in Algebra, Algebraic Geometry, and Number Theory at the University of Georgia.
