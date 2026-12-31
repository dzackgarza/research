# Nodal Enriques surfaces {#sec-nodal-enriques-lattices}

Use the negative-definite convention for $E_8$. The @{term:def:lattice/lattices} of a general @{term:def:nodal-enriques-surface/nodal} Enriques K3 cover are
$$
S_{\Nod}=\langle-4\rangle\perp U\perp E_8(2),
\qquad
T_{\Nod}=\langle4\rangle\perp U\perp E_8(2).
$$
These are the @{term:def:lattice/lattices} of [@DK13, Prop. 3.1] and @prop:nodal-enriques-period-locus. Their @{term:def:metric-dual/discriminant-groups} are both
$\ZZ/4\ZZ\oplus(\ZZ/2\ZZ)^8$; the rank-one summand contributes the element of order four. Consequently neither @{term:def:lattice/lattice} has a $2$-elementary $(r,a,\delta)$ classification label. In particular $S_{\Nod}$ is not $\langle-4\rangle\perp E_{10}(2)$.

For the @{term:def:primitive-embedding}
$$
S_{\En}=U(2)\perp E_8(2)\longrightarrow
U\perp\langle-4\rangle\perp E_8(2),
$$
take @{term:def:based-module/bases} $e,f$ of $U(2)$, $\widetilde e,\widetilde f$ of $U$, and $h^2=-4$ @{term:def:orthogonal-complement/orthogonal} to $U$. One presentation sends
$$
e\longmapsto2\widetilde f+\widetilde e+h,\qquad
f\longmapsto\widetilde e
$$
and fixes $E_8(2)$. Both @{term:def:codomain-of-a-map/images} are @{term:def:isotropic-subspace/isotropic} and their pairing is two. Their coordinate matrix in the @{term:def:based-module} $(\widetilde e,\widetilde f,h)$ has a $2\times2$ minor equal to $-1$, so its @{term:def:codomain-of-a-map/image} is @{term:def:saturation/primitive}. Exchanging $e,f$ in the @{term:def:codomain-of-a-map/source} and $\widetilde e,\widetilde f$ in the @{term:def:codomain-of-a-map/target} gives the second presentation; this is the explicit intertwiner of @prop:nodal-embedding-forms [@CDL25, Definition 5.6.3, p. 561].

For the corresponding nodal-surface, chosen-curve and polarized functors, the injectivity of the geometric @{term:def:cells/morphisms} and the @{term:def:equivalence-of-objects} of their stacks remain open (@qst:nodal-family-period-comparison).
