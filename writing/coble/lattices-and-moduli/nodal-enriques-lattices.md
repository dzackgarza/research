# Nodal Enriques surfaces {#sec-nodal-enriques-lattices}

Use the negative-definite convention for $E_8$. The lattices of a general nodal Enriques K3 cover are
$$
S_{\Nod}=\langle-4\rangle\perp U\perp E_8(2),
\qquad
T_{\Nod}=\langle4\rangle\perp U\perp E_8(2).
$$
These are the lattices of [@DK13, Prop. 3.1] and @prop:nodal-enriques-period-locus. Their discriminant groups are both
$\ZZ/4\ZZ\oplus(\ZZ/2\ZZ)^8$; the rank-one summand contributes the element of order four. Consequently neither lattice has a $2$-elementary $(r,a,\delta)$ classification label. In particular $S_{\Nod}$ is not $\langle-4\rangle\perp E_{10}(2)$.

For the primitive embedding
$$
S_{\En}=U(2)\perp E_8(2)\longrightarrow
U\perp\langle-4\rangle\perp E_8(2),
$$
take bases $e,f$ of $U(2)$, $\widetilde e,\widetilde f$ of $U$, and $h^2=-4$ orthogonal to $U$. One presentation sends
$$
e\longmapsto2\widetilde f+\widetilde e+h,\qquad
f\longmapsto\widetilde e
$$
and fixes $E_8(2)$. Both images are isotropic and their pairing is two. Their coordinate matrix in the basis $(\widetilde e,\widetilde f,h)$ has a $2\times2$ minor equal to $-1$, so its image is primitive. Exchanging $e,f$ in the source and $\widetilde e,\widetilde f$ in the target gives the second presentation; this is the explicit intertwiner of @prop:nodal-embedding-forms [@CDL25, Definition 5.6.3, p. 561].

This primitive embedding supplies the lattice-period morphism. Identifying its quotient with a particular nodal-surface family, a chosen-curve family or a polarized family requires the group and forgetful-map comparison of @qst:nodal-family-period-comparison. The integral embedding calculation alone does not prove that those geometric morphisms are injective or that their stacks are equivalent.
