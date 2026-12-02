### The universal family and the Enriques involution {#section-7-3}

The family lives on a moduli stack. Write $\mathfrak K$ for the proper separated Deligne--Mumford stack of stable K3 ramification pairs containing the smooth double-quadric locus, and write $\overline F_{(2,2,0)}$ for its corresponding reduced coarse closure. Use the actual KSBA family conditions, including flatness and base change for reflexive log-canonical powers, as in [@AEGS25, §2.4]. A coarse point specifies an isomorphism class; a coarse morphism alone does not specify a family.

::: {.proposition #prop:existence-uniqueness-universal-family title="The stack retaining the two involutions"}
Inside $I_{\mathfrak K}\times_{\mathfrak K}I_{\mathfrak K}$ take the substack of pairs $(\iota_{\mathrm{dP}},\iota_{\mathrm{En}})$ which are distinct nonidentity involutions and commute. Let $\mathfrak E$ be the normalization of the reduced closure of the actual smooth degree-two Enriques covering locus in this stack. Then $\mathfrak E$ is proper Deligne--Mumford and has the pulled-back universal stable K3 pair with both labelled involutions. Its coarse space is $B^\nu$, the normalization of the reduced Enriques image closure $B\subset\overline F_{(2,2,0)}$.
:::

::: {.proof}
The diagonal of the proper separated DM stable-pair stack is proper and unramified, hence finite; its inertia is therefore finite. The order and commutation equations cut out a closed substack of the finite product of inertia stacks. Since a section of a separated unramified morphism is open and closed, exclusion of the identity and equality of the two involutions gives an open-and-closed substack. Its closed locus and normalization are finite over $\mathfrak K$, and the latter is proper and DM. The universal pair and the two automorphisms are pulled back from these defining stacks, including on nonreduced test bases.

The coarse space of $\mathfrak E$ is normal: in characteristic zero the tame local quotient description gives normal invariant rings of normal charts (Abramovich--Olsson--Vistoli, *Tame stacks in positive characteristic*, Theorem 3.2 and Corollary 3.3, [DOI](https://doi.org/10.5802/aif.2378)). Its map to $B$ is proper with finite geometric fibres, since the stable pair has only finitely many automorphisms; it is thus finite. On the smooth interior the finite map is generically injective by [@AEGS25, Lem. 2.8], for the degree-two group, so in characteristic zero it is birational. A finite birational map from a normal variety is the normalization. This proves the coarse-space identification without identifying the stack with its coarse space.
:::

::: {.theorem #thm:global-extension-enriques-involution title="The retained Enriques action is global on the normalized stack closure"}
On the universal K3 family over $\mathfrak E$, $\iota_{\mathrm{En}}$ is a global order-two automorphism preserving the stable pair and commuting with $\iota_{\mathrm{dP}}$. Its restriction over the smooth Enriques covering locus is free. Any two extensions over a reduced irreducible test family agreeing on a dense open agree everywhere. The finite quotient family by $\iota_{\mathrm{En}}$ is flat and commutes with base change. Its identification as an actual KSBA family, with the prescribed boundary and all relative canonical powers, is the relative comparison in @qst:enriques-nl-classifying-descent; flatness alone does not establish that condition.
:::

::: {.proof}
The global action and identities are tautological on the stack which retains them, not inferred from independent traitwise extensions on $B$. On a reduced irreducible base, two sections of the separated finite automorphism space agreeing densely agree globally, which gives the uniqueness assertion in its stated scope. The finite quotient exists projectively, using a sufficiently high tensor power of the relatively ample log-canonical line with its group linearization. Affine quotient charts have invariant rings, and averaging by $(1+\iota_{\mathrm{En}})/2$ is a base-linear idempotent. Thus invariants of a flat module are flat and commute with arbitrary base change. This proves exactly the quotient-family assertions.

No assertion of freeness at the boundary is made: the actual fixed loci and conductor behaviour are those of the equivariant integral-affine/divisor models in [@AEGS25, Props. 4.5, 4.8, Thm. 4.6 and Cor. 4.9]. These explicit models, followed by their stable contractions, are the geometric input to the quotient comparison; a valuation argument is not a replacement for their relative family conditions.
:::

::: {.proposition #prop:enriques-tautological-coarse-nondescent title="The tautological surface families do not descend to the coarse space"}
The tautological K3 family on $\mathfrak E$ does not descend to its coarse space $B^\nu$. Neither does its smooth Enriques quotient family on the interior, as a tautological family compatible with all arrows of the moduli problem.
:::

::: {.proof}
Every automorphism in the inertia of a stack acts trivially on the fibre of a family pulled back from an algebraic-space base. On $\mathfrak E$, the inertia element $\iota_{\mathrm{En}}$ acts nontrivially on the K3 surface, so that family cannot be such a pullback. On the smooth Enriques quotient, the commuting $\iota_{\mathrm{dP}}$ induces a nonidentity automorphism: if its induced action were identity, the automorphism of the connected degree-two cover would be identity or $\iota_{\mathrm{En}}$, contrary to their being distinct nonidentity elements. Hence the quotient family's inertia action is also nontrivial. This rules out descent with the tautological isomorphism data, irrespective of normalization. It does not prohibit families on suitable charts or a separately specified base cover.
:::

The published coarse classifying morphism $\phi:B^\nu\to\overline F_{\mathrm{En},2}^{\mathrm{KSBA}}$ is the morphism in [@AEGS25, proof of Thm. 5.9]. Its finite-birational normalization conclusion is stated in @thm:classifying-map-finite and @thm:classifying-map-isomorphism. It does not depend on the false assertion of a universal surface over $B^\nu$.
